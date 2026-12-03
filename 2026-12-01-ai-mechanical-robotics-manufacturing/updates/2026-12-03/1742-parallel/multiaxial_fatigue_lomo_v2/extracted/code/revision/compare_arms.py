# -*- coding: utf-8 -*-
"""Headline quantities of the audited arm (A1_audited, v4 hyperparameters) next to the
nested-tuned arm (A1_tuned, E2) -- E2's pre-set rule failed, so the nested numbers replace
the global ones; this table shows what moves. Reads only finished outputs:
  work/<arm>/analysis/results_final.csv          (03: LOMO and random R2/RMSE/within-3x)
  work/<arm>/analysis/paired_bootstrap_material40.csv  (06b: hybrid vs each model)
  out/post/conformal_variants[_tuned].csv        (E4: worst-domain coverage, 90 %)
  out/post/coverage_vs_distance[_tuned].csv      (E4a)
  out/post/partial_corr[_tuned].csv              (E6, nearest-neighbour distance)
  out/post/classical_vs_ml[_tuned].csv           (E3c, FS-Medians coverage, all covered)
Writes out/post/headline_audited_vs_tuned.csv (long format: block, model, quantity, audited, tuned).
"""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

CMP = os.environ.get("IJF_CMP", "tuned")   # second arm: tuned (E2) or propcorr (corrected properties, 2026-11-04)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
P = os.path.join(C.ROOT, "out", "post")
W = os.path.join(C.ROOT, "work")


def rd(p):
    with open(p, encoding="utf-8") as fh:
        return pd.read_csv(fh)


rows = []


def add(block, model, q, a, t):
    rows.append({"block": block, "model": model, "quantity": q, "audited": a, CMP: t})


arms = {"audited": "A1_audited", CMP: "A1_" + CMP}
R = {k: rd(os.path.join(W, v, "analysis", "results_final.csv")) for k, v in arms.items()}
for prot in ("lomo", "random"):
    ra, rt = R["audited"], R[CMP]
    sa = ra[(ra.protocol == prot) & (ra.subset == "all")].set_index("model")
    st = rt[(rt.protocol == prot) & (rt.subset == "all")].set_index("model")
    for m in sa.index:
        for q in ("R2", "RMSE", "w3"):
            add("%s (all)" % prot, m, q, sa.loc[m, q], st.loc[m, q] if m in st.index else None)
B = {k: rd(os.path.join(W, v, "analysis", "paired_bootstrap_material40.csv")) for k, v in arms.items()}
for _, r in B["audited"].iterrows():
    t = B[CMP][(B[CMP].comparison == r.comparison) & (B[CMP].metric == r.metric)].iloc[0]
    for q in ("value", "ci_lo", "ci_hi", "p_one_sided", "win", "loss"):
        add("06b hybrid dRMSE (%s)" % r.metric, r.comparison, q, r[q], t[q])
for stem, key, cols in (("conformal_variants", ["arch", "alpha", "method"],
                         ["pooled_coverage", "macro_coverage", "worst_domain_coverage", "n_domains_below_0p8_target",
                          "macro_half_decades"]),):
    a, t = rd(os.path.join(P, stem + ".csv")), rd(os.path.join(P, stem + "_" + CMP + ".csv"))
    a, t = a[a.alpha == 0.1], t[t.alpha == 0.1]
    for _, r in a.iterrows():
        tr = t[(t.arch == r.arch) & (t.method == r.method)].iloc[0]
        for q in cols:
            add("E4 conformal 90%% (%s)" % r.method, r.arch, q, r[q], tr[q])
a, t = rd(os.path.join(P, "coverage_vs_distance.csv")), rd(os.path.join(P, "coverage_vs_distance_" + CMP + ".csv"))
for _, r in a.iterrows():
    tr = t[t.arch == r.arch].iloc[0]
    add("E4a coverage vs NN distance", r.arch, "spearman", r.spearman_coverage_vs_nn, tr.spearman_coverage_vs_nn)
    add("E4a coverage vs NN distance", r.arch, "perm_p", r.perm_p, tr.perm_p)
a, t = rd(os.path.join(P, "partial_corr.csv")), rd(os.path.join(P, "partial_corr_" + CMP + ".csv"))
a, t = a[a.distance == "nn_euclidean"], t[t.distance == "nn_euclidean"]
for _, r in a.iterrows():
    tr = t[t.model == r.model].iloc[0]
    for q in ("spearman", "partial_all", "p_all"):
        add("E6 RMSE vs NN distance", r.model, q, r[q], tr[q])
a, t = rd(os.path.join(P, "classical_vs_ml.csv")), rd(os.path.join(P, "classical_vs_ml_" + CMP + ".csv"))
a = a[(a.coverage == "fs_medians") & (a.scope == "all covered")]
t = t[(t.coverage == "fs_medians") & (t.scope == "all covered")]
for _, r in a.iterrows():
    tr = t[t.model == r.model].iloc[0]
    for q in ("RMSE", "bias", "within3", "R2"):
        add("E3c vs ML (FS-Medians, n=%d)" % r.n, r.model, q, r[q], tr[q])
out = pd.DataFrame(rows)
out["change"] = pd.to_numeric(out[CMP], errors="coerce") - pd.to_numeric(out.audited, errors="coerce")
C.atomic_write_text(os.path.join(P, "headline_audited_vs_" + CMP + ".csv"), C.df_to_csv_text(out))
pd.set_option("display.width", 220)
pd.set_option("display.max_rows", 400)
print(out.to_string(index=False))
