# -*- coding: utf-8 -*-
"""Final aggregation (v4): every model x protocol x subset scored from PER-TEST
predictions on two evaluation sets:
  audited      the headline: the 12 physically inconsistent records excluded
               (audit.py); all=1155, strain=914 (the records are stress-controlled)
  as-released  the resource exactly as published (all=1167, strain=914)
Models are trained on the resource as released in both cases (the 12 records
are ~1% of the training pool); only the evaluation set differs.

Reads  rand_pred_tab.csv, lomo_pred_tab.csv        (01: Ridge/RF/XGBoost)
       rand_pred_<arch>_<subset>.csv               (02: gru/cnn/cnnbigru/hybrid)
       lomo_pred_<arch>_all.csv                    (02/04: single + ens3)
Writes results_final.csv (audited), results_asreleased.csv, results_both.csv,
       FIG_gap.png (audited).
Random-split rows are mean +/- SAMPLE s.d. over seeds (ddof=1).
"""
import os, glob
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from audit import audited_mask

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
L3 = np.log10(3)

def mets(y, yp):
    y, yp = np.asarray(y, float), np.asarray(yp, float)
    e = yp - y
    ss = ((y - y.mean()) ** 2).sum()
    return dict(R2=1 - (e ** 2).sum() / ss, RMSE=float(np.sqrt((e ** 2).mean())),
                MAE=float(np.abs(e).mean()), w3=float(np.mean(np.abs(e) <= L3) * 100), n=int(len(y)))

# ------------------------------------------------------------ collect per-test predictions
# each entry: (model, protocol, subset, DataFrame[file, seed?, y, yp])
preds = []
rt = rd("rand_pred_tab.csv")
for (m, s), g in rt.groupby(["model", "subset"]):
    preds.append((m, "random", s, g))
lt = rd("lomo_pred_tab.csv")
for (m, s), g in lt.groupby(["model", "subset"]):
    preds.append((m, "lomo", s, g.assign(seed=0)))
for f in sorted(glob.glob(os.path.join(HERE, "rand_pred_*_*.csv"))):
    base = os.path.basename(f)[len("rand_pred_"):-4]          # e.g. gru_strain
    if base.startswith("tab"):
        continue
    arch, sub = base.rsplit("_", 1)
    preds.append((arch, "random", sub, rd(base and os.path.basename(f))))
for f in sorted(glob.glob(os.path.join(HERE, "lomo_pred_*_all.csv"))):
    arch = os.path.basename(f)[len("lomo_pred_"):-len("_all.csv")]
    if arch == "tab":
        continue
    preds.append((arch, "lomo", "all", rd(os.path.basename(f)).assign(seed=0)))

# ------------------------------------------------------------ score on both evaluation sets
rows = []
for model, prot, sub, g in preds:
    g = g.dropna(subset=["yp"]).copy()
    for evalset, keep in [("audited", audited_mask(g.file)), ("as-released", np.ones(len(g), bool))]:
        q = g[keep]
        per_seed = [mets(s.y, s.yp) for _, s in q.groupby("seed")]
        r2s = [p["R2"] for p in per_seed]
        rows.append(dict(model=model, protocol=prot, subset=sub, evalset=evalset,
                         R2=float(np.mean(r2s)),
                         R2_sd=float(np.std(r2s, ddof=1)) if len(r2s) > 1 else np.nan,
                         RMSE=float(np.mean([p["RMSE"] for p in per_seed])),
                         MAE=float(np.mean([p["MAE"] for p in per_seed])),
                         w3=float(np.mean([p["w3"] for p in per_seed])),
                         n_eval=int(np.mean([p["n"] for p in per_seed])), seeds=len(per_seed)))
both = pd.DataFrame(rows).round(4)
both.to_csv(open(os.path.join(HERE, "results_both.csv"), "w", encoding="utf-8", newline=""), index=False)
res = both[both.evalset == "audited"].drop(columns=["evalset"]).reset_index(drop=True)
res.to_csv(open(os.path.join(HERE, "results_final.csv"), "w", encoding="utf-8", newline=""), index=False)
both[both.evalset == "as-released"].drop(columns=["evalset"]).to_csv(
    open(os.path.join(HERE, "results_asreleased.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.set_option("display.width", 200, "display.max_rows", 100)
print("=== FINAL RESULTS (audited evaluation set) ===")
print(res.sort_values(["subset", "protocol", "R2"], ascending=[True, True, False]).to_string(index=False))
print("\n=== as released ===")
print(both[both.evalset == "as-released"].sort_values(["subset", "protocol", "R2"], ascending=[True, True, False]).to_string(index=False))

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
lab = {"XGBoost": "XGBoost", "RandomForest": "Random Forest", "Ridge(physics)": "Ridge (physics)",
       "cnnbigru-ens3": "CNN-BiGRU (ens.)", "hybrid-ens3": "Hybrid (ens.)"}
ys = np.arange(len(order))
for prot, color, off in [("random", C1, -0.18), ("lomo", C3, 0.18)]:
    vals = []
    for m in order:
        v = sel[(sel.model == m) & (sel.protocol == prot)].R2.values
        if not len(v) and prot == "random":            # deep random runs are single nets
            v = sel[(sel.model == m.replace("-ens3", "")) & (sel.protocol == prot)].R2.values
        vals.append(v[0] if len(v) else np.nan)
    ax.barh(ys + off, vals, height=0.34, color=color, zorder=3,
            label={"random": "random split", "lomo": "LOMO (unseen material)"}[prot])
ax.axvline(0, color=AX, lw=0.9)
ax.set_yticks(ys); ax.set_yticklabels([lab[m] for m in order], color=INK)
ax.set_xlabel("$R^2$ on log$_{10}N_f$  (audited set, 1155 tests)", color=INK)
ax.set_title("(a) Interpolation vs generalisation", loc="left", color=INK, fontsize=10, pad=8)
ax.legend(frameon=False, fontsize=8, loc="lower right")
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
ax.set_xlabel("pure CNN-BiGRU  LOMO RMSE (decades)", color=INK)
ax.set_ylabel("hybrid  LOMO RMSE (decades)", color=INK)
ax.set_title("(b) Per-domain error, hybrid vs pure network", loc="left", color=INK, fontsize=10, pad=8)
ax.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)

# (c) hybrid (ensemble) LOMO predicted vs actual (audited)
ax = axes[2]
p = rd("lomo_pred_hybrid-ens3_all.csv").dropna(subset=["yp"]); p = p[audited_mask(p.file)]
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
for _ext in ("png", "pdf"):      # PDF is vector: Elsevier prefers it for line art
    fig.savefig(os.path.join(HERE, "FIG_gap." + _ext), dpi=220,
                facecolor=SURF, bbox_inches="tight")
print("\nsaved FIG_gap.png; wrote results_final.csv (audited), results_asreleased.csv, results_both.csv")
