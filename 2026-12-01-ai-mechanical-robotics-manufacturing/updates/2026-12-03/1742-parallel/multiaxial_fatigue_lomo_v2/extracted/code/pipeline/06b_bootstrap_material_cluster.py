# -*- coding: utf-8 -*-
"""Roadmap item 4: paired bootstrap with the NOMINAL MATERIAL as the resampling
unit (40 clusters), so the two 7075-T651 domains, which are held out jointly in
LOMO, are also resampled jointly. 06_paired_bootstrap.py keeps the 41
property-defined domains; this script is the sensitivity check on that choice.

Writes paired_bootstrap_material40.csv next to the 41-domain file.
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
tab["mat"] = tab.material.str.strip()
f2m = dict(zip(tab.file, tab.mat))          # nominal material name = LOMO fold key

def load_deep(arch):
    p = rd("lomo_pred_%s_all.csv" % arch).dropna(subset=["yp"])
    return p[["file", "y", "yp"]]

def load_tab(model):
    p = rd("lomo_pred_tab.csv")
    p = p[(p.model == model) & (p.subset == "all")].dropna(subset=["yp"])
    return p[["file", "y", "yp"]]

hyb = load_deep("hybrid-ens3")
competitors = [("CNN-BiGRU-ens3", load_deep("cnnbigru-ens3")),
               ("RandomForest", load_tab("RandomForest")),
               ("XGBoost", load_tab("XGBoost"))]

def per_material_rmse(h, c):
    m = h.merge(c, on="file", suffixes=("_h", "_c"))
    assert (m.y_h - m.y_c).abs().max() < 1e-6, "y mismatch between prediction files"
    m = m[audited_mask(m.file)].copy()
    m["mat"] = m.file.map(f2m)
    m["se_h"] = (m.yp_h - m.y_h) ** 2
    m["se_c"] = (m.yp_c - m.y_c) ** 2
    g = m.groupby("mat")
    dom = pd.DataFrame({"n": g.size(),
                        "rmse_h": np.sqrt(g.se_h.mean()),
                        "rmse_c": np.sqrt(g.se_c.mean())})
    dom["d"] = dom.rmse_c - dom.rmse_h
    return dom

def boot(dvals, w, weighted):
    idx = np.arange(len(dvals)); reps = np.empty(B)
    for b in range(B):
        s = RNG.choice(idx, size=len(idx), replace=True)
        reps[b] = np.average(dvals[s], weights=w[s]) if weighted else np.mean(dvals[s])
    return (float(reps.mean()), float(np.percentile(reps, 2.5)),
            float(np.percentile(reps, 97.5)), float(np.mean(reps <= 0)))

rows = []
for name, comp in competitors:
    dom = per_material_rmse(hyb, comp)
    win = int((dom.d > 1e-9).sum()); loss = int((dom.d < -1e-9).sum())
    tie = len(dom) - win - loss
    for weighted, label in [(True, "test-weighted"), (False, "material-weighted")]:
        mean_d, lo, hi, p = boot(dom.d.values, dom.n.values.astype(float), weighted)
        rows.append(dict(comparison="hybrid-ens3 vs %s" % name,
                         unit="%d nominal materials (audited)" % len(dom),
                         metric="mean dRMSE (%s)" % label, value=round(mean_d, 4),
                         ci_lo=round(lo, 4), ci_hi=round(hi, 4),
                         p_one_sided=round(p, 4), win=win, tie=tie, loss=loss))
    print("=== hybrid-ens3 vs %s: %d clusters, W/T/L %d/%d/%d ===" % (
        name, len(dom), win, tie, loss))

out = pd.DataFrame(rows)
out.to_csv(open(os.path.join(HERE, "paired_bootstrap_material40.csv"), "w",
                encoding="utf-8", newline=""), index=False)
print(out.to_string(index=False))
print("\nWrote paired_bootstrap_material40.csv")
