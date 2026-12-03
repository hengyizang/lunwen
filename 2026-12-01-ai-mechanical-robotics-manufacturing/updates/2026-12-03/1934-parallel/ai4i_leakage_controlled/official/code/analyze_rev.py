"""Revised analysis: tables, HAC Diebold-Mariano tests, block-bootstrap confidence intervals and all figures.
Needs out/main.pkl (experiments.py) and out/rev_*.pkl (revision.py). Writes out/rev_summary.json and figs/*.png.
"""
import os, sys, json, pickle
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "predictive_maintenance.csv")
OUT = os.path.join(ROOT, "out"); FIG = os.path.join(ROOT, "figs"); os.makedirs(FIG, exist_ok=True)
sys.argv = ["x", DATA, OUT, "--quick"]; sys.path.insert(0, os.path.join(ROOT, "code"))
import numpy as np, pandas as pd
from scipy import stats
import experiments as E
from style import plt, C, GRAY, panel
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor

NAMES = {"lstm": "LSTM", "gru": "GRU", "cnn_lstm": "CNN-LSTM", "cnn_lstm_att": "CNN-LSTM-Att",
         "lstm_att": "LSTM-Att", "gru_att": "GRU-Att", "cnn_gru": "CNN-GRU", "cnn_gru_att": "CNN-GRU-Att"}
DEEP = ["lstm", "gru", "cnn_lstm", "cnn_lstm_att"]
load = lambda n: pickle.load(open(os.path.join(OUT, n), "rb")) if os.path.exists(os.path.join(OUT, n)) else None
R = load("main.pkl")
S = {}


# ------------------------------------------------------------------ statistics
def dm_iid(e1, e2, h=1):
    """Original implementation: lag-0 variance only, HLN factor, t(N-1)."""
    d = e1 ** 2 - e2 ** 2; n = len(d)
    st = d.mean() / np.sqrt(np.var(d) / n) * np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return float(st), float(2 * stats.t.sf(abs(st), n - 1))


def andrews_lag(d):
    """Andrews (1991) data-dependent bandwidth for the Bartlett kernel with an AR(1) plug-in."""
    u = d - d.mean(); n = len(d)
    rho = np.dot(u[1:], u[:-1]) / np.dot(u[:-1], u[:-1])
    a = 4 * rho ** 2 / ((1 - rho) ** 2 * (1 + rho) ** 2)
    return int(min(np.ceil(1.1447 * (a * n) ** (1 / 3)), n - 1))


def dm_hac(e1, e2, L=None):
    """DM test with a Newey-West (Bartlett) HAC long-run variance of the loss differential d = e1^2 - e2^2,
    bandwidth chosen by Andrews (1991) unless L is given; t(N-1) reference.
    Positive statistic: model 1 has larger squared error."""
    d = e1 ** 2 - e2 ** 2; n = len(d); L = andrews_lag(d) if L is None else L
    u = d - d.mean()
    lrv = np.dot(u, u) / n
    for k in range(1, L + 1):
        lrv += 2 * (1 - k / (L + 1)) * np.dot(u[k:], u[:-k]) / n
    st = d.mean() / np.sqrt(lrv / n)
    return float(st), float(2 * stats.t.sf(abs(st), n - 1)), int(L)


def dm_bm(e1, e2, k=10):
    """Batch-means variant: t-test on the means of k contiguous blocks of d (t(k-1))."""
    d = e1 ** 2 - e2 ** 2; m = np.array([b.mean() for b in np.array_split(d, k)])
    st = m.mean() / (m.std(ddof=1) / np.sqrt(k))
    return float(st), float(2 * stats.t.sf(abs(st), k - 1))


def mbb_idx(n, b=100, B=2000, seed=0):
    rng = np.random.default_rng(seed)
    k = int(np.ceil(n / b))
    st = rng.integers(0, n - b + 1, size=(B, k))
    return (st[:, :, None] + np.arange(b)).reshape(B, -1)[:, :n]


IDX = {}


def ci(y, p, b=100, B=2000):
    """95% moving-block bootstrap CIs (block 100) for MAE and RMSE."""
    n = len(y)
    if n not in IDX: IDX[n] = mbb_idx(n, b, B)
    e = (y - p)[IDX[n]]
    mae = np.abs(e).mean(1); rmse = np.sqrt((e ** 2).mean(1))
    return [float(x) for x in np.percentile(mae, [2.5, 97.5])], [float(x) for x in np.percentile(rmse, [2.5, 97.5])]


def met(y, p):
    m = E.metrics(y, p); return {k: m[k] for k in ["MAE", "RMSE", "R2"]}


def tab_preds(setting, split, refit=True):
    D = E.build(setting, 10, split)
    W, y = D["W"], D["y"]; te = D["te"]
    fit = np.concatenate([D["tr"], D["va"]]) if refit else D["tr"]
    inv = lambda z: z * D["ysd"] + D["ymu"]
    last = W[:, -1, :]; flat = W.reshape(len(W), -1)
    mods = {"LR (last reading)": (LinearRegression(), last),
            "RF (last reading)": (RandomForestRegressor(n_estimators=300, max_depth=6, min_samples_leaf=10, n_jobs=-1, random_state=0), last),
            "MLP (last reading)": (MLPRegressor(hidden_layer_sizes=(64, 32), early_stopping=True, max_iter=500, random_state=0), last),
            "LR (10-step window)": (LinearRegression(), flat),
            "RF (10-step window)": (RandomForestRegressor(n_estimators=300, max_depth=12, min_samples_leaf=5, n_jobs=-1, random_state=0), flat)}
    return {k: inv(m.fit(X[fit], y[fit]).predict(X[te])) for k, (m, X) in mods.items()}


# ------------------------------------------------------------------ main tables with CIs and HAC DM
TAB = load("tab_refit_rev.pkl")
if TAB is None:
    TAB = {key: tab_preds(*key) for key in R}
    pickle.dump(TAB, open(os.path.join(OUT, "tab_refit_rev.pkl"), "wb"))
main = {}
for (st, sp), r in R.items():
    y = r["yte"]; rows = []
    names = (["Persistence"] if st == "ar" else []) + ["Air+offset"]
    P = {n: r["preds"][n] for n in names}; P.update(TAB[(st, sp)])
    for k in DEEP: P[NAMES[k]] = r["preds"][k]
    ref = "LR (10-step window)" if sp == "chrono" else min([n for n in P if n not in NAMES.values()], key=lambda n: met(y, P[n])["RMSE"])
    for n, p in P.items():
        k = [a for a, b in NAMES.items() if b == n]
        row = dict(model=n, **met(y, p))
        if k:
            runs = r["res"][k[0]]["runs"]
            for m in ["MAE", "RMSE", "R2"]:
                v = np.array([x[m] for x in runs]); row[m] = float(v.mean()); row[m + "_sd"] = float(v.std(ddof=1))
                row[m + "_tci"] = float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))
            row["ens"] = met(y, p)
        row["MAE_ci"], row["RMSE_ci"] = ci(y, p)
        if n != ref:
            row["dm_iid"] = dm_iid(y - p, y - P[ref]); row["dm_hac"] = dm_hac(y - p, y - P[ref])
            row["dm_nw7"] = dm_hac(y - p, y - P[ref], L=7)
            row["dm_bm"] = dm_bm(y - p, y - P[ref])
            d = (y - p) ** 2 - (y - P[ref]) ** 2
            row["rho1_d"] = float(np.corrcoef(d[1:], d[:-1])[0, 1])
        rows.append(row)
    pair = lambda a, b: dict(iid=dm_iid(y - r["preds"][a], y - r["preds"][b]), hac=dm_hac(y - r["preds"][a], y - r["preds"][b]), bm=dm_bm(y - r["preds"][a], y - r["preds"][b]))
    main[f"{st}_{sp}"] = dict(ref=ref, n=r["n"], rows=rows, cnn_vs_lstm=pair("cnn_lstm", "lstm"),
                              att_vs_cnn=pair("cnn_lstm_att", "cnn_lstm"),
                              cost={k: dict(params=r["res"][k]["params"], train_s=r["res"][k]["train_s"],
                                            epochs=r["res"][k]["epochs"]) for k in DEEP})
    # per-seed HAC DM against the reference: how many of the five seeds are significantly worse
    main[f"{st}_{sp}"]["seed_dm"] = {NAMES[k]: [dm_hac(y - p, y - P[ref]) for p in r["seed_preds"][k]] for k in DEEP}
S["main"] = main

# ------------------------------------------------------------------ fairness (train-only vs train+validation)
F = load("rev_fair.pkl")
if F is not None:
    fair = {}
    for st in ["exo", "ar"]:
        r = R[(st, "chrono")]; y = r["yte"]
        tab_tr = r["preds"]  # experiments.py fits tabular models on training data only
        ref_tv = TAB[(st, "chrono")]["LR (10-step window)"]; ref_tr = tab_tr["LR (10-step window)"]
        rows = []
        for n in ["LR (10-step window)", "RF (10-step window)"]:
            rows.append(dict(model=n, train_only=met(y, tab_tr[n]), train_val=met(y, TAB[(st, "chrono")][n]),
                             dm_tr_vs_LRtr=dm_hac(y - tab_tr[n], y - ref_tr) if n != "LR (10-step window)" else None))
        for k in DEEP:
            runs_tv = [met(y, p) for p in F[st][k]]; p_tv = F[st][k].mean(0)
            rows.append(dict(model=NAMES[k],
                             train_only={m: float(np.mean([x[m] for x in r["res"][k]["runs"]])) for m in ["MAE", "RMSE", "R2"]},
                             train_only_sd={m: float(np.std([x[m] for x in r["res"][k]["runs"]], ddof=1)) for m in ["MAE", "RMSE", "R2"]},
                             train_val={m: float(np.mean([x[m] for x in runs_tv])) for m in ["MAE", "RMSE", "R2"]},
                             train_val_sd={m: float(np.std([x[m] for x in runs_tv], ddof=1)) for m in ["MAE", "RMSE", "R2"]},
                             dm_tr_vs_LRtr=dm_hac(y - r["preds"][k], y - ref_tr),
                             dm_tv_vs_LRtv=dm_hac(y - p_tv, y - ref_tv)))
        fair[st] = rows
    S["fair"] = fair

# ------------------------------------------------------------------ ablation (2x2x2 factorial)
A = load("rev_ablation.pkl")
if A is not None:
    abl = {}
    ALL8 = ["lstm", "gru", "cnn_lstm", "cnn_gru", "lstm_att", "gru_att", "cnn_lstm_att", "cnn_gru_att"]
    for st in ["exo", "ar"]:
        r = R[(st, "chrono")]; y = r["yte"]
        SP = {k: r["seed_preds"][k] for k in DEEP}; SP.update({k: A[(st, k)]["SP"] for k in A if k[0] == st and False})
        for k in ["lstm_att", "gru_att", "cnn_gru", "cnn_gru_att"]:
            SP[k] = A[(st, k)]["SP"]
        mae = {k: np.array([np.mean(np.abs(y - p)) for p in SP[k]]) for k in ALL8}
        rows = []
        for k in ALL8:
            p = SP[k].mean(0)
            rows.append(dict(model=NAMES[k], MAE=float(mae[k].mean()), MAE_sd=float(mae[k].std(ddof=1)),
                             RMSE=float(np.mean([np.sqrt(np.mean((y - q) ** 2)) for q in SP[k]])),
                             dm_vs_lstm=dm_hac(y - p, y - SP["lstm"].mean(0)) if k != "lstm" else None,
                             dm_vs_LR=dm_hac(y - p, y - TAB[(st, "chrono")]["LR (10-step window)"])))
        # main effects: average MAE change when a component is added, over the 4 matched pairs x 5 seeds
        def eff(pairs):
            dlt = np.concatenate([mae[b] - mae[a] for a, b in pairs])
            return dict(mean=float(dlt.mean()), ci=float(stats.t.ppf(0.975, len(dlt) - 1) * dlt.std(ddof=1) / np.sqrt(len(dlt))),
                        p=float(stats.ttest_1samp(dlt, 0).pvalue))
        effects = {"Conv1D": eff([("lstm", "cnn_lstm"), ("gru", "cnn_gru"), ("lstm_att", "cnn_lstm_att"), ("gru_att", "cnn_gru_att")]),
                   "Attention": eff([("lstm", "lstm_att"), ("gru", "gru_att"), ("cnn_lstm", "cnn_lstm_att"), ("cnn_gru", "cnn_gru_att")]),
                   "GRU instead of LSTM": eff([("lstm", "gru"), ("cnn_lstm", "cnn_gru"), ("lstm_att", "gru_att"), ("cnn_lstm_att", "cnn_gru_att")])}
        abl[st] = dict(rows=rows, effects=effects)
    S["ablation"] = abl

# ------------------------------------------------------------------ rolling-origin CV
CV = load("rev_cv.pkl")
if CV is not None:
    cv = {}
    for st in ["exo", "ar"]:
        folds = sorted(f for (s, f) in CV if s == st)
        models = list(CV[(st, folds[0])]["P"].keys())
        tbl = {m: [met(CV[(st, f)]["yte"], CV[(st, f)]["P"][m])["MAE"] for f in folds] for m in models}
        seedsd = {m: [float(np.std([np.mean(np.abs(CV[(st, f)]["yte"] - q)) for q in CV[(st, f)]["SP"][m]], ddof=1)) for f in folds]
                  for m in DEEP}
        ranks = np.array([stats.rankdata([tbl[m][i] for m in models]) for i in range(len(folds))])
        dm = {m: [dm_hac(CV[(st, f)]["yte"] - CV[(st, f)]["P"][m], CV[(st, f)]["yte"] - CV[(st, f)]["P"]["LR (10-step window)"]) for f in folds]
              for m in models if m != "LR (10-step window)"}
        dm_matched = {m: [dm_hac(CV[(st, f)]["yte"] - CV[(st, f)]["P"][m], CV[(st, f)]["yte"] - CV[(st, f)]["P"]["LR (10-step window, train only)"]) for f in folds]
                      for m in DEEP}
        offs = []
        for f in folds:
            rows_te = CV[(st, f)]["te_rows"]
            offs.append(float(np.mean(E.proc[rows_te] - E.air[rows_te])))
        cv[st] = dict(folds=folds, n=[CV[(st, f)]["n"] for f in folds], te_start=[int(CV[(st, f)]["te_rows"][0]) for f in folds],
                      te_end=[int(CV[(st, f)]["te_rows"][-1]) for f in folds], mae=tbl, seed_sd=seedsd,
                      mean_rank={m: float(ranks[:, j].mean()) for j, m in enumerate(models)}, dm=dm, dm_matched=dm_matched, test_offset=offs,
                      friedman=[float(x) for x in stats.friedmanchisquare(*[tbl[m] for m in models])] if len(folds) > 2 else None)
    S["cv"] = cv

# ------------------------------------------------------------------ purge gap
G = load("rev_gap.pkl")
if G is not None:
    gap = {}
    for st in ["exo", "ar"]:
        gs = sorted(g for (s, g) in G if s == st)
        if not gs: continue
        models = list(G[(st, gs[0])]["P"].keys())
        gap[st] = dict(gaps=gs, n=[G[(st, g)]["n"] for g in gs],
                       mae={m: [met(G[(st, g)]["yte"], G[(st, g)]["P"][m])["MAE"] for g in gs] for m in models},
                       sd={m: [float(np.std([np.mean(np.abs(G[(st, g)]["yte"] - q)) for q in G[(st, g)]["SP"][m]], ddof=1)) for g in gs]
                           for m in ["lstm", "cnn_lstm", "cnn_lstm_att"]})
    S["gap"] = gap

# ------------------------------------------------------------------ sensitivity and cost
SE = load("rev_sens.pkl")
if SE is not None:
    S["sens"] = {f"{k[0]}|{k[1]}": v for k, v in SE.items()}
CO = load("rev_cost.pkl")
if CO is not None:
    S["cost"] = CO
AB = A
json.dump(S, open(os.path.join(OUT, "rev_summary.json"), "w"), indent=1, default=float)

# ================================================================== FIGURES
d = pd.read_csv(DATA)
# Fig 2: correlation matrix
cols = ["Air temperature", "Process temperature", "Rotational speed", "Torque", "Tool wear"]
cm = d[cols].corr().values
fig, ax = plt.subplots(figsize=(4.9, 4.1))
im = ax.imshow(cm, cmap="RdBu_r", vmin=-1, vmax=1)
lab = ["Air temp.", "Process temp.", "Rot. speed", "Torque", "Tool wear"]
ax.set_xticks(range(5)); ax.set_xticklabels(lab, rotation=35, ha="right"); ax.set_yticks(range(5)); ax.set_yticklabels(lab); ax.grid(False)
for i in range(5):
    for j in range(5):
        ax.text(j, i, f"{cm[i, j]:.2f}", ha="center", va="center", fontsize=8, color="white" if abs(cm[i, j]) > 0.6 else "#222")
fig.colorbar(im, ax=ax, fraction=0.046, label="Pearson r")
fig.tight_layout(); fig.savefig(f"{FIG}/fig2_corr.png"); plt.close(fig)

# Fig 3: process-air offset
off = d["Process temperature"].values - d["Air temperature"].values
n = len(off); ntr = int(0.7 * (n - 10)); nva = int(0.15 * (n - 10))
fig, ax = plt.subplots(figsize=(6.6, 2.5))
ax.plot(np.arange(n), off, color=C[0], lw=0.8)
for a, b, lbl in [(0, ntr + 10, "train"), (ntr + 20, ntr + nva + 10, "validation"), (ntr + nva + 20, n, "test")]:
    ax.axvspan(a, b, color={"train": "#ffffff", "validation": "#f3efe4", "test": "#e6eef9"}[lbl], zorder=0)
    ax.text((a + b) / 2, off.max() + 0.15, lbl, ha="center", fontsize=8, color="#444")
for a, b in [(0, ntr + 10), (ntr + nva + 20, n)]:
    ax.hlines(off[a:b].mean(), a, b, color=C[1], lw=1.5, ls="--")
ax.set_xlabel("Record index (native row order)"); ax.set_ylabel("Process − air temp. [K]")
ax.set_ylim(off.min() - 0.3, off.max() + 0.5)
fig.tight_layout(); fig.savefig(f"{FIG}/fig3_offset.png"); plt.close(fig)

# Fig 5: loss curves
fig, axs = plt.subplots(1, 2, figsize=(6.8, 2.7))
for ax, st, L in zip(axs, ["exo", "ar"], "ab"):
    for i, k in enumerate(DEEP):
        h = R[(st, "chrono")]["extra"]["hist"][k][0]
        ax.plot(np.arange(1, len(h) + 1), h[:, 0], color=C[i], lw=1.2, label=NAMES[k])
        ax.plot(np.arange(1, len(h) + 1), h[:, 1], color=C[i], lw=1.2, ls="--")
    ax.set_yscale("log"); ax.set_xlabel("Epoch"); ax.set_ylabel("MSE (standardised)"); panel(ax, L)
axs[1].legend(frameon=False, ncol=1, title="solid: training\ndashed: validation", title_fontsize=7)
fig.tight_layout(); fig.savefig(f"{FIG}/fig5_loss.png"); plt.close(fig)

# Fig 6: predictions
fig, axs = plt.subplots(2, 1, figsize=(6.8, 4.5), sharex=True)
for ax, st, L in zip(axs, ["exo", "ar"], "ab"):
    r = R[(st, "chrono")]; sl = slice(0, 200)
    ax.plot(r["te_rows"][sl], r["yte"][sl], color="#222", lw=1.3, label="Actual")
    if st == "ar":
        ax.plot(r["te_rows"][sl], r["preds"]["Persistence"][sl], color=GRAY, lw=1, ls=":", label="Persistence")
    else:
        ax.plot(r["te_rows"][sl], TAB[(st, "chrono")]["LR (10-step window)"][sl], color=GRAY, lw=1, ls=":", label="LR (window, refit)")
    ax.plot(r["te_rows"][sl], r["preds"]["lstm"][sl], color=C[0], lw=1, label="LSTM")
    ax.plot(r["te_rows"][sl], r["preds"]["cnn_lstm"][sl], color=C[1], lw=1, label="CNN-LSTM")
    ax.set_ylabel("Process temp. [K]"); panel(ax, L, x=-0.09, y=1.0); ax.legend(frameon=False, ncol=4, loc="upper left")
axs[1].set_xlabel("Record index (test block)")
fig.tight_layout(); fig.savefig(f"{FIG}/fig6_pred.png"); plt.close(fig)

# Fig 8 (error map)
fig, axs = plt.subplots(1, 2, figsize=(6.8, 2.5))
for ax, st, L in zip(axs, ["exo", "ar"], "ab"):
    r = R[(st, "chrono")]; err = np.abs(r["yte"] - r["preds"]["cnn_lstm"])
    bins = np.linspace(r["te_rows"].min(), r["te_rows"].max() + 1, 11); b = np.digitize(r["te_rows"], bins) - 1
    M = np.full((3, 10), np.nan)
    for t in range(3):
        for j in range(10):
            sel = (r["typ"] == t) & (b == j)
            if sel.sum() >= 5: M[t, j] = err[sel].mean()
    im = ax.imshow(M, aspect="auto", cmap="Blues", origin="lower")
    ax.set_yticks([0, 1, 2]); ax.set_yticklabels(["L", "M", "H"]); ax.set_ylabel("Machine variant")
    ax.set_xticks(range(10)); ax.set_xticklabels([f"{int(bins[j])}" for j in range(10)], rotation=60, fontsize=7)
    ax.set_xlabel("Record block start (test period)"); ax.grid(False); panel(ax, L, x=-0.2, y=1.02)
    fig.colorbar(im, ax=ax, fraction=0.05, label="MAE [K]")
fig.tight_layout(); fig.savefig(f"{FIG}/fig7_errmap.png"); plt.close(fig)

# Fig horizon from stored summary (results/summary.txt)
sm = json.loads(open(os.path.join(ROOT, "results", "summary.txt")).read().replace("NaN", "null"))
sh = sm["sens_h"]; hs = sorted(sh, key=int)
fig, ax = plt.subplots(figsize=(4.6, 2.9))
for i, (m, lbl) in enumerate([("Persistence", "Persistence"), ("LR (10-step window)", "LR (window)"), ("lstm", "LSTM"), ("cnn_lstm", "CNN-LSTM")]):
    vals = [sh[h][m]["mean"]["RMSE"] for h in hs]; sds = [sh[h][m]["sd"]["RMSE"] if sh[h][m]["sd"] else 0 for h in hs]
    ax.errorbar([int(h) for h in hs], vals, yerr=sds, color=[GRAY, C[2], C[0], C[1]][i], marker="o", ms=4, lw=1.4, capsize=2, label=lbl)
ax.set_xlabel("Forecast horizon h [records]"); ax.set_ylabel("Test RMSE [K]"); ax.set_xticks([int(h) for h in hs]); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig8_horizon.png"); plt.close(fig)

# Fig attention
fig, ax = plt.subplots(figsize=(4.6, 2.6))
for i, st in enumerate(["exo", "ar"]):
    Aw = np.array(R[(st, "chrono")]["extra"]["attn"])
    ax.errorbar(np.arange(-9, 1), Aw.mean(0), yerr=Aw.std(0, ddof=1), color=C[i], marker="o", ms=4, lw=1.4, capsize=2,
                label={"exo": "Setting E", "ar": "Setting A"}[st])
ax.set_xlabel("Window position (0 = most recent record)"); ax.set_ylabel("Mean attention weight"); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig9_attention.png"); plt.close(fig)

# Fig 10: rolling-origin CV
if CV is not None:
    fig, axs = plt.subplots(1, 2, figsize=(6.9, 2.9))
    show = [("LR (10-step window)", "LR (window)", C[2], "s"), ("RF (10-step window)", "RF (window)", C[5], "D"),
            ("lstm", "LSTM", C[0], "o"), ("gru", "GRU", C[6], "v"), ("cnn_lstm", "CNN-LSTM", C[1], "^"), ("cnn_lstm_att", "CNN-LSTM-Att", C[3], "P")]
    for ax, st, L in zip(axs, ["exo", "ar"], "ab"):
        c = S["cv"][st]; x = np.arange(len(c["folds"]))
        if st == "ar":
            ax.plot(x, c["mae"]["Persistence"], color=GRAY, marker="x", lw=1.2, ls=":", label="Persistence")
        for m, lbl, col, mk in show:
            yerr = c["seed_sd"][m] if m in c["seed_sd"] else None
            ax.errorbar(x, c["mae"][m], yerr=yerr, color=col, marker=mk, ms=4, lw=1.2, capsize=2, label=lbl)
        ax.set_xticks(x); ax.set_xticklabels([f"F{f + 1}\n{a}–{b}" for f, a, b in zip(c["folds"], c["te_start"], c["te_end"])], fontsize=7)
        ax.set_xlabel("Fold (test records)"); ax.set_ylabel("Test MAE [K]"); panel(ax, L)
    axs[1].legend(frameon=False, fontsize=6.8, ncol=1, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout(); fig.savefig(f"{FIG}/fig10_cv.png"); plt.close(fig)

# Fig 11: purge gap
if G is not None and all(k in S["gap"] for k in ["exo", "ar"]):
    fig, axs = plt.subplots(1, 2, figsize=(6.9, 2.7))
    for ax, st, L in zip(axs, ["exo", "ar"], "ab"):
        g = S["gap"][st]; x = np.arange(len(g["gaps"]))
        for m, lbl, col, mk in [("LR (10-step window)", "LR (window)", C[2], "s"), ("RF (10-step window)", "RF (window)", C[5], "D"),
                                ("lstm", "LSTM", C[0], "o"), ("cnn_lstm", "CNN-LSTM", C[1], "^"), ("cnn_lstm_att", "CNN-LSTM-Att", C[3], "P")]:
            ax.errorbar(x, g["mae"][m], yerr=g["sd"].get(m), color=col, marker=mk, ms=4, lw=1.2, capsize=2, label=lbl)
        if st == "ar":
            ax.plot(x, g["mae"]["Persistence"], color=GRAY, marker="x", ls=":", lw=1.2, label="Persistence")
        ax.set_xticks(x); ax.set_xticklabels([str(v) for v in g["gaps"]]); ax.set_xlabel("Purge gap G [windows]"); ax.set_ylabel("Test MAE [K]"); panel(ax, L)
    axs[1].legend(frameon=False, fontsize=6.8, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout(); fig.savefig(f"{FIG}/fig11_gap.png"); plt.close(fig)

# Fig 12: sensitivity (local derivative and total Sobol index)
if SE is not None:
    fig, axs = plt.subplots(2, 2, figsize=(6.9, 4.9))
    mods = [("LR (10-step window)", "LR (window)", C[2]), ("lstm", "LSTM", C[0]), ("cnn_lstm", "CNN-LSTM", C[1]), ("cnn_lstm_att", "CNN-LSTM-Att", C[3])]
    for row, st in enumerate(["exo", "ar"]):
        feats_l = list(SE[(st, "lstm")]["local"].keys()); feats_g = list(SE[(st, "lstm")]["sobol_ST"].keys())
        for col, (key, feats, ylab) in enumerate([("local", feats_l, "∂ŷ/∂x [K per SD]"), ("sobol_ST", feats_g, "Total Sobol index $S_T$")]):
            ax = axs[row, col]; x = np.arange(len(feats)); w = 0.2
            for i, (m, lbl, cc) in enumerate(mods):
                v = [SE[(st, m)][key][f][0] for f in feats]
                e = [SE[(st, m)][key][f][1] for f in feats] if key == "sobol_ST" else None
                ax.bar(x + (i - 1.5) * w, v, w * 0.95, color=cc, label=lbl, yerr=e, error_kw=dict(lw=0.6, capsize=1.5))
            ax.set_xticks(x); ax.set_xticklabels([f.replace("Lagged process temp.", "Lagged\nproc. temp.").replace("Rot. speed", "Rot.\nspeed").replace("Air temp.", "Air\ntemp.").replace("Tool wear", "Tool\nwear") for f in feats], fontsize=7, rotation=0)
            ax.set_ylabel(ylab); ax.axhline(0, color="#666", lw=0.6); ax.grid(axis="x", visible=False)
            panel(ax, "abcd"[row * 2 + col], x=-0.16)
    axs[0, 1].legend(frameon=False, fontsize=6.8)
    fig.tight_layout(); fig.savefig(f"{FIG}/fig12_sens.png"); plt.close(fig)

# Fig 13: accuracy-cost trade-off
if CO is not None and A is not None and "lstm_att" in CO:
    fig, axs = plt.subplots(1, 2, figsize=(6.9, 2.9))
    ab = {r["model"]: r for st in ["ar"] for r in S["ablation"][st]["rows"]}
    mrow = {r["model"]: r for r in S["main"]["ar_chrono"]["rows"]}
    pts = []
    for k in ["lstm", "gru", "cnn_lstm", "cnn_lstm_att", "lstm_att", "gru_att", "cnn_gru", "cnn_gru_att"]:
        pts.append((NAMES[k], CO[k]["train_s"], CO[k]["lat1"][0], ab[NAMES[k]]["MAE"], ab[NAMES[k]]["MAE_sd"], CO[k]["mem_train"], k in DEEP))
    for nm in ["LR (10-step window)", "RF (10-step window)", "MLP (last reading)"]:
        pts.append((nm.replace(" (10-step window)", " (window)").replace(" (last reading)", " (last)"), CO[nm]["train_s"], CO[nm]["lat1"][0],
                    mrow[nm]["MAE"], 0, CO[nm]["mem_train"], None))
    for ax, xi, xl, L in [(axs[0], 1, "Training time [s] (log)", "a"), (axs[1], 2, "Single-sample latency [ms] (log)", "b")]:
        offs = {"LSTM": (-30, -9), "GRU": (-24, 2), "CNN-LSTM": (6, -4), "CNN-LSTM-Att": (6, 2),
                "LR (window)": (5, 3), "RF (window)": (-30, 7), "MLP (last)": (5, 3)}
        for p in pts:
            col = C[2] if p[6] is None else (C[0] if p[6] else C[6])
            lab = None
            if L == "a" and p[6] is not None: lab = "main deep models" if p[6] else "ablation variants"
            ax.errorbar(p[xi], p[3], yerr=p[4] or None, fmt="o" if p[6] is not None else "s", color=col, ms=4.5, capsize=2, elinewidth=0.8, label=lab)
            if p[6] is None or (L == "a" and p[6]):
                ax.annotate(p[0], (p[xi], p[3]), fontsize=6.5, xytext=offs.get(p[0], (3, 2)), textcoords="offset points")
        if L == "b":
            ax.annotate("8 deep variants\n0.12–0.15 ms", (0.15, 0.0735), fontsize=6.5, xytext=(14, 8), textcoords="offset points")
        ax.axhline(0.0537, color=GRAY, ls=":", lw=1); ax.text(0.02, 0.0537, " persistence (no training)", transform=ax.get_yaxis_transform(), fontsize=6.5, va="bottom", color="#555")
        if L == "a":
            hd, lb = ax.get_legend_handles_labels(); u = dict(zip(lb, hd)); ax.legend(u.values(), u.keys(), frameon=False, fontsize=6.5, loc="upper left")
        ax.set_xscale("log"); ax.set_xlabel(xl); ax.set_ylabel("Test MAE [K], Setting A"); panel(ax, L)
    fig.tight_layout(); fig.savefig(f"{FIG}/fig13_tradeoff.png"); plt.close(fig)
print("analysis done", list(S.keys()))
