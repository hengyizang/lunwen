# -*- coding: utf-8 -*-
"""E6 (R1.6): partial Spearman correlation of per-domain LOMO RMSE with property isolation (Figure 6),
controlling for domain size, stress-controlled share, the elevated-temperature flag, mean log life and
within-domain life spread. All five models.

Partial Spearman = Pearson correlation of the residuals of rank(RMSE) and rank(distance) after OLS (with
intercept) on the ranks of the covariates. p-value: Freedman-Lane permutation (10^4 draws, two-sided): the
reduced-model residuals of rank(RMSE) are permuted, added back to the reduced-model fit and RE-residualised on
the covariates before correlating with the residualised rank(distance). With no covariates this is the plain
permutation test of Spearman's rho.

Revised 2026-11-04 after the blind recomputation (verify/e4_e6):
 - the earlier version correlated the permuted residuals directly (Kennedy's scheme, known to be liberal)
   although its docstring said Freedman-Lane -> its p-values were too small (RF 0.037 vs ~0.05);
 - Ridge(physics) was missing;
 - distances come from code/domain_distance.py: nearest TRAINING domain (same-material 7075 sibling
   excluded) and the Mahalanobis distance to the centroid of the training domains (the paper's measure);
   nn_mahalanobis and the v4 definitions are reported as well;
 - single-covariate partials now carry their own 10^4-draw p-values.
Per-domain RMSE is computed here from the LOMO prediction files and checked against ood_distance.csv.
Usage: post_partial_corr.py <analysis folder> [tag]
Writes out/post/partial_corr[_tag].csv and out/post/domain_table[_tag].csv (distances, covariates, RMSE).
"""
import glob
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
d = sys.argv[1]
TAG = ("_" + sys.argv[2]) if len(sys.argv) > 2 else ""
OUT = r"C:\runs\ijf_rev\out\post"
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, d)
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
from audit import audited_mask
from domain_distance import domain_distances

rd = lambda f: pd.read_csv(open(os.path.join(d, f), encoding="utf-8"), float_precision="round_trip")
tab = rd("dataset_tab.csv")
tab = tab[np.asarray(audited_mask(tab.file), dtype=bool)].reset_index(drop=True)
f2g = dict(zip(tab.file, tab.group))
cov = tab.groupby("group").agg(n_tests=("file", "size"), stress_share=("ctrl", lambda s: float((s == "stress").mean())),
                               hot=("temp_C", lambda t: float((t > 100).any())),
                               mean_logN=("logNf", "mean"), sd_logN=("logNf", "std")).reset_index()
COVS = ["n_tests", "stress_share", "hot", "mean_logN", "sd_logN"]

preds = {}
for f in sorted(glob.glob(os.path.join(d, "lomo_pred_*-ens3_all.csv"))):
    preds[os.path.basename(f).split("_")[2]] = rd(os.path.basename(f))
pt = rd("lomo_pred_tab.csv")
for m in ("XGBoost", "RandomForest", "Ridge(physics)"):
    preds[m] = pt[(pt.model == m) & (pt.subset == "all")][["file", "y", "yp"]].copy()
MODELS = list(preds)
df = domain_distances(tab).merge(cov, on="group")
for m, p in preds.items():
    p = p[np.asarray(audited_mask(p.file), dtype=bool)]
    assert len(p) == len(tab), m
    r = p.assign(group=p.file.map(f2g), se=(p.y - p.yp) ** 2).groupby("group").se.mean() ** 0.5
    df[m] = df.group.map(r)
assert len(df) == 41 and not df.isna().any().any()

# consistency with the stored v4-pipeline table (old distance definitions, 4 dp)
ood = rd("ood_distance.csv").set_index("group")
chk = df.set_index("group")
assert np.allclose(chk.nn_euclidean_v4, ood.nn_euclidean.reindex(chk.index), atol=1e-4)
assert np.allclose(chk.mahalanobis_v4, ood.mahalanobis.reindex(chk.index), atol=1e-4)
for m in MODELS:
    if m in ood.columns:
        assert np.allclose(chk[m], ood[m].reindex(chk.index), atol=1e-3), m

rng = np.random.default_rng(20261104)
NPERM = 10000


def design(Z):
    cols = [np.ones(len(df))] + [rankdata(z) for z in np.asarray(Z, float).reshape(len(df), -1).T]
    X = np.column_stack(cols)
    return np.eye(len(df)) - X @ np.linalg.pinv(X)            # residual-maker M


def partial_fl(yv, xv, Z):
    M = design(Z)
    ry, rx = M @ rankdata(yv), M @ rankdata(xv)
    obs = float(ry @ rx / (np.linalg.norm(ry) * np.linalg.norm(rx)))
    perm = np.argsort(rng.random((NPERM, len(ry))), axis=1)
    R = ry[perm] @ M                                           # permuted reduced residuals, re-residualised
    rp = R @ rx / (np.linalg.norm(R, axis=1) * np.linalg.norm(rx))
    return obs, (int(np.sum(np.abs(rp) >= abs(obs) - 1e-12)) + 1) / (NPERM + 1)


rows = []
for m in MODELS:
    for dist in ("nn_euclidean", "mahalanobis", "nn_mahalanobis", "nn_euclidean_v4", "mahalanobis_v4"):
        x, y = df[dist].values, df[m].values
        rho0, p0 = partial_fl(y, x, np.empty((len(df), 0)))
        assert abs(rho0 - spearmanr(x, y).correlation) < 1e-10
        r_all, p_all = partial_fl(y, x, df[COVS].values)
        row = dict(model=m, distance=dist, spearman=round(rho0, 3), p_spearman=round(p0, 4),
                   partial_all=round(r_all, 3), p_all=round(p_all, 4))
        for c in COVS:
            r1, p1 = partial_fl(y, x, df[[c]].values)
            row["partial_" + c], row["p_" + c] = round(r1, 3), round(p1, 4)
        rows.append(row)
        print({k: row[k] for k in ("model", "distance", "spearman", "p_spearman", "partial_all", "p_all")}, flush=True)
pd.DataFrame(rows).to_csv(open(os.path.join(OUT, "partial_corr%s.csv" % TAG), "w", encoding="utf-8", newline=""),
                          index=False)
df.round(4).to_csv(open(os.path.join(OUT, "domain_table%s.csv" % TAG), "w", encoding="utf-8", newline=""), index=False)
print("written", os.path.join(OUT, "partial_corr%s.csv" % TAG))
