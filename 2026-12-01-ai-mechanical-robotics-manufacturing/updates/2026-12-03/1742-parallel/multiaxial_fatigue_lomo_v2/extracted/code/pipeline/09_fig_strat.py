# -*- coding: utf-8 -*-
"""FIG_strat.png (v4): hybrid-ensemble LOMO predictions against experiment,
faceted by control mode, with factor-3 and factor-10 bands. Audited tests in
slot-1 blue; the 12 records excluded by the audit as hollow slot-2 markers
(stress-controlled panel only -- all 12 are 5%Cr work-roll steel)
(clipped to the axis edge with a '>' marker if the prediction is off-scale).
Two identities only, within the validated three-slot limit for scatter forms.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit import defective_mask

HERE = os.path.dirname(os.path.abspath(__file__))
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
        ax.annotate(f"{txt} ({off:+.3f} dec)", (s.yp.mean(), s.y.mean()), xytext=(tx, ty), textcoords="data",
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
axes[0].set_ylabel("experimental  log$_{10}N_f$", color=INK)
fig.tight_layout()
for _ext in ("png", "pdf"):      # PDF is vector: Elsevier prefers it for line art
    fig.savefig(os.path.join(HERE, "FIG_strat." + _ext), dpi=220,
                facecolor=SURF, bbox_inches="tight")
print("saved FIG_strat.png")
