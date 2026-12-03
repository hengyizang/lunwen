# -*- coding: utf-8 -*-
"""Revision-1 copy of analysis/09_fig_strat.py (headline arm A1_propcorr).

Plotting code unchanged except that the offset labels use a true minus sign
(U+2212), as the axis ticks do; the input/output paths are explicit and the PNG
copy is written at 200 dpi (the pipeline wrote 220 dpi; the PDF is vector).
Usage:  python fig_strat_rev1.py --analysis <A1_propcorr/analysis> --out <dir>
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
from audit import defective_mask   # noqa: E402  (the arm's own audit rule, unmodified)

assert not plt.rcParams["axes.formatter.use_locale"]   # decimal point, never comma
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
S1, S2, GRID, BASE, INK, MUTED, SURF, SEC = ("#2a78d6", "#eb6834", "#d9d9d9", "#c3c2b7",
                                            "#0b0b0b", "#898781", "#ffffff", "#52514e")
AX = "#000000"   # journal convention: black axes, ticks and labels
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": AX,
                     "axes.labelcolor": AX, "xtick.color": AX, "ytick.color": AX,
                     "text.color": AX,
                     "axes.facecolor": SURF, "figure.facecolor": SURF})

tab = rd("dataset_tab.csv")
gm = rd("group_material_map.csv")
disp = dict(zip(gm.group, gm["display"] if "display" in gm.columns else gm.material))
p = rd("lomo_pred_hybrid-ens3_all.csv").dropna(subset=["yp"]).merge(
    tab[["file", "ctrl", "group", "material"]], on="file", how="left")
p["defect"] = defective_mask(p.file)
lim = (1.3, 7.3)

def offset(q, g):
    s = q[(q.group == g) & (~q.defect)]
    return float((s.yp - s.y).mean()) if len(s) else np.nan

offsets = []
fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.0), sharey=True)
for ax, mode, letter in [(axes[0], "strain", "a"), (axes[1], "stress", "b")]:
    q = p[p.ctrl == mode]
    ok, bad = q[~q.defect], q[q.defect]
    x = np.array(lim)
    ax.fill_between(x, x - 1, x + 1, color=GRID, alpha=0.45, lw=0, zorder=1, label="factor 10")
    ax.fill_between(x, x - np.log10(3), x + np.log10(3), color=GRID, alpha=0.9, lw=0, zorder=2, label="factor 3")
    ax.plot(x, x, color=AX, lw=0.9, zorder=3)
    ax.scatter(ok.yp, ok.y, s=22, facecolor=S1, edgecolor=SURF, linewidth=0.6, alpha=0.85, zorder=4,
               label="LOMO prediction (audited set)")
    if len(bad):
        inside = bad[bad.yp <= lim[1]]; beyond = bad[bad.yp > lim[1]]
        ax.scatter(inside.yp, inside.y, s=40, facecolor="none", edgecolor=S2, linewidth=1.2, zorder=5,
                   label="excluded by audit (12 records)")
        if len(beyond):
            ax.scatter(np.full(len(beyond), lim[1] - 0.08), beyond.y, s=60, marker=">", facecolor="none",
                       edgecolor=S2, linewidth=1.2, zorder=5)
    ax.set_title(f"({letter}) {mode.capitalize()}-controlled, {len(ok)} audited tests, {ok.group.nunique()} domains",
                 loc="left", color=INK, fontsize=10, pad=8)
    labels = {"stress": [(37, "6082-T6", (6.55, 3.55)), (38, "7075-T651", (6.55, 2.95)),
                         (36, "2198-T8", (6.55, 2.35)), (34, "5%Cr work-roll steel", (1.55, 5.45))],
              "strain": [(23, "mild steel", (6.3, 3.35)), (19, "GH4169", (5.6, 2.2))]}[mode]
    for g, txt, (tx, ty) in labels:
        s = ok[ok.group == g]
        if not len(s): continue
        off = offset(q, g)
        offsets.append((mode, txt, off, len(s)))
        sgn = ("%+.3f" % off).replace("-", "−")      # true minus, as on the ticks
        ax.annotate(f"{txt} ({sgn} dec)", (s.yp.mean(), s.y.mean()), xytext=(tx, ty), textcoords="data",
                    fontsize=8, color=SEC, ha="left", va="center",
                    arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7, shrinkB=3))
    # each panel carries only the keys it actually plots: the 12 excluded
    # records all belong to the stress-controlled 5%Cr domain, so that key must
    # not appear on the strain-controlled panel
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.set_xlim(lim); ax.set_ylim(lim); ax.set_aspect("equal")
    ax.set_xlabel("predicted  log$_{10}N_f$  (material unseen)", color=INK)
    ax.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    print("panel (%s) %s: %d audited tests, %d domains, %d excluded records plotted"
          % (letter, mode, len(ok), ok.group.nunique(), len(bad)))
axes[0].set_ylabel("experimental  log$_{10}N_f$", color=INK)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "FIG_strat.pdf"), dpi=220, facecolor=SURF, bbox_inches="tight")
fig.savefig(os.path.join(OUT, "FIG_strat.png"), dpi=200, facecolor=SURF, bbox_inches="tight")
print("wrote FIG_strat.pdf/.png to %s" % OUT)
for mode, txt, off, n in offsets:
    print("  %-6s %-22s mean offset %+.3f dec (n = %d)" % (mode, txt, off, n))
