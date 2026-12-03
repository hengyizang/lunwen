# -*- coding: utf-8 -*-
"""E8 (R3.6): loading-frequency sensitivity of the tabular LOMO models, audited data.

Frequency is SOURCE-level metadata ('Loading frequency' in 'Specific information of
the materials.xlsx'), not per test: a single value, a range, or nothing. Feature:
logf = log10 of the value, or of the geometric midpoint of a range; f_missing = 1
when unspecified (logf then set, INSIDE each LOMO fold, to the median logf of the
specified TRAINING domains, so the held-out material never informs the fill and the
flag carries the information; docstring corrected 2026-11-04, the code always did this). Multi-source entries ("1. ... 2. ...") are matched
to each domain through its source author. The parsed table is written out for
inspection (freq_map.csv).

Analyses (XGBoost, random forest, Ridge(physics)): LOMO with vs without the two
frequency features on all 40 materials, and again restricted to the materials with
a single specified value. Writes out/freq/{freq_map.csv,freq_sensitivity.csv}.
"""
import math
import os
import re
import sys
import unicodedata

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score
import xgboost as xgb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUTD = os.path.join(C.ROOT, "out", "freq")
os.makedirs(OUTD, exist_ok=True)
XLSX = (r"C:\Users\Newton\OneDrive - Recep Tayyip Erdoğan Üniversitesi\Claude\Polymers\fatigue\study2"
        r"\A Deep Learning Dataset for Metal Multiaxial Fatigue Life Prediction\Specific information of the materials.xlsx")


def norm(s):
    s = str(s)
    try:                                     # undo UTF-8 read as cp1252 (e.g. 'Alâ€“Li')
        s = s.encode("cp1252").decode("utf-8")
    except Exception:
        pass
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^0-9a-z]", "", s.lower())


def parse_values(s):
    """'2 Hz' -> [2]; '0.1 - 2 Hz' -> [0.1, 2]; '< 2 Hz' -> [2]; unspecified -> []"""
    s = str(s)
    if s.strip().lower() in ("", "nan") or s.strip().lower().startswith("not"):
        return []
    return [float(v) for v in re.findall(r"\d+(?:\.\d+)?", s)]


def split_numbered(s):
    """'1. A\n2. B' -> ['A', 'B']; otherwise [s]"""
    parts = re.split(r"(?:^|\n)\s*\d\.\s*", str(s))
    parts = [p.strip() for p in parts if p.strip()]
    return parts if re.match(r"^\s*1\.", str(s)) and len(parts) > 1 else [str(s)]


x = pd.read_excel(XLSX)
x = x[x["Material"].notna()].reset_index(drop=True)
ARM = os.environ.get("IJF_ARM", "audited")      # propcorr = corrected properties (2026-11-04)
SFX = "" if ARM == "audited" else "_" + ARM
gmap = pd.read_csv(open(os.path.join(C.DATA, ARM, "group_material_map.csv"), encoding="utf-8"))
tab, _, _ = C.load_variant(ARM)
xi = {norm(m): i for i, m in enumerate(x["Material"])}

rows = []
for _, g in gmap.iterrows():
    k = norm(g.idx_material)
    if k not in xi:
        raise SystemExit("no xlsx row for domain %s (%s)" % (g.group, g.idx_material))
    r = x.loc[xi[k]]
    fparts, rparts = split_numbered(r["Loading frequency"]), split_numbered(r["Ref"])
    ftxt = fparts[0]
    if len(fparts) > 1:
        author = norm(str(g.source).split()[0])
        hit = [i for i, rp in enumerate(rparts) if norm(rp).startswith(author)]
        if len(hit) != 1 or hit[0] >= len(fparts):
            raise SystemExit("cannot match multi-source frequency for %s (%s)" % (g.group, g.source))
        ftxt = fparts[hit[0]]
    v = [t for t in parse_values(ftxt) if t > 0]
    kind = "missing" if not v else ("single" if len(v) == 1 and "<" not in ftxt else "range")
    f = None if not v else math.sqrt(min(v) * max(v))
    rows.append(dict(group=int(g.group), material=g.material, source=g.source, freq_text=ftxt.replace("\n", " "),
                     kind=kind, f_Hz=f))
fm = pd.DataFrame(rows)
fm.to_csv(open(os.path.join(OUTD, "freq_map.csv"), "w", encoding="utf-8", newline=""), index=False)
print(fm.to_string(index=False))
g2 = fm.set_index("group")
# logf of unspecified domains is imputed INSIDE each LOMO fold with the median of the
# training domains (see lomo); here only the raw value (NaN when unspecified)
tab["logf_raw"] = [math.log10(g2.f_Hz[g]) if pd.notna(g2.f_Hz[g]) else np.nan for g in tab.group]
tab["logf"] = tab["logf_raw"]
tab["f_missing"] = [float(pd.isna(g2.f_Hz[g])) for g in tab.group]
tab["f_kind"] = [g2.kind[g] for g in tab.group]
y = tab.logNf.values.astype(float)

FEATS_PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
FEATS_FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot", "amp1_n", "mean1_n", "amp2_n", "mean2_n",
              "np_factor", "path_len", "FS", "SWT", "logFS", "logSWT"]
FREQ = ["logf", "f_missing"]


def make(name, with_f):
    if name == "XGBoost":
        m = xgb.XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=4, subsample=0.9,
                             colsample_bytree=0.9, reg_lambda=1.0, random_state=0, n_jobs=4)
        F = FEATS_FULL
    elif name == "RandomForest":
        m = RandomForestRegressor(n_estimators=400, random_state=0, n_jobs=4)
        F = FEATS_FULL
    else:
        m = Ridge(alpha=1.0)
        F = FEATS_PHYS
    return m, F + (FREQ if with_f else [])


def lomo(d, yy, name, with_f):
    yp = np.full(len(d), np.nan)
    for mat in d.mat.unique():
        te = (d.mat == mat).values
        tr = ~te
        if with_f:                       # fold-wise imputation from training domains only
            d = d.copy()
            dom = d[tr].groupby("group").logf_raw.first().dropna()
            d["logf"] = d.logf_raw.fillna(float(np.median(dom.values)))
        m, F = make(name, with_f)
        sc = StandardScaler().fit(d[F].values[tr])
        m.fit(sc.transform(d[F].values[tr]), yy[tr])
        yp[te] = m.predict(sc.transform(d[F].values[te]))
    return yp


def macro(d, yy, yp):
    return float(np.mean([np.sqrt(np.mean((yy[(d.group == g).values] - yp[(d.group == g).values]) ** 2))
                          for g in sorted(d.group.unique())]))


res = []
single = tab.f_kind.values == "single"
for scope, sel in [("all 40 materials", np.ones(len(tab), bool)), ("single-value materials", single)]:
    d = tab[sel].reset_index(drop=True)
    yy = y[sel]
    for name in ["XGBoost", "RandomForest", "Ridge(physics)"]:
        a = lomo(d, yy, name, False)
        b = lomo(d, yy, name, True)
        res.append(dict(scope=scope, n_tests=int(len(d)), n_materials=int(d.mat.nunique()), model=name,
                        R2_without=round(float(r2_score(yy, a)), 4), R2_with=round(float(r2_score(yy, b)), 4),
                        dR2=round(float(r2_score(yy, b) - r2_score(yy, a)), 4),
                        RMSE_without=round(float(np.sqrt(np.mean((yy - a) ** 2))), 4),
                        RMSE_with=round(float(np.sqrt(np.mean((yy - b) ** 2))), 4),
                        macroRMSE_without=round(macro(d, yy, a), 4), macroRMSE_with=round(macro(d, yy, b), 4)))
        print(res[-1], flush=True)
pd.DataFrame(res).to_csv(open(os.path.join(OUTD, "freq_sensitivity%s.csv" % SFX), "w", encoding="utf-8", newline=""),
                         index=False)
print("frequency sensitivity complete")
