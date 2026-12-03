# -*- coding: utf-8 -*-
"""Revision-1 copy of analysis/17_fig_ablation.py (headline arm A1_propcorr).

Plotting code unchanged; only the input/output paths are explicit and the PNG
copy is written at 200 dpi (the PDF is vector).
Usage:  python fig_ablation_rev1.py --analysis <A1_propcorr/analysis> --out <dir>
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
assert not plt.rcParams["axes.formatter.use_locale"]   # decimal point, never comma

S1, S2, GRID, INK, SURF = ("#2a78d6", "#eb6834", "#d9d9d9", "#0b0b0b", "#ffffff")
AX = "#000000"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": AX, "axes.labelcolor": AX,
                     "xtick.color": AX, "ytick.color": AX, "text.color": AX,
                     "axes.facecolor": SURF, "figure.facecolor": SURF})

d = pd.read_csv(open(os.path.join(HERE, "ablation_results.csv"), encoding="utf-8"))
d = d[d.family.isin(["ablation", "classic"])].copy()
assert len(d) == 12 and (d.n_eval == 1152).all()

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
fig.savefig(os.path.join(OUT, "FIG_ablation.pdf"), dpi=220)
fig.savefig(os.path.join(OUT, "FIG_ablation.png"), dpi=200)
plt.close(fig)

print("wrote FIG_ablation.pdf/.png (%d configurations) to %s" % (len(d), OUT))
print(d[["family", "label", "pooled_R2"]].to_string(index=False))
