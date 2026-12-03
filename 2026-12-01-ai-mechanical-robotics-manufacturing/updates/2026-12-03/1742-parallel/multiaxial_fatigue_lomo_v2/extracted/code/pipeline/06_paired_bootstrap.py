# -*- coding: utf-8 -*-
"""Material-level paired bootstrap and win/loss for the hybrid vs competitors (v4).

Every comparison now uses PER-TEST LOMO predictions on the AUDITED evaluation
set, keyed on the 41 material-condition domains, so the deep-vs-deep and the
hybrid-vs-tree comparisons share one protocol (all LOMO folds are name-keyed).

For each competitor: per-domain RMSE difference d_g = RMSE_comp - RMSE_hybrid
(positive favours the hybrid); the mean over domains is bootstrapped by resampling
domains with replacement (B = 10000), test-weighted and domain-weighted; one-sided
p = fraction of replicates <= 0; win/tie/loss counts the domains.

Reads lomo_pred_hybrid-ens3_all.csv, lomo_pred_cnnbigru-ens3_all.csv (02/04) and
lomo_pred_tab.csv (01, models Ridge/RF/XGBoost, subset 'all'); dataset_tab.csv.
Writes paired_bootstrap.csv and paired_per_domain.csv.
"""
import os
import numpy as np
import pandas as pd
from audit import audited_mask

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
RNG = np.random.default_rng(20260829)
B = 10000

tab = rd("dataset_tab.csv")
f2g = dict(zip(tab.file, tab.group))
gname = tab.groupby("group").material.first().to_dict()

def load_deep(arch):
    p = rd(f"lomo_pred_{arch}_all.csv").dropna(subset=["yp"])
    return p[["file", "y", "yp"]]

def load_tab(model):
    p = rd("lomo_pred_tab.csv")
    p = p[(p.model == model) & (p.subset == "all")].dropna(subset=["yp"])
    return p[["file", "y", "yp"]]

hyb = load_deep("hybrid-ens3")
competitors = {"CNN-BiGRU-ens3": load_deep("cnnbigru-ens3"),
               "RandomForest": load_tab("RandomForest"),
               "XGBoost": load_tab("XGBoost")}

def per_domain_rmse(h, c):
    m = h.merge(c, on="file", suffixes=("_h", "_c"))
    assert (m.y_h - m.y_c).abs().max() < 1e-6, "y mismatch between prediction files"
    m = m[audited_mask(m.file)].copy()
    m["group"] = m.file.map(f2g)
    m["se_h"] = (m.yp_h - m.y_h) ** 2
    m["se_c"] = (m.yp_c - m.y_c) ** 2
    g = m.groupby("group")
    dom = pd.DataFrame({"n": g.size(), "rmse_h": np.sqrt(g.se_h.mean()), "rmse_c": np.sqrt(g.se_c.mean())})
    dom["material"] = [gname[i] for i in dom.index]
    dom["d"] = dom.rmse_c - dom.rmse_h
    return dom, m

def boot(dvals, w, weighted):
    idx = np.arange(len(dvals)); reps = np.empty(B)
    for b in range(B):
        s = RNG.choice(idx, size=len(idx), replace=True)
        reps[b] = np.average(dvals[s], weights=w[s]) if weighted else np.mean(dvals[s])
    return float(reps.mean()), float(np.percentile(reps, 2.5)), float(np.percentile(reps, 97.5)), float(np.mean(reps <= 0))

rows, perdom = [], []
for name, comp in competitors.items():
    dom, m = per_domain_rmse(hyb, comp)
    win = int((dom.d > 1e-9).sum()); loss = int((dom.d < -1e-9).sum()); tie = len(dom) - win - loss
    pooled_h = float(np.sqrt(m.se_h.mean())); pooled_c = float(np.sqrt(m.se_c.mean()))
    for weighted, label in [(True, "test-weighted"), (False, "domain-weighted")]:
        mean_d, lo, hi, p = boot(dom.d.values, dom.n.values.astype(float), weighted)
        rows.append(dict(comparison=f"hybrid-ens3 vs {name}", unit=f"{len(dom)} domains (per-test, audited)",
                         metric=f"mean dRMSE ({label})", value=round(mean_d, 4), ci_lo=round(lo, 4),
                         ci_hi=round(hi, 4), p_one_sided=round(p, 4), win=win, tie=tie, loss=loss,
                         pooled_rmse_hybrid=round(pooled_h, 4), pooled_rmse_comp=round(pooled_c, 4)))
    d2 = dom.reset_index()[["group", "material", "n", "rmse_c", "rmse_h", "d"]].round(3)
    d2.insert(0, "competitor", name)
    perdom.append(d2)
    print(f"=== hybrid-ens3 vs {name}: pooled RMSE hybrid {pooled_h:.3f} vs {pooled_c:.3f}; W/T/L {win}/{tie}/{loss} ===")
    print("  worst for hybrid:", d2.sort_values("d").head(3)[["material", "n", "rmse_c", "rmse_h", "d"]].to_string(index=False).replace("\n", "\n  "))
    print("  best for hybrid: ", d2.sort_values("d", ascending=False).head(3)[["material", "n", "rmse_c", "rmse_h", "d"]].to_string(index=False).replace("\n", "\n  "))

out = pd.DataFrame(rows)
out.to_csv(open(os.path.join(HERE, "paired_bootstrap.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.concat(perdom, ignore_index=True).to_csv(
    open(os.path.join(HERE, "paired_per_domain.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.set_option("display.width", 220)
print("\n=== SUMMARY (audited set, 41 domains, B=10000) ===")
print(out.to_string(index=False))
print("\nWrote paired_bootstrap.csv + paired_per_domain.csv")
