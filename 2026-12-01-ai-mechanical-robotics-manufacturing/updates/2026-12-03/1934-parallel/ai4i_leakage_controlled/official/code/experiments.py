"""Revised experimental protocol for the AI4I 2020 process-temperature study.

Usage: python3 -I experiments.py <csv> <outdir> [--quick]
"""
import sys, os, json, time, pickle
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nn import SeqRegressor, train

CSV, OUT = sys.argv[1], sys.argv[2]
QUICK = "--quick" in sys.argv
os.makedirs(OUT, exist_ok=True)
SEEDS = [0, 1, 2, 3, 4] if not QUICK else [0]
DEEP = ["lstm", "gru", "cnn_lstm", "cnn_lstm_att"]

d = pd.read_csv(CSV)
air = d["Air temperature"].values; proc = d["Process temperature"].values
typ = d["Type"].map({"L": 0, "M": 1, "H": 2}).values
onehot = np.eye(3)[typ]
EXO = np.column_stack([air, d["Rotational speed"].values, d["Torque"].values, d["Tool wear"].values])
N = len(d)


def make_windows(T, h=1):
    idx = np.arange(N - T - h + 1)      # window start i: rows i..i+T-1, target row i+T-1+h
    return idx, idx + T - 1 + h


def splits(kind, T, h=1):
    starts, tgt = make_windows(T, h)
    G = T + h - 1
    n = len(starts)
    if kind == "chrono":
        n_tr = int(0.70 * n); n_va = int(0.15 * n)
        tr = np.arange(0, n_tr)
        va = np.arange(n_tr + G, n_tr + n_va)          # purge gap so no row is shared
        te = np.arange(n_tr + n_va + G, n)
    else:  # random (original protocol)
        rng = np.random.default_rng(42)
        p = rng.permutation(n)
        n_tr = int(0.70 * n); n_va = int(0.15 * n)
        tr, va, te = p[:n_tr], p[n_tr:n_tr + n_va], p[n_tr + n_va:]
    return starts, tgt, tr, va, te


def build(setting, T, split, h=1):
    starts, tgt, tr, va, te = splits(split, T, h)
    num = EXO if setting == "exo" else np.column_stack([EXO, proc])
    # scaling statistics from rows covered by training windows only
    rows_tr = np.unique((starts[tr][:, None] + np.arange(T + h)).ravel())
    mu, sd = num[rows_tr].mean(0), num[rows_tr].std(0)
    ymu, ysd = proc[rows_tr].mean(), proc[rows_tr].std()
    Z = np.column_stack([(num - mu) / sd, onehot])
    W = np.stack([Z[s:s + T] for s in starts])          # (n,T,F)
    y = (proc[tgt] - ymu) / ysd
    return dict(W=W, y=y, yK=proc[tgt], tgt=tgt, starts=starts, tr=tr, va=va, te=te,
                ymu=ymu, ysd=ysd, typ=typ[tgt], rows_tr=rows_tr)


def metrics(y, p):
    e = y - p
    return dict(MAE=float(np.mean(np.abs(e))), RMSE=float(np.sqrt(np.mean(e ** 2))),
                MAPE=float(100 * np.mean(np.abs(e / y))),
                R2=float(1 - np.sum(e ** 2) / np.sum((y - y.mean()) ** 2)))


def run(setting, split, T=10, models=None, seeds=SEEDS, epochs=60, h=1):
    D = build(setting, T, split, h)
    W, y, tr, va, te = D["W"], D["y"], D["tr"], D["va"], D["te"]
    inv = lambda z: z * D["ysd"] + D["ymu"]
    yte = D["yK"][te]
    preds, res, extra = {}, {}, {}
    last = W[:, -1, :]; flat = W.reshape(len(W), -1)
    tab = {}
    if models is None or "tab" in models:
        # naive baselines
        if setting == "ar":
            preds["Persistence"] = proc[D["tgt"][te] - h]
        off = np.mean(proc[D["rows_tr"]] - air[D["rows_tr"]])
        preds["Air+offset"] = air[D["tgt"][te] - h] + off
        tab = {
            "LR (last reading)": (LinearRegression(), last),
            "RF (last reading)": (RandomForestRegressor(n_estimators=300, max_depth=6, min_samples_leaf=10, n_jobs=-1, random_state=0), last),
            "MLP (last reading)": (MLPRegressor(hidden_layer_sizes=(64, 32), early_stopping=True, max_iter=500, random_state=0), last),
            "LR (10-step window)": (LinearRegression(), flat),
            "RF (10-step window)": (RandomForestRegressor(n_estimators=300, max_depth=12, min_samples_leaf=5, n_jobs=-1, random_state=0), flat),
        }
        for name, (m, X) in tab.items():
            t0 = time.time(); m.fit(X[tr], y[tr]); extra[name] = dict(train_s=time.time() - t0)
            preds[name] = inv(m.predict(X[te]))
    for name, p in preds.items():
        res[name] = dict(mean=metrics(yte, p), sd=None)
    seed_preds = {}
    for kind in (DEEP if models is None else [m for m in models if m in DEEP]):
        runs, ps, hists, times = [], [], [], []
        for s in seeds:
            m = SeqRegressor(kind, W.shape[2], seed=s)
            t0 = time.time()
            h, best = train(m, W[tr], y[tr], W[va], y[va], epochs=epochs, seed=s)
            tt = time.time() - t0
            t1 = time.time(); p = inv(m.predict(W[te])); lat = (time.time() - t1) / len(te) * 1e3
            ps.append(p); runs.append(metrics(yte, p)); hists.append(h); times.append((tt, lat, len(h)))
            if kind == "cnn_lstm_att":
                m.forward(W[te][:512]); extra.setdefault("attn", []).append(m.layers[2].alpha.mean(0))
            print(setting, split, T, kind, s, {k: round(v, 4) for k, v in runs[-1].items()}, f"{tt:.0f}s ep={len(h)}", flush=True)
        keys = runs[0].keys()
        res[kind] = dict(mean={k: float(np.mean([r[k] for r in runs])) for k in keys},
                         sd={k: float(np.std([r[k] for r in runs], ddof=1)) if len(runs) > 1 else 0.0 for k in keys},
                         runs=runs, params=m.n_params(),
                         train_s=float(np.mean([t[0] for t in times])),
                         latency_ms=float(np.mean([t[1] for t in times])),
                         epochs=float(np.mean([t[2] for t in times])))
        seed_preds[kind] = np.array(ps)
        preds[kind] = np.mean(ps, 0)
        extra.setdefault("hist", {})[kind] = hists
    return dict(res=res, preds=preds, seed_preds=seed_preds, yte=yte, te_rows=D["tgt"][te],
                typ=D["typ"][te], extra=extra, n=(len(tr), len(va), len(te)))


if __name__ == "__main__":
    part = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "main"
    if part == "main":
        allres = {}
        for split in ["chrono", "random"]:
            for setting in ["exo", "ar"]:
                t0 = time.time()
                allres[(setting, split)] = run(setting, split)
                print("DONE", setting, split, f"{time.time() - t0:.0f}s", flush=True)
                pickle.dump(allres, open(f"{OUT}/main.pkl", "wb"))
    else:
        sens = {}
        for T in [5, 10, 20, 30]:
            for setting in ["exo", "ar"]:
                r = run(setting, "chrono", T=T, models=["cnn_lstm"], seeds=SEEDS[:3])
                sens[("T", setting, T)] = r["res"]["cnn_lstm"]
                pickle.dump(sens, open(f"{OUT}/sens.pkl", "wb"))
        for h in [1, 5, 10, 30]:
            r = run("ar", "chrono", T=10, models=["tab", "cnn_lstm", "lstm"], seeds=SEEDS[:3], h=h)
            sens[("h", h)] = r["res"]
            pickle.dump(sens, open(f"{OUT}/sens.pkl", "wb"))
    print("ALL DONE", part)
