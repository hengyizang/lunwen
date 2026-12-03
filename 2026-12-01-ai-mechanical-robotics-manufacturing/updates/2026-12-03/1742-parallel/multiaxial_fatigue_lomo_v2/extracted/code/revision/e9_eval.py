# -*- coding: utf-8 -*-
"""E9 evaluation (rule fixed in C:\\runs\\ijf_rev\\e9\\E9_PROTOCOL.md before any prediction existed).

Per model and external alloy: n, RMSE, bias (mean predicted - measured log life), % within factor 3; pooled R2.
Decision rule per model: statistic = mean of the 5 external per-alloy RMSEs; reference = means of 5 per-material
LOMO RMSEs drawn without replacement from the model's 40 audited-arm materials (100,000 draws, RandomState(0));
inside 2.5-97.5 % -> consistent with LOMO; above -> LOMO optimistic; below -> external alloys easier.
Intervals (E4 definitions): calibration = all 1152 LOMO residuals of the model; 'standard' half-width =
finite-sample (1 - alpha) quantile of |r|; 'distance' = |r| / sigma(d), sigma(d) = exp(a + b d) fitted on the
41 domains' mean |r| vs nearest-neighbour property distance (b >= 0), half-width q * sigma(d_external).
Nearest-neighbour distance: (E, TS, SY, NU) standardised over the 41 training domains (as E4/E6).
Usage: python e9_eval.py [external|external_sens]   Writes out/e9/<variant>/{metrics_per_alloy,decision,
coverage}.csv and summary.json.
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
VAR = sys.argv[1] if len(sys.argv) > 1 else "external"
TRAIN = os.environ.get("IJF_E9_TRAIN", "audited")      # see e9_deep.py; LOMO reference = that arm's work folder
OD = os.path.join(C.ROOT, "out", "e9", VAR if TRAIN == "audited" else VAR + "__" + TRAIN)
AN = os.path.join(C.ROOT, "work", "A1_" + TRAIN, "analysis")
sys.path.insert(0, AN)
from audit import audited_mask                                   # noqa: E402


def rd(p):
    with open(p, "r", encoding="utf-8") as fh:
        return pd.read_csv(fh)


ext = rd(os.path.join(C.DATA, VAR, "dataset_tab.csv"))
pr = rd(os.path.join(OD, "pred_trees.csv")).merge(rd(os.path.join(OD, "pred_deep.csv")).drop(columns=["material", "logNf"]),
                                                    on="file", validate="1:1")
assert list(pr.file) == list(ext.file)
MODELS = ["XGBoost", "RandomForest", "Ridge(physics)", "hybrid-ens3", "cnnbigru-ens3"]
EXTRA = ["hybrid-k0", "cnnbigru-k0"]
ALLOYS = ["42CrMo4", "18Ni300", "AM30", "AZ80", "30CrNiMo8HH"]
y = ext.logNf.values
L3 = np.log10(3)

# ---------------------------------------------------------------- LOMO reference (audited arm, headline setting)
tab = rd(os.path.join(AN, "dataset_tab.csv"))
tab = tab[np.asarray(audited_mask(tab.file), dtype=bool)].reset_index(drop=True)
from itertools import combinations                                # noqa: E402
COMB5 = np.array(list(combinations(range(40), 5)), dtype=np.int8)  # 658,008 five-material sets (exact check)
f2g, f2m = dict(zip(tab.file, tab.group)), dict(zip(tab.file, tab.material.str.strip()))
lomo = {}
pt = rd(os.path.join(AN, "lomo_pred_tab.csv"))
for m in MODELS[:3]:
    lomo[m] = pt[(pt.model == m) & (pt.subset == "all")][["file", "y", "yp"]]
for m in MODELS[3:]:
    lomo[m] = rd(os.path.join(AN, "lomo_pred_%s_all.csv" % m))[["file", "y", "yp"]]
for m in lomo:
    p = lomo[m]
    p = p[np.asarray(audited_mask(p.file), dtype=bool)].reset_index(drop=True)
    assert len(p) == 1152, (m, len(p))
    p["mat"], p["group"] = p.file.map(f2m), p.file.map(f2g)
    p["absres"] = (p.y - p.yp).abs()
    lomo[m] = p

# nearest-neighbour property distance
prop = tab.groupby("group")[["E", "TS", "SY", "NU"]].first().sort_index()
sc = StandardScaler().fit(prop.values.astype(float))
Pg = sc.transform(prop.values.astype(float))
# domain distances to the nearest TRAINING domain (same-material 7075 sibling excluded; fix 2026-11-04, see
# code/domain_distance.py); same z-scoring over the 41 domains, so nn_ext is unaffected
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from domain_distance import domain_distances
nn_dom = domain_distances(tab).set_index("group").nn_euclidean.to_dict()
eprop = ext.groupby("material")[["E", "TS", "SY", "NU"]].first()
Pe = sc.transform(eprop.values.astype(float))
nn_ext = {a: float(np.min(np.linalg.norm(Pg - Pe[i], axis=1))) for i, a in enumerate(eprop.index)}
nearest = {a: tab.groupby("group").material.first()[prop.index[int(np.argmin(np.linalg.norm(Pg - Pe[i], axis=1)))]]
           for i, a in enumerate(eprop.index)}


def met(yy, pp):
    e = pp - yy
    return dict(n=len(yy), RMSE=float(np.sqrt(np.mean(e ** 2))), bias=float(np.mean(e)),
                within3=float(np.mean(np.abs(e) <= L3) * 100))


rows, dec, cov = [], [], []
rng_draws = {}
for m in MODELS + EXTRA:
    pp = pr[m].values
    for a in ALLOYS:
        s = (ext.material == a).values
        rows.append(dict(model=m, alloy=a, nn_dist=round(nn_ext[a], 3), nearest_of_40=nearest[a], **met(y[s], pp[s])))
    e = pp - y
    rows.append(dict(model=m, alloy="pooled (328)" if len(y) == 328 else "pooled (%d)" % len(y), nn_dist=np.nan,
                     nearest_of_40="", R2=float(1 - np.sum(e ** 2) / np.sum((y - y.mean()) ** 2)), **met(y, pp)))
M = pd.DataFrame(rows)

for m in MODELS:
    L = lomo[m]
    per_mat = L.groupby("mat").apply(lambda g: float(np.sqrt(np.mean((g.yp - g.y) ** 2))))
    assert len(per_mat) == 40
    ext_r = M[(M.model == m) & M.alloy.isin(ALLOYS)].set_index("alloy").RMSE
    stat = float(ext_r.mean())
    rng = np.random.RandomState(0)
    v = per_mat.values
    draws = np.array([v[rng.choice(40, 5, replace=False)].mean() for _ in range(100000)])
    lo, hi = np.percentile(draws, [2.5, 97.5])
    pct = float(np.mean(draws < stat) * 100)
    pct_exact = float(np.mean(v[COMB5].mean(axis=1) < stat) * 100)     # all C(40,5) sets (check, 2026-11-04)
    verdict = ("external error is consistent with the LOMO estimate" if lo <= stat <= hi else
               ("LOMO is optimistic for genuinely new alloys" if stat > hi else
                "the external alloys were easier than a typical LOMO alloy"))
    d = dict(model=m, ext_mean_alloy_RMSE=round(stat, 4), lomo_mean_material_RMSE=round(float(v.mean()), 4),
             ref_2p5=round(float(lo), 4), ref_97p5=round(float(hi), 4), percentile=round(pct, 1),
             percentile_exact=round(pct_exact, 1), verdict=verdict,
             lomo_pooled_RMSE=round(float(np.sqrt(np.mean((L.yp - L.y) ** 2))), 4),
             ext_pooled_RMSE=round(float(M[(M.model == m) & ~M.alloy.isin(ALLOYS)].RMSE.iloc[0]), 4))
    for a in ALLOYS:
        d["pct_" + a] = round(float(np.mean(v < ext_r[a]) * 100), 1)
    dec.append(d)
    # intervals
    n = len(L)
    for alpha in (0.10, 0.32):
        lev = min(np.ceil((n + 1) * (1 - alpha)) / n, 1.0)
        h_std = float(np.quantile(L.absres.values, lev))
        dm = L.assign(dist=L.group.map(nn_dom)).groupby("group").agg(mr=("absres", "mean"), dist=("dist", "first"))
        A = np.column_stack([np.ones(len(dm)), dm.dist.values])
        aa, bb = np.linalg.lstsq(A, np.log(np.maximum(dm.mr.values, 1e-6)), rcond=None)[0]
        bb = max(bb, 0.0)
        q = float(np.quantile(L.absres.values / np.exp(aa + bb * L.group.map(nn_dom).values), lev))
        for a in ALLOYS:
            s = (ext.material == a).values
            r = np.abs(pr[m].values[s] - y[s])
            h_d = q * float(np.exp(aa + bb * nn_ext[a]))
            cov.append(dict(model=m, alpha=alpha, alloy=a, n=int(s.sum()), half_std=round(h_std, 3),
                            cov_std=round(float(np.mean(r <= h_std)), 3), half_dist=round(h_d, 3),
                            cov_dist=round(float(np.mean(r <= h_d)), 3)))
D = pd.DataFrame(dec)
CV = pd.DataFrame(cov)
for name, df in (("metrics_per_alloy", M), ("decision", D), ("coverage", CV)):
    C.atomic_write_text(os.path.join(OD, name + ".csv"), C.df_to_csv_text(df))
pooled_cov = CV.groupby(["model", "alpha"]).apply(
    lambda g: pd.Series(dict(cov_std=float(np.average(g.cov_std, weights=g.n)), cov_dist=float(np.average(g.cov_dist, weights=g.n)),
                             worst_std=float(g.cov_std.min()), worst_dist=float(g.cov_dist.min())))).reset_index()
C.atomic_write_text(os.path.join(OD, "coverage_pooled.csv"), C.df_to_csv_text(pooled_cov))
C.atomic_write_json(os.path.join(OD, "summary.json"), dict(variant=VAR, n_external=int(len(ext)),
                                                          nn_ext=nn_ext, nearest=nearest,
                                                          nn_lomo_range=[min(nn_dom.values()), max(nn_dom.values())]))
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)
print(M.round(3).to_string(index=False))
print(D.to_string(index=False))
print(pooled_cov.round(3).to_string(index=False))
print("NN distance: external", {k: round(v, 2) for k, v in nn_ext.items()}, "| LOMO domains range",
      round(min(nn_dom.values()), 2), "-", round(max(nn_dom.values()), 2))
