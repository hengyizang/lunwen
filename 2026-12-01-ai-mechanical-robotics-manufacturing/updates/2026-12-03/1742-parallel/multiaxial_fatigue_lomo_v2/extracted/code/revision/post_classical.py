# -*- coding: utf-8 -*-
"""E3c (R1.2, R2.1, R2.3): classical zero-fatigue-data baseline on the audited data.

For every test whose material class an estimation method covers: strain-life and
cyclic constants from Su and E only (constants_e3.json: Medians method primary,
UML cross-check), plasticity-corrected critical-plane quantities from the float64
paths (plastic_features.cp_quantities), and the SWT and FS life equations solved
per test (classical_e3). No fatigue data of any alloy is used, so this is what an
engineer can predict today for an untested alloy. Writes out/post/classical_preds.csv
and classical_summary.csv (overall and per class; scored on covered tests).
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C
from classical_e3 import constants, swt_life, fs_life, _load
from plastic_features import cp_quantities

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = os.path.join(C.ROOT, "out", "post")
os.makedirs(OUT, exist_ok=True)
CF = os.path.join(C.DATA, "constants_e3.json")
KFS = _load(CF)["fs_k"]
ARM = os.environ.get("IJF_ARM", "audited")        # propcorr = corrected properties (2026-11-04)
SFX = "" if ARM == "audited" else "_" + ARM
tab, _, y = C.load_variant(ARM)
raw = np.load(os.path.join(C.DATA, "raw", "X_raw.npy"))
files = pd.read_csv(open(os.path.join(C.DATA, "raw", "files.csv"), encoding="utf-8")).file.tolist()
pos = {f: i for i, f in enumerate(files)}
gmap = pd.read_csv(open(os.path.join(C.DATA, ARM, "group_material_map.csv"), encoding="utf-8"))
g2cat = dict(zip(gmap.group, gmap.category))

rows = []
for i, r in tab.iterrows():
    rec = dict(file=r.file, mat=r.mat, group=int(r.group), category=g2cat[r.group], ctrl=r.ctrl, y=float(y[i]))
    E = r.E * 1000.0
    for method in ("medians", "uml"):
        k = constants(g2cat[r.group], r.TS, E, method, CF, material=r.material)
        if k is None:
            rec["swt_" + method] = rec["fs_" + method] = np.nan
            continue
        q = cp_quantities(raw[pos[r.file]], r.ctrl, r.E, r.SY, r.NU, k["K"], k["n"])
        rec["swt_" + method] = swt_life(q["sig_max"], q["eps_a"], k, E)
        rec["fs_" + method] = fs_life(q["gam_a"], q["sn_fs"], r.SY, r.NU, k, E, KFS)
    rows.append(rec)
p = pd.DataFrame(rows)
p.to_csv(open(os.path.join(OUT, "classical_preds%s.csv" % SFX), "w", encoding="utf-8", newline=""), index=False,
         float_format="%.17g")


def score(yy, pp):
    e = pp - yy
    return dict(n=int(len(yy)), RMSE=round(float(np.sqrt(np.mean(e ** 2))), 4),
                bias=round(float(np.mean(e)), 4), within3=round(float(np.mean(np.abs(e) <= np.log10(3)) * 100), 1),
                within10=round(float(np.mean(np.abs(e) <= 1.0) * 100), 1),
                R2=round(float(1 - np.sum(e ** 2) / np.sum((yy - yy.mean()) ** 2)), 4))


summ = []
for col in ("swt_medians", "fs_medians", "swt_uml", "fs_uml"):
    ok = p[col].notna() & np.isfinite(p[col])
    summ.append(dict(model=col, scope="all covered", **score(p.y[ok].values, p[col][ok].values)))
    for cat, g in p[ok].groupby("category"):
        summ.append(dict(model=col, scope=cat, **score(g.y.values, g[col].values)))
s = pd.DataFrame(summ)
s.to_csv(open(os.path.join(OUT, "classical_summary%s.csv" % SFX), "w", encoding="utf-8", newline=""), index=False)
print(s.to_string(index=False))
