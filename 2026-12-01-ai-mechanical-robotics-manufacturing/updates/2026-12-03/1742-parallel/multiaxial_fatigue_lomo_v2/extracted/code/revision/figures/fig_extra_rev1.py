# -*- coding: utf-8 -*-
"""Revision-1 copy of analysis/14_fig_extra.py (headline arm A1_propcorr).

  FIG_coverage  per-domain empirical coverage for all five models, sorted,
                against the 90% target                 -- code unchanged
  FIG_decile    accuracy and signed bias against predicted-life decile,
                with the permutation null for the top decile -- code unchanged
  FIG_ood       per-domain RMSE against distance to the nearest training
                alloy, one panel per model             -- CHANGED for the revision:
                * distance = nn_euclidean of out/post/domain_table_propcorr.csv
                  (nearest TRAINING domain, same-material 7075 sibling excluded,
                  code/domain_distance.py); per-domain RMSE from the same table
                * five models (Ridge (physics) added as panel e), 3 x 2 grid
                * panel annotation = partial Spearman rho (all five covariates)
                  and its Freedman-Lane permutation p (10^4 draws) from
                  out/post/partial_corr_propcorr.csv; the old plain Spearman
                  rho of ood_correlation.csv is no longer used

Only the input/output paths and the PNG copies (200 dpi) differ elsewhere.
Usage:
  python fig_extra_rev1.py --analysis <A1_propcorr/analysis> --post <out/post> --out <dir>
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
ap.add_argument("--post", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--tag", default="propcorr")
args = ap.parse_args()
HERE, POST, OUT = args.analysis, args.post, args.out
os.makedirs(OUT, exist_ok=True)
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
rdp = lambda f: pd.read_csv(open(os.path.join(POST, f), "r", encoding="utf-8"))
PNG_DPI = 200


def save(fig, base):
    fig.savefig(os.path.join(OUT, base + ".pdf"))
    fig.savefig(os.path.join(OUT, base + ".png"), dpi=PNG_DPI)


assert not plt.rcParams["axes.formatter.use_locale"]   # decimal point, never comma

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
assert cov.groupby("arch").size().eq(41).all()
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
save(fig, "FIG_coverage")
plt.close(fig)

# ------------------------------------------- 2. error vs property distance
dt = rdp("domain_table_%s.csv" % args.tag)
pc = rdp("partial_corr_%s.csv" % args.tag)
pc = pc[pc.distance == "nn_euclidean"].set_index("model")
assert len(dt) == 41 and dt.group.is_unique
models = ["hybrid-ens3", "cnnbigru-ens3", "XGBoost", "RandomForest",
          "Ridge(physics)"]


def p_exact(p4):
    # p_all is a permutation p = (k + 1) / (10^4 + 1) stored to 4 dp; recover
    # k + 1 so that the 3-dp figure label is rounded once, from the source value
    k1 = int(round(p4 * 10001))
    assert abs(k1 / 10001 - p4) < 5e-5
    return k1 / 10001


fig, axes = plt.subplots(3, 2, figsize=(7.2, 8.1), sharex=True, sharey=True)
annot = []
for ax, m, letter in zip(axes.ravel(), models, "abcde"):
    x, y = dt.nn_euclidean.values, dt[m].values
    ax.scatter(x, y, s=26, color=S1, edgecolor="none", alpha=0.85, zorder=3)
    b, a = np.polyfit(x, y, 1)
    xs = np.linspace(x.min(), x.max(), 50)
    ax.plot(xs, a + b * xs, color=S2, lw=1.5, zorder=4)
    r, p = float(pc.loc[m, "partial_all"]), p_exact(float(pc.loc[m, "p_all"]))
    ax.set_title("(%s) %s   partial $\\rho$ = %.3f, $p$ = %.3f"
                 % (letter, NICE[m], r, p), fontsize=9, color=INK, loc="left")
    annot.append((letter, NICE[m], r, p, b, a))
    tidy(ax)
axes[2, 1].set_axis_off()                       # five models, six cells
axes[1, 1].xaxis.set_tick_params(which="both", labelbottom=True)
for ax in (axes[2, 0], axes[1, 1]):
    ax.set_xlabel("Distance to nearest training alloy")
for ax in axes[:, 0]:
    ax.set_ylabel("Domain RMSE [decades]")
fig.tight_layout()
save(fig, "FIG_ood")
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
save(fig, "FIG_decile")
plt.close(fig)

print("wrote FIG_coverage, FIG_ood, FIG_decile (.pdf + .png @%d dpi) to %s" % (PNG_DPI, OUT))
for m in ORDER:
    v = cov[cov.arch == m].coverage
    print("  %-16s worst %.3f | below 0.72: %d of %d"
          % (NICE[m], v.min(), (v < 0.72).sum(), len(v)))
print("FIG_ood annotations (distance = nn_euclidean, n = %d domains):" % len(dt))
for letter, name, r, p, b, a in annot:
    print("  (%s) %-16s partial rho = %.3f, p = %.3f   [p exact %.5f]   OLS slope %.3f, intercept %.3f"
          % (letter, name, r, p, p, b, a))
print("FIG_decile null band (top decile):")
print(nul.loc[["hybrid-ens3", "cnnbigru-ens3"],
              ["null_lo", "null_hi", "observed_top_decile_bias"]].to_string())
