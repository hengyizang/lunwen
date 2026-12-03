# -*- coding: utf-8 -*-
"""Does the retained implausible Poisson's ratio change anything?

Three domains carry values no elastic metal has: 0.105 (304 stainless steel),
0.404 (mild steel) and 0.500 (Haynes 188, the incompressible limit). They are
kept as released, and nu enters twice -- as one of the four monotonic property
inputs, and inside the critical plane scan through the elastic transverse strain
(00_build_dataset.py: `ey_t = -NU * ex`). All three are strain-controlled, so
the (1+nu) shear term of the stress-control branch never touches them.

This recomputes the path features for those three domains with nu = 0.30 (the
value 00_build_dataset.py already substitutes for a missing nu) and reruns the
tabular LOMO models, exactly as the leave-one-source-out check is scoped.
Nothing in the pipeline is overwritten.

Writes nu_sensitivity.csv.  Run:  python 16_nu_sensitivity.py
"""
import io, os, sys

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
import xgboost as xgb
from audit import audited_mask

if sys.version_info[0] == 3:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
NU_FIX = 0.30

# ---- pull path_features (and its scan constants) out of the build script
src = io.open(os.path.join(HERE, "00_build_dataset.py"), encoding="utf-8-sig").read()
i0 = src.index("TH = np.deg2rad")
i1 = src.index("FEAT = [")
ns = {"np": np}
exec(compile(src[i0:i1], "00_build_dataset.py", "exec"), ns)
path_features = ns["path_features"]

FEAT = ["amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len",
        "FS", "SWT", "logFS", "logSWT"]
FEATS_PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
FEATS_FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot",
              "amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor",
              "path_len", "logFS", "logSWT", "FS", "SWT"]

tab = pd.read_csv(open(os.path.join(HERE, "dataset_tab.csv"), encoding="utf-8"))
Z = np.load(os.path.join(HERE, "dataset.npz"))
X_seq = Z["X_seq"].astype(np.float64)
y = tab.logNf.values.astype(float)
tab["mat"] = tab.material.str.strip()
# derived exactly as 01_tabular_gap.py does
tab["is_stress"] = (tab.ctrl == "stress").astype(float)
tab["is_hot"] = (tab.temp_C > 100).astype(float)
# headline convention of 07/08: train on the resource as released, score on the
# AUDITED set, so these numbers sit on the same footing as the rest of Section 3
AUD = np.asarray(audited_mask(tab.file), dtype=bool)

# ---- native units: 00_build_dataset divided by this scale before saving
scale = np.where(tab.ctrl.values == "strain",
                 tab.SY.values / (tab.E.values * 1000.0), tab.SY.values)
X_raw = X_seq * scale[:, None, None]

BAD = sorted(tab.loc[~np.isclose(tab.NU, NU_FIX) &
                     ((tab.NU < 0.2) | (tab.NU > 0.4)), "group"].unique())
print("domains with implausible nu: %s" % BAD)
for g in BAD:
    m = tab.group == g
    print("   group %-3d %-14s nu=%.3f  n=%d  %s"
          % (g, tab.loc[m, "material"].iloc[0], tab.loc[m, "NU"].iloc[0],
             m.sum(), tab.loc[m, "ctrl"].iloc[0]))


def build(nu_override):
    """recompute the feature table; nu_override maps group -> nu"""
    t = tab.copy()
    t["NU"] = [nu_override.get(g, v) for g, v in zip(t.group, t.NU)]
    rows = [path_features(X_raw[i], t["ctrl"][i], t.E[i], t.SY[i], t.NU[i])
            for i in range(len(t))]
    f = pd.DataFrame(rows, columns=FEAT)
    for c in FEAT:
        t[c] = f[c].values
    return t


def make_model(name):
    if name == "Ridge(physics)":
        return Ridge(alpha=1.0), FEATS_PHYS
    if name == "RandomForest":
        return RandomForestRegressor(n_estimators=400, random_state=0, n_jobs=4), FEATS_FULL
    return xgb.XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=4,
                            subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0,
                            random_state=0, n_jobs=4), FEATS_FULL


def lomo(d, name):
    yp = np.full(len(d), np.nan)
    for mat in d.mat.unique():
        te = (d.mat == mat).values
        tr = ~te
        model, F = make_model(name)
        sc = StandardScaler().fit(d[F].values[tr])
        model.fit(sc.transform(d[F].values[tr]), y[tr])
        yp[te] = model.predict(sc.transform(d[F].values[te]))
    return yp


def score(d, yp):
    per = []
    for g in sorted(d.group.unique()):
        m = (d.group == g).values & AUD
        if m.any():
            per.append(float(np.sqrt(np.mean((y[m] - yp[m]) ** 2))))
    return (round(float(r2_score(y[AUD], yp[AUD])), 4),
            round(float(np.sqrt(mean_squared_error(y[AUD], yp[AUD]))), 4),
            round(float(np.mean(per)), 4))


base = build({})
fixed = build({g: NU_FIX for g in BAD})
inbad = base.group.isin(BAD).values
chg = ((np.abs(base.logFS.values - fixed.logFS.values) > 1e-9) |
       (np.abs(base.logSWT.values - fixed.logSWT.values) > 1e-9))
print("\ntests in the three domains          : %d" % inbad.sum())
print("of those, physics features changed  : %d" % (chg & inbad).sum())
print("changed outside those domains       : %d (must be 0)" % (chg & ~inbad).sum())

rows = []
for name in ["Ridge(physics)", "RandomForest", "XGBoost"]:
    r2a, rma, maca = score(base, lomo(base, name))
    r2b, rmb, macb = score(fixed, lomo(fixed, name))
    rows.append(dict(model=name, R2_nu_released=r2a, R2_nu030=r2b,
                     dR2=round(r2b - r2a, 4),
                     RMSE_nu_released=rma, RMSE_nu030=rmb,
                     macroRMSE_nu_released=maca, macroRMSE_nu030=macb,
                     dmacroRMSE=round(macb - maca, 4)))
    print(rows[-1], flush=True)

df = pd.DataFrame(rows)
df.to_csv(open(os.path.join(HERE, "nu_sensitivity.csv"), "w", encoding="utf-8",
               newline=""), index=False)
print("\n" + "=" * 70)
print("LOMO trained on all %d tests, scored on the %d audited tests; nu of %d "
      "domains set to %.2f" % (len(tab), int(AUD.sum()), len(BAD), NU_FIX))
print("  largest |dR2|         : %.4f" % df.dR2.abs().max())
print("  largest |d macro-RMSE|: %.4f decades" % df.dmacroRMSE.abs().max())
print("=" * 70)
