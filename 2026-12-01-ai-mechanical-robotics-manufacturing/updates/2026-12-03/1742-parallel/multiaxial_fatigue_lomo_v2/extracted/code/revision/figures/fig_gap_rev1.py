# -*- coding: utf-8 -*-
"""Revision-1, figure-only copy of the FIG_gap block of analysis/03_aggregate.py
(headline arm A1_propcorr). It does NOT rescore anything and writes no CSV:
`res` is read back from results_final.csv, which 03_aggregate.py wrote from the
same in-memory frame (both rounded to 4 dp), so the plotted values are identical.

Two corrections to the pipeline figure, everything else unchanged:
  * panel (a) x label: the test count is taken from the data (LOMO n_eval,
    1152 under the v5 audit) instead of the hard-coded "1155" left from v4;
  * panel (a) legend: at loc="lower right" it covered the XGBoost random-split
    bar (and hid its own blue swatch on that bar); it now sits in a two-column
    row above the Hybrid bars, with the y range extended to make room;
  * model names harmonised with the other figures and the manuscript:
    Hybrid, CNN–BiGRU (en dash, also in the panel (b) x label), Random forest,
    Ridge (physics), XGBoost.
PNG copy at 200 dpi; the PDF is vector.
Usage:  python fig_gap_rev1.py --analysis <A1_propcorr/analysis> --out <dir>
"""
import argparse
import os
import sys

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

if sys.version_info[0] == 3:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ap = argparse.ArgumentParser()
ap.add_argument("--analysis", required=True)
ap.add_argument("--out", required=True)
args = ap.parse_args()
HERE, OUT = args.analysis, args.out
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, HERE)
from audit import audited_mask   # noqa: E402  (the arm's own audit rule, unmodified)

assert not plt.rcParams["axes.formatter.use_locale"]   # decimal point, never comma
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
L3 = np.log10(3)
res = rd("results_final.csv")
n_lomo = res[(res.protocol == "lomo") & (res.subset == "all")].n_eval.unique()
assert len(n_lomo) == 1, n_lomo
N_TESTS = int(n_lomo[0])

# ------------------------------------------------------------ headline figure (audited)
C1, C2, C3, GRID, BASE, INK, MUTED, SURF = ("#2a78d6", "#1baf7a", "#eda100",
    "#d9d9d9", "#c3c2b7", "#0b0b0b", "#898781", "#ffffff")
AX = "#000000"   # journal convention: black axes, ticks and labels
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
    "axes.edgecolor": AX, "axes.labelcolor": AX, "xtick.color": AX,
    "ytick.color": AX, "text.color": AX,
    "axes.facecolor": SURF, "figure.facecolor": SURF})
fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.6))
tab = rd("dataset_tab.csv")
f2g = dict(zip(tab.file, tab.group))

# (a) the gap: random vs LOMO per model (all subset, audited)
ax = axes[0]
sel = res[res.subset == "all"]
order = ["XGBoost", "RandomForest", "Ridge(physics)", "cnnbigru-ens3", "hybrid-ens3"]
lab = {"XGBoost": "XGBoost", "RandomForest": "Random forest", "Ridge(physics)": "Ridge (physics)",
       "cnnbigru-ens3": "CNN–BiGRU", "hybrid-ens3": "Hybrid"}   # names as in the other figures
ys = np.arange(len(order))
plotted = {}
for prot, color, off in [("random", C1, -0.18), ("lomo", C3, 0.18)]:
    vals = []
    for m in order:
        v = sel[(sel.model == m) & (sel.protocol == prot)].R2.values
        if not len(v) and prot == "random":            # deep random runs are single nets
            v = sel[(sel.model == m.replace("-ens3", "")) & (sel.protocol == prot)].R2.values
        vals.append(v[0] if len(v) else np.nan)
    plotted[prot] = vals
    ax.barh(ys + off, vals, height=0.34, color=color, zorder=3,
            label={"random": "random split", "lomo": "LOMO (unseen material)"}[prot])
ax.axvline(0, color=AX, lw=0.9)
ax.set_yticks(ys); ax.set_yticklabels([lab[m] for m in order], color=INK)
ax.set_xlabel("$R^2$ on log$_{10}N_f$  (audited set, %d tests)" % N_TESTS, color=INK)
ax.set_title("(a) Interpolation vs generalisation", loc="left", color=INK, fontsize=10, pad=8)
ax.set_ylim(-0.6, len(order) - 0.6 + 0.62)     # headroom for the legend row
ax.legend(frameon=False, fontsize=8, loc="upper right", ncol=2)
ax.grid(True, axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)

# (b) per-domain LOMO RMSE: hybrid vs cnnbigru (ensembles, audited, 41 domains)
ax = axes[1]
def per_dom(fname):
    q = rd(fname).dropna(subset=["yp"])
    q = q[audited_mask(q.file)].copy()
    q["group"] = q.file.map(f2g)
    return q.groupby("group").apply(lambda g: float(np.sqrt(((g.y - g.yp) ** 2).mean())))
h = per_dom("lomo_pred_hybrid-ens3_all.csv"); c = per_dom("lomo_pred_cnnbigru-ens3_all.csv")
common = h.index.intersection(c.index)
g2name = tab.groupby("group").material.first().to_dict()
# the raw `material` column carries internal short names (e.g. "45mild" for
# 45# steel); label the figure with the curated display name instead
try:
    _gm = pd.read_csv(open(os.path.join(HERE, "group_material_map.csv"),
                           encoding="utf-8"))
    if "display" in _gm.columns:
        # the display column is LaTeX-escaped for the tables ("45\# steel");
        # matplotlib needs the plain text
        _disp = _gm["display"].astype(str).str.replace(r"\#", "#", regex=False)
        g2name.update(dict(zip(_gm.group, _disp)))
except Exception as _e:
    print("display-name lookup skipped: %s" % _e)
ax.scatter(c.loc[common], h.loc[common], s=30, facecolor=C1, edgecolor=SURF, linewidth=0.7, zorder=3)
mx = max(c.loc[common].max(), h.loc[common].max()) * 1.05
ax.plot([0, mx], [0, mx], color=AX, lw=0.9)
worst = (c.loc[common] - h.loc[common]).abs().sort_values(ascending=False).index[:6]
for gid in worst:
    ax.annotate(g2name[gid], (c.loc[gid], h.loc[gid]), textcoords="offset points", xytext=(5, 3), fontsize=7, color=INK)
ax.set_xlabel("pure CNN–BiGRU  LOMO RMSE (decades)", color=INK)
ax.set_ylabel("hybrid  LOMO RMSE (decades)", color=INK)
ax.set_title("(b) Per-domain error, hybrid vs pure network", loc="left", color=INK, fontsize=10, pad=8)
ax.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)

# (c) hybrid (ensemble) LOMO predicted vs actual (audited)
ax = axes[2]
p = rd("lomo_pred_hybrid-ens3_all.csv").dropna(subset=["yp"]); p = p[audited_mask(p.file)]
assert len(p) == N_TESTS
lim = [1, 7.5]
ax.fill_between(lim, [v - L3 for v in lim], [v + L3 for v in lim], color=GRID, alpha=0.55, zorder=1, label="factor 3")
ax.plot(lim, lim, color=AX, lw=0.9, zorder=2)
ax.scatter(p.yp, p.y, s=14, facecolor=C1, edgecolor=SURF, linewidth=0.4, alpha=0.75, zorder=3)
ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("predicted  log$_{10}N_f$  (LOMO)", color=INK)
ax.set_ylabel("experimental  log$_{10}N_f$", color=INK)
ax.set_title("(c) Hybrid, every material unseen", loc="left", color=INK, fontsize=10, pad=8)
ax.legend(frameon=False, fontsize=8, loc="upper left")
ax.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "FIG_gap.pdf"), dpi=220, facecolor=SURF, bbox_inches="tight")
fig.savefig(os.path.join(OUT, "FIG_gap.png"), dpi=200, facecolor=SURF, bbox_inches="tight")
plt.close(fig)

print("wrote FIG_gap.pdf/.png to %s (n = %d audited LOMO tests, %d domains in panel b)"
      % (OUT, N_TESTS, len(common)))
print("panel (a) R2:")
for m, r, l in zip(order, plotted["random"], plotted["lomo"]):
    print("  %-16s random %.3f | LOMO %.3f" % (lab[m], r, l))
print("panel (b) labelled domains:", ", ".join(g2name[g] for g in worst))
