# -*- coding: utf-8 -*-
"""Group-aware LOMO conformal intervals with the full coverage battery.

Addresses IJF reviewer risk #1: the earlier pooled split-conformal reported a
single averaged coverage and implied a distribution-free guarantee. Under LOMO
the calibration materials and the held-out material are NOT exchangeable, so the
guarantee does not transfer; coverage here is reported as EMPIRICAL, keyed on the
41 material-condition domains (not the 40 names), with pooled, macro, and
worst-domain figures separated.

Method (grouped cross-conformal, leakage-free at the material level):
  For each held-out domain d, the nonconformity quantile q_d is taken from the
  pooled |residual| of ALL OTHER domains' own LOMO predictions (each of those
  residuals was produced with that domain held out of training in its own fold),
  then applied to the held-out domain d. This calibrates on materials the model
  was allowed to see, exactly as at deployment for a new alloy.

Reads  lomo_pred_<arch>-ens3_all.csv  +  dataset_tab.csv  (file -> group).
Writes conformal.csv              (back-compatible summary: pooled coverage/width)
       conformal_battery.csv      (pooled/macro/worst + width stats per arch/alpha)
       conformal_per_domain.csv   (coverage + width for every arch/alpha/domain)
"""
import os, glob
import numpy as np
import pandas as pd
from audit import audited_mask   # headline = audited evaluation set (1155 tests)

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))

tab = rd("dataset_tab.csv")
f2g = dict(zip(tab.file, tab.group))
gname = tab.groupby("group").material.first().to_dict()
gmode = tab.groupby("group").ctrl.agg(lambda s: "+".join(sorted(s.unique()))).to_dict()

ALPHAS = (0.10, 0.32)                     # 90% and 68% targets
summary, battery, perdom = [], [], []

# Every model that has per-test LOMO predictions enters the comparison. Before
# 2026-09-26 only the *-ens3 deep models were globbed here, so "narrowest
# intervals" could only ever mean "narrower than the other deep model" -- the
# trees were structurally excluded from their own comparison.
MODELS = []
for f in sorted(glob.glob(os.path.join(HERE, "lomo_pred_*-ens3_all.csv"))):
    MODELS.append((os.path.basename(f).split("_")[2],
                   rd(os.path.basename(f)).dropna().copy()))
_tab = rd("lomo_pred_tab.csv")
for m in ("XGBoost", "RandomForest", "Ridge(physics)"):
    sub = _tab[(_tab.model == m) & (_tab.subset == "all")].dropna(subset=["yp"])
    if len(sub):
        MODELS.append((m, sub[["file", "y", "yp"]].copy()))

for arch, p in MODELS:
    p = p[audited_mask(p.file)].reset_index(drop=True)      # audited evaluation set
    p["group"] = p.file.map(f2g)
    if p.group.isna().any():
        raise SystemExit(f"{arch}: {p.group.isna().sum()} unmapped files")
    p["absres"] = (p.y - p.yp).abs()
    groups = sorted(p.group.unique())

    for alpha in ALPHAS:
        target = 1 - alpha
        # grouped cross-conformal: q_d from other domains' residuals
        covered = np.zeros(len(p), dtype=bool)
        halfw = np.full(len(p), np.nan)
        for d in groups:
            cal = p[p.group != d]
            te = p.group == d
            # finite-sample conformal quantile level on the calibration pool
            n = len(cal)
            lvl = min(np.ceil((n + 1) * (1 - alpha)) / n, 1.0)
            q = np.quantile(cal.absres.values, lvl)
            covered[te.values] = (p.loc[te, "absres"] <= q).values
            halfw[te.values] = q
        p["_cov"] = covered
        p["_half"] = halfw

        # ---- per-domain coverage & width ----
        gd = p.groupby("group")
        dom_cov = gd["_cov"].mean()
        dom_half = gd["_half"].first()            # constant within a fold
        dom_n = gd.size()
        for d in groups:
            perdom.append(dict(arch=arch, alpha=alpha, target=round(target, 2),
                               group=d, material=gname[d], mode=gmode[d],
                               n=int(dom_n[d]),
                               coverage=round(float(dom_cov[d]), 3),
                               half_decades=round(float(dom_half[d]), 3),
                               factor=round(10 ** float(dom_half[d]), 1)))

        # ---- aggregate battery ----
        pooled_cov = float(p["_cov"].mean())                  # test-weighted
        macro_cov = float(dom_cov.mean())                     # domain-weighted
        worst_cov = float(dom_cov.min())
        worst_dom = gname[int(dom_cov.idxmin())]
        zero_doms = "; ".join(gname[int(d)] for d in dom_cov.index[dom_cov.values <= 1e-9])
        half_doms = "; ".join(gname[int(d)] for d in dom_cov.index[(dom_cov.values > 1e-9) & (dom_cov.values <= 0.5)])
        med_half = float(np.median(dom_half))
        iqr_half = float(np.subtract(*np.percentile(dom_half, [75, 25])))
        macro_half = float(dom_half.mean())                   # domain-weighted half-width
        pooled_half = float(p["_half"].mean())                # test-weighted half-width
        battery.append(dict(
            arch=arch, alpha=alpha, target=round(target, 2),
            pooled_coverage=round(pooled_cov, 3),
            macro_coverage=round(macro_cov, 3),
            worst_domain_coverage=round(worst_cov, 3),
            worst_domain=worst_dom, zero_coverage_domains=zero_doms,
            half_or_less_domains=half_doms,
            median_half_decades=round(med_half, 3),
            iqr_half_decades=round(iqr_half, 3),
            macro_half_decades=round(macro_half, 3),
            median_factor=round(10 ** med_half, 1)))

        # ---- back-compatible summary row (matches old conformal.csv schema) ----
        summary.append(dict(arch=arch, alpha=alpha, coverage=round(macro_cov, 3),
                            target=round(target, 2),
                            width_decades=round(2 * macro_half, 2),
                            width_factor=round(10 ** macro_half, 1)))

pd.DataFrame(summary).to_csv(
    open(os.path.join(HERE, "conformal.csv"), "w", encoding="utf-8", newline=""), index=False)
bat = pd.DataFrame(battery)
bat.to_csv(open(os.path.join(HERE, "conformal_battery.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.DataFrame(perdom).to_csv(
    open(os.path.join(HERE, "conformal_per_domain.csv"), "w", encoding="utf-8", newline=""), index=False)

pd.set_option("display.width", 200, "display.max_columns", 20)
print("=== CONFORMAL BATTERY (grouped cross-conformal, 41 domains) ===")
print(bat.to_string(index=False))
print("\nWrote conformal.csv, conformal_battery.csv, conformal_per_domain.csv")
print("\nWorst domains at 90% target:")
w = pd.DataFrame(perdom)
w90 = w[w.alpha == 0.10].sort_values("coverage").groupby("arch").head(3)
print(w90[["arch", "material", "mode", "n", "coverage", "factor"]].to_string(index=False))
