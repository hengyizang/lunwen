import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # project folder
DATA = os.path.join(ROOT, 'data', 'predictive_maintenance.csv')
import pickle, json, sys, os
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.argv = ['x', DATA, os.path.join(ROOT,'out'), '--quick']
sys.path.insert(0, os.path.join(ROOT, 'code'))
import experiments as E
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor

OUT = os.path.join(ROOT, "out"); FIG = os.path.join(ROOT, "figs"); os.makedirs(FIG, exist_ok=True)
R = pickle.load(open(f"{OUT}/main.pkl", "rb"))
S = pickle.load(open(f"{OUT}/sens.pkl", "rb"))
NAMES = {"lstm": "LSTM", "gru": "GRU", "cnn_lstm": "CNN-LSTM", "cnn_lstm_att": "CNN-LSTM-Att"}
C = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300"]
GRAY = "#8a8a85"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e3", "grid.linewidth": 0.6, "axes.edgecolor": "#6b6b66",
                     "font.family": "DejaVu Sans", "savefig.dpi": 300, "savefig.bbox": "tight"})


def dm_test(e1, e2, h=1):
    """Diebold-Mariano with Harvey-Leybourne-Newbold correction, squared loss. d = e1^2 - e2^2."""
    d = e1 ** 2 - e2 ** 2
    n = len(d); dbar = d.mean()
    gamma0 = np.var(d)
    var = gamma0 / n
    stat = dbar / np.sqrt(var)
    stat *= np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    p = 2 * stats.t.sf(abs(stat), df=n - 1)
    return stat, p


# --- refit tabular models on train+validation (they need no early stopping) ---
def refit_tabular(setting, split):
    D = E.build(setting, 10, split)
    W = D["W"]; y = D["y"]; tv = np.concatenate([D["tr"], D["va"]]); te = D["te"]
    inv = lambda z: z * D["ysd"] + D["ymu"]
    last = W[:, -1, :]; flat = W.reshape(len(W), -1)
    models = {
        "LR (last reading)": (LinearRegression(), last),
        "RF (last reading)": (RandomForestRegressor(n_estimators=300, max_depth=6, min_samples_leaf=10, n_jobs=-1, random_state=0), last),
        "MLP (last reading)": (MLPRegressor(hidden_layer_sizes=(64, 32), early_stopping=True, max_iter=500, random_state=0), last),
        "LR (10-step window)": (LinearRegression(), flat),
        "RF (10-step window)": (RandomForestRegressor(n_estimators=300, max_depth=12, min_samples_leaf=5, n_jobs=-1, random_state=0), flat),
    }
    out = {}
    for k, (m, X) in models.items():
        m.fit(X[tv], y[tv]); out[k] = inv(m.predict(X[te]))
    return out


TAB = {}
for key in R:
    TAB[key] = refit_tabular(*key)
pickle.dump(TAB, open(f"{OUT}/tab_refit.pkl", "wb"))

summary = {}
for (setting, split), r in R.items():
    yte = r["yte"]; rows = []
    naive = "Persistence" if setting == "ar" else "Air+offset"
    for name in (["Persistence"] if setting == "ar" else []) + ["Air+offset"]:
        rows.append((name, E.metrics(yte, r["preds"][name]), None, r["preds"][name]))
    for name, p in TAB[(setting, split)].items():
        rows.append((name, E.metrics(yte, p), None, p))
    for k in E.DEEP:
        x = r["res"][k]
        rows.append((NAMES[k], x["mean"], x["sd"], r["preds"][k]))
    # reference for DM: best non-deep model by RMSE
    ref = min([rw for rw in rows if rw[0] not in NAMES.values()], key=lambda z: z[1]["RMSE"])
    tbl = []
    for name, m, sd, p in rows:
        if name in NAMES.values():
            st, pv = dm_test(yte - p, yte - ref[3])
        else:
            st, pv = (np.nan, np.nan) if name == ref[0] else dm_test(yte - p, yte - ref[3])
        tbl.append(dict(model=name, **{k: m[k] for k in ["MAE", "RMSE", "MAPE", "R2"]},
                        sd=None if sd is None else {k: sd[k] for k in ["MAE", "RMSE", "R2"]},
                        dm=float(st), p=float(pv)))
    summary[f"{setting}_{split}"] = dict(ref=ref[0], n=r["n"], rows=tbl)
    if setting == "ar" or True:
        extra = {k: dict(params=r["res"][k]["params"], train_s=r["res"][k]["train_s"],
                         latency_ms=r["res"][k]["latency_ms"], epochs=r["res"][k]["epochs"]) for k in E.DEEP}
        summary[f"{setting}_{split}"]["cost"] = extra

# DM between deep models (CNN-LSTM vs LSTM) per setting
for (setting, split), r in R.items():
    yte = r["yte"]
    summary[f"{setting}_{split}"]["cnn_vs_lstm"] = dm_test(yte - r["preds"]["cnn_lstm"], yte - r["preds"]["lstm"])
    summary[f"{setting}_{split}"]["att_vs_cnn"] = dm_test(yte - r["preds"]["cnn_lstm_att"], yte - r["preds"]["cnn_lstm"])

# sensitivity
sens_T = {f"{s}_{T}": dict(mean=v["mean"], sd=v["sd"]) for (tag, s, T), v in [(k, v) for k, v in S.items() if k[0] == "T"]}
sens_h = {}
for k, v in S.items():
    if k[0] == "h":
        sens_h[k[1]] = {m: dict(mean=x["mean"], sd=x["sd"]) for m, x in v.items()}
summary["sens_T"] = sens_T; summary["sens_h"] = sens_h
json.dump(summary, open(f"{OUT}/summary.json", "w"), indent=1, default=float)

# ================= FIGURES =================
# Fig 2: correlation matrix
import pandas as pd
d = pd.read_csv(DATA)
cols = ["Air temperature", "Process temperature", "Rotational speed", "Torque", "Tool wear"]
cm = d[cols].corr().values
fig, ax = plt.subplots(figsize=(4.9, 4.1))
im = ax.imshow(cm, cmap="RdBu_r", vmin=-1, vmax=1)
lab = ["Air temp.", "Process temp.", "Rot. speed", "Torque", "Tool wear"]
ax.set_xticks(range(5)); ax.set_xticklabels(lab, rotation=35, ha="right"); ax.set_yticks(range(5)); ax.set_yticklabels(lab)
ax.grid(False)
for i in range(5):
    for j in range(5):
        ax.text(j, i, f"{cm[i, j]:.2f}", ha="center", va="center", fontsize=8, color="white" if abs(cm[i, j]) > 0.6 else "#222")
fig.colorbar(im, ax=ax, fraction=0.046, label="Pearson r")
fig.tight_layout(); fig.savefig(f"{FIG}/fig2_corr.png"); plt.close(fig)

# Fig 3: data-generating structure: process-air offset over row index
off = d["Process temperature"].values - d["Air temperature"].values
n = len(off); ntr = int(0.7 * (n - 10)); nva = int(0.15 * (n - 10))
fig, ax = plt.subplots(figsize=(6.6, 2.5))
ax.plot(np.arange(n), off, color=C[0], lw=0.8)
for a, b, lbl in [(0, ntr + 10, "train"), (ntr + 20, ntr + nva + 10, "validation"), (ntr + nva + 20, n, "test")]:
    ax.axvspan(a, b, color={"train": "#ffffff", "validation": "#f3efe4", "test": "#e6eef9"}[lbl], zorder=0)
    ax.text((a + b) / 2, off.max() + 0.15, lbl, ha="center", fontsize=8, color="#444")
for nm, (a, b) in {"train": (0, ntr + 10), "test": (ntr + nva + 20, n)}.items():
    ax.hlines(off[a:b].mean(), a, b, color=C[1], lw=1.5, ls="--")
ax.set_xlabel("Record index (native row order)"); ax.set_ylabel("Process - air temp. [K]")
ax.set_ylim(off.min() - 0.3, off.max() + 0.5)
fig.tight_layout(); fig.savefig(f"{FIG}/fig3_offset.png"); plt.close(fig)

# Fig 4: leakage effect bar chart (RMSE, random vs chrono, exo setting)
fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.0), sharey=False)
models = ["LR (last reading)", "RF (last reading)", "MLP (last reading)", "LSTM", "GRU", "CNN-LSTM", "CNN-LSTM-Att"]
short = ["LR", "RF", "MLP", "LSTM", "GRU", "CNN-LSTM", "CNN-LSTM-Att"]
for ax, metric in zip(axs, ["R2", "MAE"]):
    x = np.arange(len(models)); w = 0.38
    for j, (split, col, lbl) in enumerate([("random", GRAY, "Random window split (original)"), ("chrono", C[0], "Chronological + purge gap")]):
        rows = {z["model"]: z for z in summary[f"exo_{split}"]["rows"]}
        vals = [rows[m][metric] for m in models]
        err = [rows[m]["sd"][metric] if rows[m]["sd"] else 0 for m in models]
        ax.bar(x + (j - 0.5) * w, vals, w - 0.03, color=col, label=lbl, yerr=err, error_kw=dict(lw=0.8, capsize=2))
    ax.set_xticks(x); ax.set_xticklabels(short, fontsize=7, rotation=35, ha="right")
    ax.set_ylabel({"R2": "$R^2$", "MAE": "MAE [K]"}[metric]); ax.grid(axis="x", visible=False)
h_, l_ = axs[0].get_legend_handles_labels(); fig.legend(h_, l_, fontsize=7.5, frameon=False, loc="upper center", ncol=2)
fig.tight_layout(rect=(0, 0, 1, 0.92)); fig.savefig(f"{FIG}/fig4_leakage.png"); plt.close(fig)

# Fig 5: loss curves (chrono, both settings, seed 0)
fig, axs = plt.subplots(1, 2, figsize=(6.8, 2.6))
for ax, setting, ttl in zip(axs, ["exo", "ar"], ["Setting E (exogenous inputs)", "Setting A (with lagged process temp.)"]):
    for i, k in enumerate(E.DEEP):
        h = R[(setting, "chrono")]["extra"]["hist"][k][0]
        ax.plot(np.arange(1, len(h) + 1), h[:, 0], color=C[i], lw=1.2, label=f"{NAMES[k]} train")
        ax.plot(np.arange(1, len(h) + 1), h[:, 1], color=C[i], lw=1.2, ls="--")
    ax.set_yscale("log"); ax.set_title(ttl, fontsize=9); ax.set_xlabel("Epoch"); ax.set_ylabel("MSE (standardised)")
axs[1].legend(fontsize=6.5, frameon=False, ncol=1, title="solid: train, dashed: validation", title_fontsize=6.5)
fig.tight_layout(); fig.savefig(f"{FIG}/fig5_loss.png"); plt.close(fig)

# Fig 6: predicted vs actual (chrono), both settings, 200 samples
fig, axs = plt.subplots(2, 1, figsize=(6.8, 4.4), sharex=True)
for ax, setting, ttl in zip(axs, ["exo", "ar"], ["(a) Setting E", "(b) Setting A"]):
    r = R[(setting, "chrono")]; sl = slice(0, 200)
    ax.plot(r["te_rows"][sl], r["yte"][sl], color="#222", lw=1.3, label="Actual")
    if setting == "ar":
        ax.plot(r["te_rows"][sl], r["preds"]["Persistence"][sl], color=GRAY, lw=1, ls=":", label="Persistence")
    else:
        ax.plot(r["te_rows"][sl], TAB[(setting, "chrono")]["LR (10-step window)"][sl], color=GRAY, lw=1, ls=":", label="LR (window, refit)")
    ax.plot(r["te_rows"][sl], r["preds"]["lstm"][sl], color=C[0], lw=1, label="LSTM")
    ax.plot(r["te_rows"][sl], r["preds"]["cnn_lstm"][sl], color=C[1], lw=1, label="CNN-LSTM")
    ax.set_title(ttl, fontsize=9, loc="left"); ax.set_ylabel("Process temp. [K]")
axs[0].legend(fontsize=7, frameon=False, ncol=4, loc="upper left")
axs[1].set_xlabel("Record index (test block)")
fig.tight_layout(); fig.savefig(f"{FIG}/fig6_pred.png"); plt.close(fig)

# Fig 7: error heatmap: record block x Type (CNN-LSTM, Setting A and E chrono)
fig, axs = plt.subplots(1, 2, figsize=(6.8, 2.4))
for ax, setting, ttl in zip(axs, ["exo", "ar"], ["(a) Setting E, CNN-LSTM", "(b) Setting A, CNN-LSTM"]):
    r = R[(setting, "chrono")]; err = np.abs(r["yte"] - r["preds"]["cnn_lstm"])
    bins = np.linspace(r["te_rows"].min(), r["te_rows"].max() + 1, 11)
    b = np.digitize(r["te_rows"], bins) - 1
    M = np.full((3, 10), np.nan); Nn = np.zeros((3, 10), int)
    for t in range(3):
        for j in range(10):
            sel = (r["typ"] == t) & (b == j)
            Nn[t, j] = sel.sum()
            if sel.sum() >= 5: M[t, j] = err[sel].mean()
    im = ax.imshow(M, aspect="auto", cmap="Blues", origin="lower")
    ax.set_yticks([0, 1, 2]); ax.set_yticklabels(["L", "M", "H"]); ax.set_ylabel("Machine variant")
    ax.set_xticks(range(10)); ax.set_xticklabels([f"{int(bins[j])}" for j in range(10)], rotation=60, fontsize=6.5)
    ax.set_xlabel("Record block start (test period)"); ax.grid(False); ax.set_title(ttl, fontsize=9, loc="left")
    fig.colorbar(im, ax=ax, fraction=0.05, label="MAE [K]")
fig.tight_layout(); fig.savefig(f"{FIG}/fig7_errmap.png"); plt.close(fig)

# Fig 8: horizon study
fig, ax = plt.subplots(figsize=(4.6, 2.9))
hs = sorted(sens_h)
for i, (m, lbl) in enumerate([("Persistence", "Persistence"), ("LR (10-step window)", "LR (window)"), ("lstm", "LSTM"), ("cnn_lstm", "CNN-LSTM")]):
    vals = [sens_h[h][m]["mean"]["RMSE"] for h in hs]
    sds = [sens_h[h][m]["sd"]["RMSE"] if sens_h[h][m]["sd"] else 0 for h in hs]
    ax.errorbar(hs, vals, yerr=sds, color=[GRAY, C[2], C[0], C[1]][i], marker="o", ms=4, lw=1.4, capsize=2, label=lbl)
ax.set_xlabel("Forecast horizon h [records]"); ax.set_ylabel("Test RMSE [K]"); ax.set_xticks(hs)
ax.legend(fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig8_horizon.png"); plt.close(fig)

# Fig 9: attention weights
fig, ax = plt.subplots(figsize=(4.6, 2.5))
for i, setting in enumerate(["exo", "ar"]):
    A = np.array(R[(setting, "chrono")]["extra"]["attn"])
    ax.errorbar(np.arange(-9, 1), A.mean(0), yerr=A.std(0, ddof=1), color=C[i], marker="o", ms=4, lw=1.4, capsize=2,
                label={"exo": "Setting E", "ar": "Setting A"}[setting])
ax.set_xlabel("Window position (0 = most recent record)"); ax.set_ylabel("Mean attention weight")
ax.legend(fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig9_attention.png"); plt.close(fig)
print(json.dumps({k: v for k, v in summary.items() if k.startswith(("exo", "ar"))}, indent=0, default=float)[:200])
