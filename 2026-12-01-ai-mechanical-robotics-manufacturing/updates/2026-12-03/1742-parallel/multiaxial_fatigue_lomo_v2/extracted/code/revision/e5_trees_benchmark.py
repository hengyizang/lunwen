# -*- coding: utf-8 -*-
"""E5 trees, like-for-like (fix 2026-11-04, found by the blind recomputation): the v4 LOSO script
11_loso_ood.py used its OWN tree models (XGBoost 400 trees / lr 0.06, temp_C instead of the is_stress/is_hot
flags, and a plain Ridge on all 15 features labelled "Ridge(physics)") and its own LOMO refits. Here the three
BENCHMARK models (01_tabular_gap.make_model, StandardScaler on the training rows) are trained with each
multi-domain source held out whole, and compared with the benchmark LOMO predictions (A1 lomo_pred_tab.csv)
on the same nine domains: per-domain RMSE, macro mean over the 9 domains, as post_loso_deep.py for the
deep models. Anaconda v4 env. Writes out/post/loso_trees_benchmark.csv and loso_trees_benchmark_by_domain.csv.
"""
import io
import os

import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

ROOT = r"C:\runs\ijf_rev"
ARM = os.environ.get("IJF_ARM", "audited")      # propcorr = corrected properties (2026-11-04)
SFX = "" if ARM == "audited" else "_" + ARM
A1 = os.path.join(ROOT, "work", "A1_" + ARM, "analysis")
OUT = os.path.join(ROOT, "out", "post")
FEATS_PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
FEATS_FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot",
              "amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len",
              "FS", "SWT", "logFS", "logSWT"]


def rd(p):
    with io.open(p, "r", encoding="utf-8") as fh:
        return pd.read_csv(fh)


def make_model(name):                                   # 01_tabular_gap.py, verbatim settings
    if name == "Ridge(physics)":
        return Ridge(alpha=1.0), FEATS_PHYS
    if name == "RandomForest":
        return RandomForestRegressor(n_estimators=400, random_state=0, n_jobs=4), FEATS_FULL
    if name == "XGBoost":
        return xgb.XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=4,
                                subsample=0.9, colsample_bytree=0.9,
                                reg_lambda=1.0, random_state=0, n_jobs=4), FEATS_FULL
    raise ValueError(name)


tab = rd(os.path.join(A1, "dataset_tab.csv"))
assert len(tab) == 1152
tab["mat"] = tab.material.str.strip()
tab["is_stress"] = (tab.ctrl == "stress").astype(float)
tab["is_hot"] = (tab.temp_C > 100).astype(float)
gmap = rd(os.path.join(ROOT, "data", ARM, "group_material_map.csv"))
tab["source"] = tab.group.map(dict(zip(gmap.group, gmap.source)))
assert tab.source.notna().all()
multi = [s for s in sorted(tab.source.unique()) if tab[tab.source == s].mat.nunique() > 1]
assert len(multi) == 3, multi
lt = rd(os.path.join(A1, "lomo_pred_tab.csv"))
y = tab.logNf.values

rows, dom = [], []
for m in ["Ridge(physics)", "RandomForest", "XGBoost"]:
    lomo = lt[(lt.model == m) & (lt.subset == "all")].set_index("file").yp
    yp = np.full(len(tab), np.nan)
    for s in multi:
        te = (tab.source == s).values
        model, F = make_model(m)
        sc = StandardScaler().fit(tab[F].values[~te])
        model.fit(sc.transform(tab[F].values[~te]), y[~te])
        yp[te] = model.predict(sc.transform(tab[F].values[te]))
    sel = np.isfinite(yp)
    d = tab[sel].assign(loso=yp[sel], lomo=lomo.reindex(tab.file[sel]).values)
    assert d.lomo.notna().all()
    for g, s in d.groupby("group"):
        dom.append(dict(model=m, group=int(g), material=s.mat.iloc[0], source=s.source.iloc[0], n=len(s),
                        rmse_lomo=float(np.sqrt(np.mean((s.lomo - s.logNf) ** 2))),
                        rmse_loso=float(np.sqrt(np.mean((s.loso - s.logNf) ** 2)))))
    dd = pd.DataFrame([r for r in dom if r["model"] == m])
    dd["delta"] = dd.rmse_loso - dd.rmse_lomo
    rows.append(dict(model=m, n_domains=len(dd), n_tests=int(dd.n.sum()), macro_lomo=dd.rmse_lomo.mean(),
                     macro_loso=dd.rmse_loso.mean(), macro_delta=dd.delta.mean(), n_worse=int((dd.delta > 0).sum())))
D = pd.DataFrame(dom)
D["delta"] = D.rmse_loso - D.rmse_lomo
R = pd.DataFrame(rows)
for df, name in [(R, "loso_trees_benchmark%s.csv" % SFX), (D, "loso_trees_benchmark_by_domain%s.csv" % SFX)]:
    tmp = os.path.join(OUT, name + ".tmp")
    with io.open(tmp, "w", encoding="utf-8", newline="") as fh:
        df.to_csv(fh, index=False, float_format="%.6f")
    os.replace(tmp, os.path.join(OUT, name))
print(D.round(3).to_string())
print(R.round(3).to_string())
