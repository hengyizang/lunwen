# -*- coding: utf-8 -*-
"""Three additional manuscript figures, all from already-verified v4 outputs:

  FIG_coverage.pdf  per-domain empirical coverage for all five models, sorted,
                    against the 90% target  (the central negative result)
  FIG_ood.pdf       per-domain RMSE against distance to the nearest training
                    alloy in property space, one panel per model
  FIG_decile.pdf    accuracy and signed bias against predicted-life decile,
                    with the permutation null for the top decile

House style matches 09_fig_strat.py. Run: python 14_fig_extra.py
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
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))

S1, S2, GRID, BASE, INK, MUTED, SURF, SEC = ("#2a78d6", "#eb6834", "#d9d9d9",
                                             "#c3c2b7", "#0b0b0b", "#898781",
                                             "#ffffff", "#52514e")
AX = "#000000"   # journal convention: black axes, ticks and labels
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": AX, "axes.labelcolor": AX,
                     "xtick.color": AX, "ytick.color": AX, "text.color": AX,
                     "axes.facecolor": SURF, "figure.facecolor": SURF})

NICE = {"hybrid-ens3": "Hybrid", "cnnbigru-ens3": "CNN–BiGRU",
        "XGBoost": "XGBoost", "RandomForest": "Random forest",
        "Ridge(physics)": "Ridge (physics)"}
ORDER = ["XGBoost", "hybrid-ens3", "RandomForest", "cnnbigru-ens3",
         "Ridge(physics)"]
STYLE = {"XGBoost": (S2, "-", 1.7), "hybrid-ens3": (S1, "-", 1.7),
         "RandomForest": (SEC, "--", 1.3), "cnnbigru-ens3": (MUTED, "-.", 1.3),
         "Ridge(physics)": (BASE, ":", 1.4)}


def tidy(ax):
    ax.grid(True, color=GRID, lw=0.7, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# ------------------------------------------------ 1. per-domain coverage
cov = rd("conformal_per_domain.csv")
cov = cov[np.isclose(cov.alpha, 0.1)]
fig, ax = plt.subplots(figsize=(7.2, 4.2))
for m in ORDER:
    v = np.sort(cov[cov.arch == m].coverage.values)
    c, ls, lw = STYLE[m]
    ax.plot(np.arange(1, len(v) + 1), v, ls, color=c, lw=lw,
            label="%s (worst %.3f)" % (NICE[m], v[0]), zorder=3)
ax.axhline(0.9, color=INK, lw=1.0, ls=(0, (4, 3)), zorder=4)
ax.text(41, 0.905, "90% target", ha="right", va="bottom", fontsize=8, color=INK)
ax.set_xlabel("Material-condition domain, ranked by coverage")
ax.set_ylabel("Empirical coverage")
ax.set_xlim(0.5, 41.5)
ax.set_ylim(-0.03, 1.03)
ax.legend(frameon=False, fontsize=8, loc="lower right")
tidy(ax)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "FIG_coverage.pdf"))
plt.close(fig)

# ------------------------------------------- 2. error vs property distance
ood = rd("ood_distance.csv")
rho = rd("ood_correlation.csv")
rho = rho[rho.distance == "nn_euclidean"].set_index("model").spearman.to_dict()
models = ["hybrid-ens3", "cnnbigru-ens3", "XGBoost", "RandomForest"]
fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.6), sharex=True, sharey=True)
for ax, m, letter in zip(axes.ravel(), models, "abcd"):
    x, y = ood.nn_euclidean.values, ood[m].values
    ax.scatter(x, y, s=26, color=S1, edgecolor="none", alpha=0.85, zorder=3)
    b, a = np.polyfit(x, y, 1)
    xs = np.linspace(x.min(), x.max(), 50)
    ax.plot(xs, a + b * xs, color=S2, lw=1.5, zorder=4)
    ax.set_title("(%s) %s   $\\rho$ = %.3f" % (letter, NICE[m], rho[m]),
                 fontsize=9, color=INK, loc="left")
    tidy(ax)
for ax in axes[1]:
    ax.set_xlabel("Distance to nearest training alloy")
for ax in axes[:, 0]:
    ax.set_ylabel("Domain RMSE [decades]")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "FIG_ood.pdf"))
plt.close(fig)

# --------------------------------------------- 3. accuracy by life decile
dec = rd("calibration_deciles.csv")
nul = rd("decile_null.csv").set_index("arch")
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
for m, col in (("hybrid-ens3", S1), ("cnnbigru-ens3", S2)):
    d = dec[dec.arch == m].sort_values("decile")
    axes[0].plot(d.decile, d.within3, "o-", color=col, lw=1.6, ms=4,
                 label=NICE[m], zorder=3)
    axes[1].plot(d.decile, d.bias, "o-", color=col, lw=1.6, ms=4,
                 label=NICE[m], zorder=3)
    lo, hi = nul.loc[m, "null_lo"], nul.loc[m, "null_hi"]
    axes[1].plot([10, 10], [lo, hi], color=col, lw=6, alpha=0.25,
                 solid_capstyle="butt", zorder=2)
axes[1].axhline(0.0, color=INK, lw=0.9, ls=(0, (4, 3)), zorder=4)
axes[0].set_ylabel("Within factor 3 [%]")
axes[1].set_ylabel("Signed bias [decades]")
axes[1].text(9.85, nul.loc["cnnbigru-ens3", "null_hi"] + 0.03,
             "selection null", ha="right", va="bottom", fontsize=8, color=SEC)
for ax, letter in zip(axes, "ab"):
    ax.set_xlabel("Predicted-life decile")
    ax.set_xticks(range(1, 11))
    ax.set_title("(%s)" % letter, fontsize=9, color=INK, loc="left")
    ax.legend(frameon=False, fontsize=8)
    tidy(ax)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "FIG_decile.pdf"))
plt.close(fig)

print("wrote FIG_coverage.pdf, FIG_ood.pdf, FIG_decile.pdf to paper/figures/")
for m in ORDER:
    v = cov[cov.arch == m].coverage
    print("  %-16s worst %.3f | below 0.72: %d of %d"
          % (NICE[m], v.min(), (v < 0.72).sum(), len(v)))
