# -*- coding: utf-8 -*-
"""E2 (trees): material-wise hyperparameter selection by nested LOMO, audited data.

For every outer held-out material, each configuration is scored by pooled RMSE over
5 inner folds of TRAINING materials only (manifests/inner_folds_trees.json); the
best (ties -> grid order, v4 setting first) is refitted on the whole outer training
set and predicts the held-out alloy. The random 80/20 split (5 seeds, as in
01_tabular_gap.py) is tuned the same way with a 5-fold random inner CV, so the
random-vs-LOMO gap can be stated under tuning in both protocols.

Models and grids (v4 setting included in each):
  XGBoost   max_depth {4,3,6} x learning_rate {0.05,0.03,0.1} x n_estimators {500,300,800}
  RF        max_features {1.0,0.33,0.5} x min_samples_leaf {1,3,5}   (400 trees)
  Ridge     alpha {1,0.01,0.1,10,100,1000,10000} on the physics features
Resumable: one atomic JSON per (model, protocol, fold) in out/tab_nested/.
"""
import itertools
import json
import os
import sys
import time

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold
from sklearn.preprocessing import StandardScaler
import xgboost as xgb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUTD = os.path.join(C.ROOT, "out", "tab_nested")
os.makedirs(OUTD, exist_ok=True)

FEATS_PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
FEATS_FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot", "amp1_n", "mean1_n", "amp2_n", "mean2_n",
              "np_factor", "path_len", "FS", "SWT", "logFS", "logSWT"]
GRID = {
    "XGBoost": [dict(max_depth=a, learning_rate=b, n_estimators=c)
                for a, b, c in itertools.product([4, 3, 6], [0.05, 0.03, 0.1], [500, 300, 800])],
    "RandomForest": [dict(max_features=a, min_samples_leaf=b)
                     for a, b in itertools.product([1.0, 0.33, 0.5], [1, 3, 5])],
    "Ridge(physics)": [dict(alpha=a) for a in [1.0, 0.01, 0.1, 10.0, 100.0, 1000.0, 10000.0]],
}


def make(name, p):
    if name == "XGBoost":
        return xgb.XGBRegressor(subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0, random_state=0,
                                n_jobs=4, **p), FEATS_FULL
    if name == "RandomForest":
        return RandomForestRegressor(n_estimators=400, random_state=0, n_jobs=4, **p), FEATS_FULL
    return Ridge(**p), FEATS_PHYS


def fit_predict(name, p, d, y, tr, te):
    model, F = make(name, p)
    sc = StandardScaler().fit(d[F].values[tr])
    model.fit(sc.transform(d[F].values[tr]), y[tr])
    return model.predict(sc.transform(d[F].values[te]))


def select(name, d, y, tr, inner_tests):
    """pooled inner RMSE per config; inner_tests = list of boolean masks within tr"""
    scores = []
    for p in GRID[name]:
        se, n = 0.0, 0
        for it in inner_tests:
            itr = tr & ~it
            yp = fit_predict(name, p, d, y, itr, it)
            se += float(np.sum((y[it] - yp) ** 2))
            n += int(it.sum())
        scores.append(np.sqrt(se / n))
    best = int(np.argmin(scores))                    # first minimum -> grid order
    return best, [float(s) for s in scores]


tab, _, _ = C.load_variant("audited")
d = tab
y = d.logNf.values.astype(float)
MATS = list(d.mat.unique())
F5 = C.read_json(os.path.join(C.ROOT, "manifests", "inner_folds_trees.json"))
assert F5 and set(F5) == set(MATS)

jobs = []
for name in GRID:
    for mi, m in enumerate(MATS):
        jobs.append((name, "lomo", mi, m))
    for seed in range(5):
        jobs.append((name, "rand", seed, None))

t_start = time.time()
for n_done, (name, proto, k, m) in enumerate(jobs):
    out = os.path.join(OUTD, "%s__%s__%02d.json" % (name.replace("(", "_").replace(")", ""), proto, k))
    prev = C.read_json(out)
    if prev and prev.get("status") == "ok":
        continue
    t0 = time.time()
    if proto == "lomo":
        te = (d.mat == m).values
        tr = ~te
        inner = [d.mat.isin(F5[m][f]).values for f in range(5)]
    else:
        rng = np.random.RandomState(k)
        idx = rng.permutation(len(d))
        ntr = int(0.8 * len(d))
        tr = np.zeros(len(d), bool)
        tr[idx[:ntr]] = True
        te = ~tr
        tri = np.where(tr)[0]
        inner = []
        for _, it_idx in KFold(5, shuffle=True, random_state=k).split(tri):
            msk = np.zeros(len(d), bool)
            msk[tri[it_idx]] = True
            inner.append(msk)
    best, scores = select(name, d, y, tr, inner)
    yp = fit_predict(name, GRID[name][best], d, y, tr, te)
    C.atomic_write_json(out, dict(
        status="ok", model=name, protocol=proto, fold=k, material=m,
        selected=GRID[name][best], selected_index=best, v4_selected=(best == 0),
        inner_rmse=scores, grid=GRID[name],
        file=list(d.file.values[te]), mat=list(d.mat.values[te]), y=[float(v) for v in y[te]],
        yp=[float(v) for v in yp], seconds=round(time.time() - t0, 1)))
    print("%s %s %s %-12s best=%s (%.1fs) [%d/%d]" % (time.strftime("%H:%M:%S"), name, proto, m or k,
                                                     GRID[name][best], time.time() - t0, n_done + 1, len(jobs)),
          flush=True)

# ---- summary (cheap; recomputed on every run)
rows = []
for name in GRID:
    for proto in ("lomo", "rand"):
        recs = [C.read_json(os.path.join(OUTD, "%s__%s__%02d.json" % (name.replace("(", "_").replace(")", ""), proto, k)))
                for k in (range(len(MATS)) if proto == "lomo" else range(5))]
        if proto == "lomo":
            yy = np.concatenate([r["y"] for r in recs]); pp = np.concatenate([r["yp"] for r in recs])
            r2 = 1 - np.sum((yy - pp) ** 2) / np.sum((yy - yy.mean()) ** 2)
            rmse = float(np.sqrt(np.mean((yy - pp) ** 2)))
        else:
            r2s, rms = [], []
            for r in recs:
                yy, pp = np.array(r["y"]), np.array(r["yp"])
                r2s.append(1 - np.sum((yy - pp) ** 2) / np.sum((yy - yy.mean()) ** 2))
                rms.append(float(np.sqrt(np.mean((yy - pp) ** 2))))
            r2, rmse = float(np.mean(r2s)), float(np.mean(rms))
        rows.append(dict(model=name, protocol=proto, R2=round(float(r2), 4), RMSE=round(rmse, 4),
                         v4_config_selected=sum(bool(r["v4_selected"]) for r in recs), folds=len(recs)))
pd.DataFrame(rows).to_csv(open(os.path.join(OUTD, "summary.csv"), "w", encoding="utf-8", newline=""), index=False)
print(pd.DataFrame(rows).to_string(index=False))
print("nested trees complete (%.0f min this run)" % ((time.time() - t_start) / 60))
