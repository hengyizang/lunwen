# -*- coding: utf-8 -*-
"""FIG_ablation.pdf -- the feature ablation and the classical FS/SWT baselines,
as a sorted bar chart. Replaces the twelve-row Table 5, whose four metrics all
move monotonically with pooled R2; the full table stays in the data release as
ablation_results.csv.

Sorting all twelve together is the point: the full physics-feature set sits well
clear at the top, the single-parameter and classical calibrations cluster
between 0.38 and 0.44, and material descriptors alone fall far below everything.

Run:  python 17_fig_ablation.py
"""
import os, sys

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

if sys.version_info[0] == 3:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "paper", "figures")

S1, S2, GRID, INK, SURF = ("#2a78d6", "#eb6834", "#d9d9d9", "#0b0b0b", "#ffffff")
AX = "#000000"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": AX, "axes.labelcolor": AX,
                     "xtick.color": AX, "ytick.color": AX, "text.color": AX,
                     "axes.facecolor": SURF, "figure.facecolor": SURF})

d = pd.read_csv(open(os.path.join(HERE, "ablation_results.csv"), encoding="utf-8"))
d = d[d.family.isin(["ablation", "classic"])].copy()

# the labels the manuscript used in Table 5
NICE = {"Physics backbone": "Full physics-feature set",
        "Path only (no CP)": "Path only (no critical plane)"}
d["label"] = [NICE.get(c, c) for c in d.config]
d = d.sort_values("pooled_R2").reset_index(drop=True)

colour = [S1 if f == "ablation" else S2 for f in d.family]
fig, ax = plt.subplots(figsize=(7.2, 4.3))
ypos = np.arange(len(d))
ax.barh(ypos, d.pooled_R2, height=0.68, color=colour, zorder=3)
for i, v in enumerate(d.pooled_R2):
    ax.text(v + 0.008, i, "%.3f" % v, va="center", fontsize=8, color=INK)

ax.set_yticks(ypos)
ax.set_yticklabels(d.label)
ax.set_xlabel("Pooled $R^2$ under LOMO (41 domains, audited set)")
ax.set_xlim(0, max(d.pooled_R2) * 1.16)
ax.grid(True, axis="x", color=GRID, lw=0.7, zorder=0)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

handles = [plt.Rectangle((0, 0), 1, 1, color=S1),
           plt.Rectangle((0, 0), 1, 1, color=S2)]
ax.legend(handles, ["feature ablation (GBT)", "classical FS/SWT calibration"],
          frameon=False, fontsize=8, loc="lower right")

fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT, "FIG_ablation." + ext), dpi=220)
plt.close(fig)

print("wrote FIG_ablation.pdf (%d configurations)" % len(d))
print(d[["family", "label", "pooled_R2"]].to_string(index=False))
