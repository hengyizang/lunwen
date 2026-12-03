# -*- coding: utf-8 -*-
"""Physics-feature ablation and classic-criterion baselines under LOMO (v4).

Protocol identical to the main benchmark: folds keyed on material NAME (40 folds;
the two 7075 domains leave jointly), models trained on the resource as released,
headline metrics on the AUDITED evaluation set (12 inconsistent records excluded);
one fixed learner (gradient-boosted trees, the paper's XGBoost settings) across
the ablation so differences isolate the FEATURES. Macro-RMSE is averaged over the
41 material-condition domains.

A. FEATURE ABLATION (GBT): FS only | SWT only | FS+SWT | path descriptors without
   critical-plane parameters | properties only | full physics backbone.
B. CLASSIC BASELINES (no learning; per-fold OLS Basquin-type calibration on the
   training folds): FS-Basquin, SWT-Basquin, FS+SWT; each also with a
   control-mode intercept ('+ mode'), since strain- and stress-controlled tests
   sit on different parameter scales even after yield normalisation.

Writes ablation_results.csv (audited) and ablation_asreleased.csv.
"""
import os
import numpy as np
import pandas as pd
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from sklearn.preprocessing import StandardScaler
import xgboost as xgb
from audit import audited_mask

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
tab = rd("dataset_tab.csv")
tab["is_stress"] = (tab.ctrl == "stress").astype(float)
tab["is_hot"] = (tab.temp_C > 100).astype(float)
y = tab.logNf.values
mat = tab.material.str.strip().values          # LOMO key (40 names)
grp = tab.group.values                          # 41 domains for macro-RMSE
AUD = audited_mask(tab.file)
FOLDS = sorted(np.unique(mat))
DOMS = sorted(np.unique(grp))

PATH = ["amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len"]
PROP = ["E", "TS", "SY", "NU"]
FULL = PROP + ["is_stress", "is_hot"] + PATH + ["FS", "SWT", "logFS", "logSWT"]
ABLATION = {
    "FS only": ["logFS"], "SWT only": ["logSWT"], "FS + SWT": ["logFS", "logSWT"],
    "Path only (no CP)": PATH + ["is_stress", "is_hot"],
    "Properties only": PROP + ["is_stress", "is_hot"],
    "Physics backbone": FULL,
}

def gbt():
    return xgb.XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=4, subsample=0.9,
                            colsample_bytree=0.9, reg_lambda=1.0, random_state=0, n_jobs=4)

def lomo_ml(cols):
    # identical code path to 01_tabular_gap.py (StandardScaler fitted on the
    # training fold) so the 'Physics backbone' row equals the main XGBoost row
    X = tab[cols].values.astype(float); yp = np.full(len(tab), np.nan)
    for f in FOLDS:
        te = mat == f; tr = ~te
        sc = StandardScaler().fit(X[tr])
        m = gbt(); m.fit(sc.transform(X[tr]), y[tr]); yp[te] = m.predict(sc.transform(X[te]))
    return yp

def lomo_ols(cols, mode_intercept=False):
    P = tab[cols].values.astype(float)
    if mode_intercept:
        P = np.column_stack([P, tab.is_stress.values])
    yp = np.full(len(tab), np.nan)
    for f in FOLDS:
        te = mat == f; tr = ~te
        A = np.column_stack([P[tr], np.ones(tr.sum())])
        coef, *_ = np.linalg.lstsq(A, y[tr], rcond=None)
        yp[te] = np.column_stack([P[te], np.ones(te.sum())]) @ coef
    return yp

def scores(yp, keep):
    yy, pp = y[keep], yp[keep]
    dr = [float(np.sqrt(mean_squared_error(y[(grp == d) & keep], yp[(grp == d) & keep])))
          for d in DOMS if ((grp == d) & keep).sum() > 0]
    return dict(pooled_R2=round(r2_score(yy, pp), 3), pooled_RMSE=round(float(np.sqrt(mean_squared_error(yy, pp))), 3),
                MAE=round(float(mean_absolute_error(yy, pp)), 3),
                within3=round(float(np.mean(np.abs(yy - pp) <= np.log10(3)) * 100), 1),
                macro_RMSE=round(float(np.mean(dr)), 3), median_domain_RMSE=round(float(np.median(dr)), 3),
                n_eval=int(keep.sum()))

rows, rows_rel = [], []
ALL = np.ones(len(tab), bool)
print("=== A. FEATURE ABLATION (GBT, name-keyed LOMO, audited evaluation) ===")
for name, cols in ABLATION.items():
    yp = lomo_ml(cols)
    s = scores(yp, AUD); rows.append(dict(family="ablation", config=name, n_feats=len(cols), **s))
    rows_rel.append(dict(family="ablation", config=name, n_feats=len(cols), **scores(yp, ALL)))
    print(f"  {name:22s} R2={s['pooled_R2']:+.3f} RMSE={s['pooled_RMSE']:.3f} macroRMSE={s['macro_RMSE']:.3f} w3={s['within3']:.1f}")

print("\n=== B. CLASSIC BASELINES (per-fold OLS, no learning) ===")
for name, cols, mode in [("FS-Basquin", ["logFS"], False), ("SWT-Basquin", ["logSWT"], False),
                         ("FS+SWT (OLS)", ["logFS", "logSWT"], False),
                         ("FS-Basquin + mode", ["logFS"], True), ("SWT-Basquin + mode", ["logSWT"], True),
                         ("FS+SWT (OLS) + mode", ["logFS", "logSWT"], True)]:
    yp = lomo_ols(cols, mode)
    s = scores(yp, AUD); rows.append(dict(family="classic", config=name, n_feats=len(cols) + int(mode), **s))
    rows_rel.append(dict(family="classic", config=name, n_feats=len(cols) + int(mode), **scores(yp, ALL)))
    print(f"  {name:22s} R2={s['pooled_R2']:+.3f} RMSE={s['pooled_RMSE']:.3f} macroRMSE={s['macro_RMSE']:.3f} w3={s['within3']:.1f}")

# reference rows (audited headline) from results_final.csv
try:
    rf = rd("results_final.csv")
    for m in ["XGBoost", "RandomForest", "hybrid-ens3", "cnnbigru-ens3"]:
        r = rf[(rf.model == m) & (rf.protocol == "lomo") & (rf.subset == "all")]
        if len(r):
            rows.append(dict(family="reference", config=m, n_feats=np.nan, pooled_R2=float(r.R2.iloc[0]),
                             pooled_RMSE=float(r.RMSE.iloc[0]), MAE=float(r.MAE.iloc[0]), within3=float(r.w3.iloc[0]),
                             macro_RMSE=np.nan, median_domain_RMSE=np.nan, n_eval=int(r.n_eval.iloc[0])))
except Exception as e:
    print("reference rows skipped:", e)

pd.DataFrame(rows).to_csv(open(os.path.join(HERE, "ablation_results.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.DataFrame(rows_rel).to_csv(open(os.path.join(HERE, "ablation_asreleased.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.set_option("display.width", 200)
print("\nWrote ablation_results.csv (audited) + ablation_asreleased.csv")
print(pd.DataFrame(rows).to_string(index=False))
