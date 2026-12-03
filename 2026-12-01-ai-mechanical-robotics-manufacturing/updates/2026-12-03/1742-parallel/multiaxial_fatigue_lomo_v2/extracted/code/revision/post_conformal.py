# -*- coding: utf-8 -*-
"""E4 (R1.3, R2.5): why coverage fails on the hardest alloys, and two remedies.

Same grouped cross-conformal construction and quantile level as 05_conformal.py
(calibration = the other domains' own LOMO residuals; audited tests; 41 domains):
  standard   q from |r| of the calibration pool                 (= 05_conformal.py)
  distance   s = |r| / sigma(d_g), sigma(d) = exp(a + b d) fitted by OLS on log mean|r|
             of the CALIBRATION domains against their nearest-neighbour property
             distance (b >= 0 enforced); half-width q_s * sigma(d_target)
  mondrian   calibration pool restricted to domains of the same control mode
E4a: Spearman correlation of per-domain coverage (standard, 90%) with the
nearest-neighbour distance, permutation p (10^5 draws; 10^4 before 2026-11-04).
Distance = to the nearest TRAINING domain (same-material sibling excluded, code/domain_distance.py;
fix 2026-11-04 after the blind recomputation); the v4 all-other-domains values are reported alongside (_v4).
These variants are exploratory: they are evaluated on the same LOMO folds.
Usage: post_conformal.py <analysis folder>
Writes out/post/conformal_variants.csv, conformal_variants_per_domain.csv, coverage_vs_distance.csv
"""
import glob
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr
from sklearn.preprocessing import StandardScaler

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
d = sys.argv[1]
TAG = ("_" + sys.argv[2]) if len(sys.argv) > 2 else ""      # e.g. 'tuned' -> conformal_variants_tuned.csv
OUT = r"C:\runs\ijf_rev\out\post"
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, d)
from audit import audited_mask
rd = lambda f: pd.read_csv(open(os.path.join(d, f), encoding="utf-8"), float_precision="round_trip")
tab = rd("dataset_tab.csv")
f2g = dict(zip(tab.file, tab.group))
gmode = tab.groupby("group").ctrl.agg(lambda s: "+".join(sorted(s.unique()))).to_dict()
# distance to the nearest TRAINING domain: the same-material sibling (7075) is excluded (fix 2026-11-04,
# code/domain_distance.py); the v4 definition is kept in the per-domain output as nn_dist_v4
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from domain_distance import domain_distances
_dd = domain_distances(tab[np.asarray(audited_mask(tab.file), dtype=bool)]).set_index("group")
nn = _dd.nn_euclidean.to_dict()
nn_v4 = _dd.nn_euclidean_v4.to_dict()
NPERM = 100000                                               # E4a permutations (was 10^4; p near 0.05 for 2 models)

MODELS = []
for f in sorted(glob.glob(os.path.join(d, "lomo_pred_*-ens3_all.csv"))):
    MODELS.append((os.path.basename(f).split("_")[2], rd(os.path.basename(f))))
pt = rd("lomo_pred_tab.csv")
for m in ("XGBoost", "RandomForest", "Ridge(physics)"):
    s = pt[(pt.model == m) & (pt.subset == "all")]
    if len(s):
        MODELS.append((m, s[["file", "y", "yp"]].copy()))


def qlevel(n, alpha):
    return min(np.ceil((n + 1) * (1 - alpha)) / n, 1.0)


rng = np.random.default_rng(20261103)
bat, per, cvd = [], [], []
for arch, p in MODELS:
    p = p[np.asarray(audited_mask(p.file), dtype=bool)].reset_index(drop=True)
    p["group"] = p.file.map(f2g)
    p["absres"] = (p.y - p.yp).abs()
    p["dist"] = p.group.map(nn)
    groups = sorted(p.group.unique())
    for alpha in (0.10, 0.32):
        for method in ("standard", "distance", "mondrian"):
            cov = np.zeros(len(p), bool)
            half = np.full(len(p), np.nan)
            for g in groups:
                te = (p.group == g).values
                cal = p[~te]
                if method == "mondrian":
                    cal = cal[cal.group.map(gmode) == gmode[g]]
                    if cal.group.nunique() < 3:          # too few same-mode domains: fall back
                        cal = p[~te]
                if method == "distance":
                    dm = cal.groupby("group").agg(mr=("absres", "mean"), dist=("dist", "first"))
                    A = np.column_stack([np.ones(len(dm)), dm.dist.values])
                    a, b = np.linalg.lstsq(A, np.log(np.maximum(dm.mr.values, 1e-6)), rcond=None)[0]
                    b = max(b, 0.0)
                    sig_cal = np.exp(a + b * cal.dist.values)
                    q = np.quantile(cal.absres.values / sig_cal, qlevel(len(cal), alpha))
                    h = q * float(np.exp(a + b * nn[g]))
                else:
                    h = np.quantile(cal.absres.values, qlevel(len(cal), alpha))
                cov[te] = p.absres.values[te] <= h
                half[te] = h
            p["_c"], p["_h"] = cov, half
            gd = p.groupby("group")
            dc, dh = gd["_c"].mean(), gd["_h"].first()
            for g in groups:
                per.append(dict(arch=arch, alpha=alpha, method=method, group=g, mode=gmode[g], nn_dist=round(nn[g], 4),
                                nn_dist_v4=round(nn_v4[g], 4),
                                coverage=round(float(dc[g]), 3), half_decades=round(float(dh[g]), 3)))
            bat.append(dict(arch=arch, alpha=alpha, method=method, pooled_coverage=round(float(cov.mean()), 3),
                            macro_coverage=round(float(dc.mean()), 3), worst_domain_coverage=round(float(dc.min()), 3),
                            n_domains_below_0p8_target=int((dc < 0.8 * (1 - alpha)).sum()),
                            macro_half_decades=round(float(dh.mean()), 3),
                            pooled_half_decades=round(float(np.mean(half)), 3)))
            if method == "standard" and alpha == 0.10:
                yv = dc.reindex(groups).values
                ry = rankdata(yv) - rankdata(yv).mean()
                rec = dict(arch=arch)
                for key, dmap in (("", nn), ("_v4", nn_v4)):
                    x = np.array([dmap[g] for g in groups])
                    rho = spearmanr(x, yv).correlation
                    rx = rankdata(x) - rankdata(x).mean()
                    perm = np.argsort(rng.random((NPERM, len(ry))), axis=1)
                    rp = ry[perm] @ rx / (np.linalg.norm(ry) * np.linalg.norm(rx))   # Spearman of permuted ranks
                    assert abs(float(ry @ rx / (np.linalg.norm(ry) * np.linalg.norm(rx))) - rho) < 1e-12
                    rec["spearman_coverage_vs_nn" + key] = round(float(rho), 3)
                    rec["perm_p" + key] = round((int(np.sum(np.abs(rp) >= abs(rho) - 1e-12)) + 1) / (NPERM + 1), 4)
                cvd.append(rec)
pd.DataFrame(bat).to_csv(open(os.path.join(OUT, "conformal_variants%s.csv" % TAG), "w", encoding="utf-8", newline=""), index=False)
pd.DataFrame(per).to_csv(open(os.path.join(OUT, "conformal_variants_per_domain%s.csv" % TAG), "w", encoding="utf-8", newline=""), index=False)
pd.DataFrame(cvd).to_csv(open(os.path.join(OUT, "coverage_vs_distance%s.csv" % TAG), "w", encoding="utf-8", newline=""), index=False)
print(pd.DataFrame(bat).to_string(index=False))
print(pd.DataFrame(cvd).to_string(index=False))
