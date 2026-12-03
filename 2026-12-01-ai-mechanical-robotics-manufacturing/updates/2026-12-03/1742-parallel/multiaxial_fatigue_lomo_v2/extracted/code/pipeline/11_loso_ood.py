# -*- coding: utf-8 -*-
"""Roadmap items 8 and 4-extra: source-leakage (LOSO) and OOD-distance analyses.

PART 1 -- leave-one-source-out (LOSO) sensitivity.
LOMO removes the target material but can leave OTHER materials from the same
laboratory/publication in training, so a source-specific signature may survive.
Three sources contribute more than one domain: Pejkowski et al. (2019) 4,
Wu et al. (2014) 3, Hoffmeyer et al. (2006) 2 -- nine domains in total. For the
tabular learners (which retrain in seconds) we recompute the benchmark under a
strict leave-one-source-out protocol and compare, on the SAME nine domains, the
LOMO error (same-source material may be in training) with the LOSO error (the
whole source is held out). The difference isolates the source effect.

PART 2 -- OOD-distance analysis.
Does a held-out domain's error grow with its distance from the training
materials in standardised property space? For every domain we compute the
Mahalanobis and nearest-neighbour Euclidean distance of its property vector
(E, TS, SY, NU) from the other 40 domains, then correlate distance against the
per-domain LOMO RMSE of each model (Spearman + Pearson, with a permutation p).

Outputs: loso_sensitivity.csv, loso_by_domain.csv, ood_distance.csv,
ood_correlation.csv  (+ console summary).
"""
import os
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, pearsonr
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score
from audit import audited_mask

try:
    from xgboost import XGBRegressor
    HAVE_XGB = True
except Exception:
    HAVE_XGB = False

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
RNG = np.random.default_rng(20260910)

tab = rd("dataset_tab.csv")
tab["mat"] = tab.material.str.strip()
gmap = rd("group_material_map.csv")
g2src = dict(zip(gmap.group, gmap.source))
g2mat = dict(zip(gmap.group, gmap.material))
tab["source"] = tab.group.map(g2src)
assert tab.source.notna().all(), "unmapped group -> source"

FEATS = ["E", "TS", "SY", "NU", "temp_C", "amp1_n", "mean1_n", "amp2_n",
         "mean2_n", "np_factor", "path_len", "FS", "SWT", "logFS", "logSWT"]
FEATS = [c for c in FEATS if c in tab.columns]
X_all = tab[FEATS].values.astype(float)
y_all = tab.logNf.values.astype(float)
aud = audited_mask(tab.file)

def models():
    m = {"RandomForest": RandomForestRegressor(n_estimators=400, random_state=0, n_jobs=-1),
         "Ridge(physics)": Ridge(alpha=1.0)}
    if HAVE_XGB:
        m["XGBoost"] = XGBRegressor(n_estimators=400, max_depth=4, learning_rate=0.06,
                                    subsample=0.9, colsample_bytree=0.9, random_state=0,
                                    n_jobs=-1, verbosity=0)
    return m

def fit_predict(name, mdl, tr, te):
    sc = StandardScaler().fit(X_all[tr])
    mdl.fit(sc.transform(X_all[tr]), y_all[tr])
    return mdl.predict(sc.transform(X_all[te]))

# ---------------------------------------------------------------- PART 1: LOSO
mats = sorted(tab.mat.unique())
srcs = sorted(tab.source.unique())
multi = [s for s in srcs if tab[tab.source == s].mat.nunique() > 1]
print("sources: %d | multi-domain sources: %d -> %s" % (len(srcs), len(multi), multi))

rows_dom = []
for name in models():
    # LOMO: hold out one material at a time
    pred_lomo = np.full(len(tab), np.nan)
    for m in mats:
        te = (tab.mat == m).values
        pred_lomo[te] = fit_predict(name, models()[name], ~te, te)
    # LOSO: hold out the whole source
    pred_loso = np.full(len(tab), np.nan)
    for s in srcs:
        te = (tab.source == s).values
        pred_loso[te] = fit_predict(name, models()[name], ~te, te)
    for g, sub in tab.groupby("group"):
        idx = sub.index.values
        keep = idx[aud[idx]]
        if len(keep) == 0:
            continue
        e_lomo = pred_lomo[keep] - y_all[keep]
        e_loso = pred_loso[keep] - y_all[keep]
        rows_dom.append(dict(model=name, group=g, material=g2mat[g], source=g2src[g],
                             n=len(keep),
                             multi_domain_source=g2src[g] in multi,
                             rmse_lomo=float(np.sqrt((e_lomo ** 2).mean())),
                             rmse_loso=float(np.sqrt((e_loso ** 2).mean()))))

dom = pd.DataFrame(rows_dom)
dom["delta"] = dom.rmse_loso - dom.rmse_lomo          # >0 = LOSO worse
dom.round(4).to_csv(open(os.path.join(HERE, "loso_by_domain.csv"), "w",
                         encoding="utf-8", newline=""), index=False)

summ = []
for name, gg in dom.groupby("model"):
    sub = gg[gg.multi_domain_source]
    # pooled over the affected tests only
    summ.append(dict(model=name,
                     n_domains_affected=len(sub),
                     n_tests_affected=int(sub.n.sum()),
                     macro_rmse_lomo_affected=round(float(sub.rmse_lomo.mean()), 4),
                     macro_rmse_loso_affected=round(float(sub.rmse_loso.mean()), 4),
                     delta_affected=round(float(sub.delta.mean()), 4),
                     macro_rmse_lomo_all=round(float(gg.rmse_lomo.mean()), 4),
                     macro_rmse_loso_all=round(float(gg.rmse_loso.mean()), 4),
                     delta_all=round(float(gg.delta.mean()), 4)))
loso = pd.DataFrame(summ)
loso.to_csv(open(os.path.join(HERE, "loso_sensitivity.csv"), "w",
                 encoding="utf-8", newline=""), index=False)
print("\n=== PART 1: LOSO sensitivity (macro-RMSE, decades) ===")
print(loso.to_string(index=False))

# ------------------------------------------------------- PART 2: OOD distance
prop = (tab.groupby("group")[["E", "TS", "SY", "NU"]].first()
        .reindex(sorted(tab.group.unique())))
P = StandardScaler().fit_transform(prop.values.astype(float))
groups = list(prop.index)

rows = []
for i, g in enumerate(groups):
    others = np.delete(P, i, axis=0)
    mu = others.mean(axis=0)
    cov = np.cov(others, rowvar=False)
    inv = np.linalg.pinv(cov)
    d = P[i] - mu
    maha = float(np.sqrt(max(d @ inv @ d, 0.0)))
    nn = float(np.min(np.linalg.norm(others - P[i], axis=1)))
    rows.append(dict(group=g, material=g2mat[g], mahalanobis=round(maha, 4),
                     nn_euclidean=round(nn, 4)))
ood = pd.DataFrame(rows)

# per-domain LOMO RMSE of the reported models (deep + tabular), audited set
def per_domain_rmse_from_preds(df):
    df = df.dropna(subset=["yp"]).copy()
    df = df[audited_mask(df.file)]
    f2g = dict(zip(tab.file, tab.group))
    df["group"] = df.file.map(f2g)
    g = df.groupby("group")
    return np.sqrt(((df.yp - df.y) ** 2).groupby(df.group).mean())

curves = {}
for arch in ("hybrid-ens3", "cnnbigru-ens3"):
    p = rd("lomo_pred_%s_all.csv" % arch)
    curves[arch] = per_domain_rmse_from_preds(p)
pt = rd("lomo_pred_tab.csv")
for model in ("XGBoost", "RandomForest"):
    p = pt[(pt.model == model) & (pt.subset == "all")]
    curves[model] = per_domain_rmse_from_preds(p)

for k, v in curves.items():
    ood[k] = ood.group.map(v)
ood.round(4).to_csv(open(os.path.join(HERE, "ood_distance.csv"), "w",
                         encoding="utf-8", newline=""), index=False)

def perm_p(x, y, obs, n=10000):
    cnt = 0
    for _ in range(n):
        if abs(spearmanr(x, RNG.permutation(y)).correlation) >= abs(obs):
            cnt += 1
    return (cnt + 1) / (n + 1)

crows = []
for dist in ("mahalanobis", "nn_euclidean"):
    for k in curves:
        m = ood[[dist, k]].dropna()
        rs = spearmanr(m[dist], m[k]).correlation
        rp = pearsonr(m[dist], m[k])[0]
        crows.append(dict(distance=dist, model=k, n_domains=len(m),
                          spearman=round(float(rs), 3), pearson=round(float(rp), 3),
                          perm_p=round(perm_p(m[dist].values, m[k].values, rs), 4)))
corr = pd.DataFrame(crows)
corr.to_csv(open(os.path.join(HERE, "ood_correlation.csv"), "w",
                 encoding="utf-8", newline=""), index=False)
print("\n=== PART 2: OOD distance vs per-domain LOMO RMSE ===")
print(corr.to_string(index=False))
print("\nMost isolated domains (Mahalanobis):")
print(ood.sort_values("mahalanobis", ascending=False)
      .head(6)[["material", "mahalanobis", "nn_euclidean", "hybrid-ens3"]]
      .to_string(index=False))
print("\nWrote loso_sensitivity.csv, loso_by_domain.csv, ood_distance.csv, ood_correlation.csv")
