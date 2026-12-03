"""Additional experiments requested in the first review round.

Usage (from the project folder):
  python code/revision.py fair      # deep models refit on train+validation (fixed epochs); tabular train-only
  python code/revision.py ablation  # 2x2x2 factorial architecture ablation (cell x conv x pooling)
  python code/revision.py cv        # rolling-origin (expanding-window) cross-validation, 4 folds
  python code/revision.py gap       # purge-gap sensitivity
  python code/revision.py sens      # local and global input-sensitivity analysis
  python code/revision.py cost      # memory, single-sample latency and batch throughput
Outputs: out/rev_<part>.pkl
Needs out/main.pkl (experiments.py) for the 'fair' part.
"""
import os, sys, time, pickle, tracemalloc
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "predictive_maintenance.csv")
OUT = os.path.join(ROOT, "out")
PART = sys.argv[1] if len(sys.argv) > 1 else "fair"
sys.argv = ["x", DATA, OUT, "--quick"]
sys.path.insert(0, os.path.join(ROOT, "code"))
import numpy as np
import experiments as E
from nn import SeqRegressor, train, Adam
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor

SEEDS = [0, 1, 2, 3, 4]
DEEP = ["lstm", "gru", "cnn_lstm", "cnn_lstm_att"]
T = 10
NW = E.N - T  # number of windows for h = 1 (9,990)


# ---------------------------------------------------------------- helpers
def build_idx(setting, tr, va, te):
    """Like E.build but with explicit window-index arrays (h = 1, T = 10)."""
    starts, tgt = E.make_windows(T, 1)
    num = E.EXO if setting == "exo" else np.column_stack([E.EXO, E.proc])
    rows_tr = np.unique((starts[tr][:, None] + np.arange(T + 1)).ravel())
    mu, sd = num[rows_tr].mean(0), num[rows_tr].std(0)
    ymu, ysd = E.proc[rows_tr].mean(), E.proc[rows_tr].std()
    Z = np.column_stack([(num - mu) / sd, E.onehot])
    W = np.stack([Z[s:s + T] for s in starts])
    return dict(W=W, y=(E.proc[tgt] - ymu) / ysd, yK=E.proc[tgt], tgt=tgt, tr=tr, va=va, te=te,
                ymu=ymu, ysd=ysd, rows_tr=rows_tr, mu=mu, sd=sd)


def chrono_idx(te_start, te_len, va_len, gap):
    te = np.arange(te_start, te_start + te_len)
    va = np.arange(te_start - gap - va_len, te_start - gap)
    tr = np.arange(0, va[0] - gap)
    return tr, va, te


def tab_models():
    return {"LR (10-step window)": lambda: LinearRegression(),
            "RF (10-step window)": lambda: RandomForestRegressor(n_estimators=300, max_depth=12, min_samples_leaf=5,
                                                                 n_jobs=-1, random_state=0)}


def run_block(setting, tr, va, te, kinds, seeds, tab=True, refit=True):
    D = build_idx(setting, tr, va, te)
    W, y = D["W"], D["y"]
    inv = lambda z: z * D["ysd"] + D["ymu"]
    flat = W.reshape(len(W), -1)
    P = {}
    if setting == "ar":
        P["Persistence"] = E.proc[D["tgt"][te] - 1]
    off = np.mean(E.proc[D["rows_tr"]] - E.air[D["rows_tr"]])
    P["Air+offset"] = E.air[D["tgt"][te] - 1] + off
    if tab:
        fit_idx = np.concatenate([tr, va]) if refit else tr
        for nm, mk in tab_models().items():
            P[nm] = inv(mk().fit(flat[fit_idx], y[fit_idx]).predict(flat[te]))
        P["LR (10-step window, train only)"] = inv(LinearRegression().fit(flat[tr], y[tr]).predict(flat[te]))
    SP = {}
    for k in kinds:
        ps = []
        for s in seeds:
            m = SeqRegressor(k, W.shape[2], seed=s)
            train(m, W[tr], y[tr], W[va], y[va], epochs=60, seed=s)
            ps.append(inv(m.predict(W[te])))
        SP[k] = np.array(ps); P[k] = SP[k].mean(0)
    return dict(P=P, SP=SP, yte=D["yK"][te], n=(len(tr), len(va), len(te)), te_rows=D["tgt"][te])


def train_fixed(model, X, y, epochs, bs=64, lr=2e-3, seed=0):
    """Train for a fixed number of epochs without early stopping (used for train+validation refit)."""
    rng = np.random.default_rng(seed + 1000)
    opt = Adam(model.params(), lr=lr)
    for ep in range(epochs):
        perm = rng.permutation(len(X))
        for s in range(0, len(X), bs):
            b = perm[s:s + bs]
            err = model.forward(X[b]) - y[b]
            opt.step(model.backward(2 * err / len(b)))


# ---------------------------------------------------------------- parts
if PART == "fair":
    R = pickle.load(open(os.path.join(OUT, "main.pkl"), "rb"))
    res = {}
    for st in ["exo", "ar"]:
        D = E.build(st, T, "chrono")
        W, y, tr, va, te = D["W"], D["y"], D["tr"], D["va"], D["te"]
        tv = np.concatenate([tr, va])
        inv = lambda z: z * D["ysd"] + D["ymu"]
        res[st] = {}
        for k in DEEP:
            ps = []
            for i, s in enumerate(SEEDS):
                hist = R[(st, "chrono")]["extra"]["hist"][k][i]
                ep_best = int(np.argmin(hist[:, 1]) + 1)
                m = SeqRegressor(k, W.shape[2], seed=s)
                train_fixed(m, W[tv], y[tv], ep_best, seed=s)
                ps.append(inv(m.predict(W[te])))
                print(st, k, s, ep_best, E.metrics(D["yK"][te], ps[-1])["MAE"], flush=True)
            res[st][k] = np.array(ps)
    pickle.dump(res, open(os.path.join(OUT, "rev_fair.pkl"), "wb"))

elif PART == "ablation":
    VAR = ["lstm_att", "gru_att", "cnn_gru", "cnn_gru_att"]
    res = {}
    for st in ["exo", "ar"]:
        D = E.build(st, T, "chrono")
        W, y, tr, va, te = D["W"], D["y"], D["tr"], D["va"], D["te"]
        inv = lambda z: z * D["ysd"] + D["ymu"]
        for k in VAR:
            ps, tt, ep, npar = [], [], [], 0
            for s in SEEDS:
                m = SeqRegressor(k, W.shape[2], seed=s); npar = m.n_params()
                t0 = time.time(); h, _ = train(m, W[tr], y[tr], W[va], y[va], epochs=60, seed=s); tt.append(time.time() - t0)
                ep.append(len(h)); ps.append(inv(m.predict(W[te])))
                print(st, k, s, E.metrics(D["yK"][te], ps[-1])["MAE"], flush=True)
            res[(st, k)] = dict(SP=np.array(ps), params=npar, train_s=float(np.mean(tt)), epochs=float(np.mean(ep)))
    pickle.dump(res, open(os.path.join(OUT, "rev_ablation.pkl"), "wb"))

elif PART == "cv":
    res = {}
    L, G = 1000, 9
    for st in ["exo", "ar"]:
        for f in range(4):
            tr, va, te = chrono_idx(5990 + f * L, L, L, G)
            t0 = time.time()
            res[(st, f)] = run_block(st, tr, va, te, DEEP, SEEDS)
            print("CV", st, f, res[(st, f)]["n"], f"{time.time() - t0:.0f}s",
                  {k: round(E.metrics(res[(st, f)]["yte"], v)["MAE"], 4) for k, v in res[(st, f)]["P"].items()}, flush=True)
            pickle.dump(res, open(os.path.join(OUT, "rev_cv.pkl"), "wb"))

elif PART == "gap":
    res = {}
    n_te, n_va = 1489, 1488
    for G in [0, 9, 100, 500, 1000]:
        for st in ["exo", "ar"]:
            tr, va, te = chrono_idx(NW - n_te, n_te, n_va, G)
            res[(st, G)] = run_block(st, tr, va, te, ["lstm", "cnn_lstm", "cnn_lstm_att"], SEEDS)
            print("GAP", G, st, res[(st, G)]["n"],
                  {k: round(E.metrics(res[(st, G)]["yte"], v)["MAE"], 4) for k, v in res[(st, G)]["P"].items()}, flush=True)
            pickle.dump(res, open(os.path.join(OUT, "rev_gap.pkl"), "wb"))

elif PART == "sens":
    rng = np.random.default_rng(123)
    res = {}
    for st in ["exo", "ar"]:
        D = E.build(st, T, "chrono")
        W, y, tr, va, te = D["W"], D["y"], D["tr"], D["va"], D["te"]
        tv = np.concatenate([tr, va])
        ysd = D["ysd"]
        groups = {"Air temp.": [0], "Rot. speed": [1], "Torque": [2], "Tool wear": [3]}
        if st == "ar":
            groups["Lagged process temp."] = [4]
        nnum = 4 if st == "exo" else 5
        groups["Type"] = list(range(nnum, nnum + 3))
        lr = LinearRegression().fit(W[tv].reshape(len(tv), -1), y[tv])
        mods = {"LR (10-step window)": lambda X, m=lr: m.predict(X.reshape(len(X), -1))}
        for k in DEEP:
            fs = []
            for s in SEEDS:
                m = SeqRegressor(k, W.shape[2], seed=s); train(m, W[tr], y[tr], W[va], y[va], epochs=60, seed=s)
                fs.append(m)
            mods[k] = (lambda X, fs=fs: np.mean([f.predict(X) for f in fs], 0))
        Xte = W[te]; yK = D["yK"][te]
        for name, f in mods.items():
            base = f(Xte)
            out = dict(local={}, local_last={}, sobol_S={}, sobol_ST={}, perm={})
            # local sensitivity: central finite difference, +/- 0.1 training SD, whole window and last record only
            for g, cols in groups.items():
                if g == "Type":
                    continue
                c = cols[0]; dlt = 0.1
                for tag, sl in [("local", slice(None)), ("local_last", slice(-1, None))]:
                    Xp = Xte.copy(); Xm = Xte.copy()
                    Xp[:, sl, c] += dlt; Xm[:, sl, c] -= dlt
                    der = (f(Xp) - f(Xm)) / (2 * dlt) * ysd      # K per training SD of the feature
                    out[tag][g] = (float(np.mean(der)), float(np.std(der)), float(np.mean(np.abs(der))))
            # global: permutation importance (increase in MAE, 20 repeats) and Sobol/Jansen indices on feature groups
            mae0 = np.mean(np.abs(yK - (base * ysd + D["ymu"])))
            n = len(Xte)
            for g, cols in groups.items():
                inc = []
                for r in range(20):
                    p = rng.permutation(n); Xp = Xte.copy(); Xp[:, :, cols] = Xte[p][:, :, cols]
                    inc.append(np.mean(np.abs(yK - (f(Xp) * ysd + D["ymu"]))) - mae0)
                out["perm"][g] = (float(np.mean(inc)), float(np.std(inc)))
            S, ST = {g: [] for g in groups}, {g: [] for g in groups}
            for r in range(10):
                ia, ib = rng.integers(0, n, n), rng.integers(0, n, n)
                A, B = Xte[ia], Xte[ib]
                fA, fB = f(A) * ysd, f(B) * ysd
                V = np.var(np.concatenate([fA, fB]))
                for g, cols in groups.items():
                    ABi = A.copy(); ABi[:, :, cols] = B[:, :, cols]
                    fABi = f(ABi) * ysd
                    S[g].append((V - 0.5 * np.mean((fB - fABi) ** 2)) / V)
                    ST[g].append(0.5 * np.mean((fA - fABi) ** 2) / V)
            for g in groups:
                out["sobol_S"][g] = (float(np.mean(S[g])), float(np.std(S[g])))
                out["sobol_ST"][g] = (float(np.mean(ST[g])), float(np.std(ST[g])))
            res[(st, name)] = out
            print(st, name, out["local"], out["sobol_ST"], flush=True)
    pickle.dump(res, open(os.path.join(OUT, "rev_sens.pkl"), "wb"))

elif PART == "cost":
    import gc
    res = {}
    st = "ar"
    D = E.build(st, T, "chrono")
    W, y, tr, va, te = D["W"], D["y"], D["tr"], D["va"], D["te"]
    tv = np.concatenate([tr, va]); flat = W.reshape(len(W), -1)
    one = W[te][:1]; batch = W[te][:2048] if len(te) >= 2048 else W[te]

    def lat_single(f, x, reps=500):
        for _ in range(20): f(x)
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter(); f(x); ts.append(time.perf_counter() - t0)
        return float(np.median(ts) * 1e3), float(np.percentile(ts, 95) * 1e3)

    def peak_mem(fn):
        gc.collect(); tracemalloc.start(); fn(); cur, peak = tracemalloc.get_traced_memory(); tracemalloc.stop()
        return peak / 2 ** 20

    def batch_time(f, X, reps=5):
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter(); f(X); ts.append(time.perf_counter() - t0)
        return float(np.median(ts) / len(X) * 1e3), float(np.median(ts) * 1e3)

    for k in DEEP + ["lstm_att", "gru_att", "cnn_gru", "cnn_gru_att"]:
        m = SeqRegressor(k, W.shape[2], seed=0)
        t0 = time.time(); h, _ = train(m, W[tr], y[tr], W[va], y[va], epochs=60, seed=0); tt = time.time() - t0
        m2 = SeqRegressor(k, W.shape[2], seed=0)
        tr_peak = peak_mem(lambda: train(m2, W[tr], y[tr], W[va], y[va], epochs=1, seed=0))
        f = lambda X, m=m: m.predict(X)
        res[k] = dict(params=m.n_params(), weights_kb=m.n_params() * 8 / 1024, train_s=tt, epochs=len(h),
                      lat1=lat_single(f, one), batch=batch_time(f, batch),
                      mem_inf1=peak_mem(lambda: f(one)), mem_infB=peak_mem(lambda: f(batch)), mem_train=tr_peak)
        print(k, res[k], flush=True)
    tabs = {"LR (10-step window)": LinearRegression(),
            "RF (10-step window)": RandomForestRegressor(n_estimators=300, max_depth=12, min_samples_leaf=5, n_jobs=1, random_state=0),
            "MLP (last reading)": MLPRegressor(hidden_layer_sizes=(64, 32), early_stopping=True, max_iter=500, random_state=0)}
    for nm, m in tabs.items():
        X = flat if "window" in nm else W[:, -1, :]
        t0 = time.time(); m.fit(X[tv], y[tv]); tt = time.time() - t0
        if "LR" in nm:
            npar = m.coef_.size + 1
        elif "RF" in nm:
            npar = int(sum(e.tree_.node_count for e in m.estimators_))
        else:
            npar = int(sum(c.size for c in m.coefs_) + sum(b.size for b in m.intercepts_))
        size_kb = len(pickle.dumps(m)) / 1024
        xo = X[te][:1]; xb = X[te][:2048]
        f = lambda Z, m=m: m.predict(Z)
        res[nm] = dict(params=npar, weights_kb=size_kb, train_s=tt, lat1=lat_single(f, xo, reps=200 if "RF" in nm else 500),
                       batch=batch_time(f, xb), mem_inf1=peak_mem(lambda: f(xo)), mem_infB=peak_mem(lambda: f(xb)),
                       mem_train=peak_mem(lambda: type(m)(**m.get_params()).fit(X[tv], y[tv])))
        print(nm, res[nm], flush=True)
    pickle.dump(res, open(os.path.join(OUT, "rev_cost.pkl"), "wb"))
print("ALL DONE", PART)
