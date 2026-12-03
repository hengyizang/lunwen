"""Minimal NumPy sequence models with exact backprop-through-time.

Models: LSTM, GRU, CNN-LSTM, CNN-LSTM with additive temporal attention.
All share: input (B,T,F) -> scalar regression output, trained with Adam on MSE.
"""
import numpy as np


def sigmoid(x):
    return 0.5 * (1.0 + np.tanh(0.5 * x))


def glorot(rng, fan_in, fan_out, shape):
    lim = np.sqrt(6.0 / (fan_in + fan_out))
    return rng.uniform(-lim, lim, size=shape)


# ---------------------------------------------------------------- layers
class Conv1DCausal:
    """Causal 1-D convolution + ReLU. x:(B,T,F) -> (B,T,C)."""

    def __init__(self, rng, F, C, K):
        self.K, self.F, self.C = K, F, C
        self.p = {"W": glorot(rng, F * K, C, (K, F, C)), "b": np.zeros(C)}

    def forward(self, x):
        B, T, F = x.shape
        xp = np.concatenate([np.zeros((B, self.K - 1, F)), x], axis=1)
        # patches: (B,T,K,F)
        idx = np.arange(T)[:, None] + np.arange(self.K)[None, :]
        P = xp[:, idx, :]
        a = np.einsum("btkf,kfc->btc", P, self.p["W"]) + self.p["b"]
        z = np.maximum(a, 0.0)
        self.cache = (P, a, idx, xp.shape)
        return z

    def backward(self, dz):
        P, a, idx, xpshape = self.cache
        da = dz * (a > 0)
        g = {"W": np.einsum("btkf,btc->kfc", P, da), "b": da.sum((0, 1))}
        dP = np.einsum("btc,kfc->btkf", da, self.p["W"])
        dxp = np.zeros(xpshape)
        for k in range(self.K):
            dxp[:, idx[:, k], :] += dP[:, :, k, :]
        return dxp[:, self.K - 1:, :], g


class LSTM:
    """Single-layer LSTM returning all hidden states (B,T,H)."""

    def __init__(self, rng, F, H):
        self.H = H
        W = glorot(rng, F + H, 4 * H, (F + H, 4 * H))
        b = np.zeros(4 * H)
        b[H:2 * H] = 1.0  # forget-gate bias = 1
        # gate order: i, f, g, o
        self.p = {"W": W, "b": b}

    def forward(self, x):
        B, T, F = x.shape
        H = self.H
        h = np.zeros((B, H)); c = np.zeros((B, H))
        self.cache = []
        hs = np.zeros((B, T, H))
        for t in range(T):
            z = np.concatenate([x[:, t], h], axis=1)
            a = z @ self.p["W"] + self.p["b"]
            i = sigmoid(a[:, :H]); f = sigmoid(a[:, H:2 * H])
            g = np.tanh(a[:, 2 * H:3 * H]); o = sigmoid(a[:, 3 * H:])
            c_new = f * c + i * g
            tc = np.tanh(c_new)
            h = o * tc
            self.cache.append((z, i, f, g, o, c, tc))
            c = c_new
            hs[:, t] = h
        self.F = F
        return hs

    def backward(self, dhs):
        B, T, H = dhs.shape
        F = self.F
        gW = np.zeros_like(self.p["W"]); gb = np.zeros_like(self.p["b"])
        dx = np.zeros((B, T, F))
        dh_next = np.zeros((B, H)); dc_next = np.zeros((B, H))
        for t in reversed(range(T)):
            z, i, f, g, o, c_prev, tc = self.cache[t]
            dh = dhs[:, t] + dh_next
            do = dh * tc
            dc = dc_next + dh * o * (1 - tc ** 2)
            di = dc * g; dg = dc * i; df = dc * c_prev
            dc_next = dc * f
            da = np.concatenate([di * i * (1 - i), df * f * (1 - f),
                                 dg * (1 - g ** 2), do * o * (1 - o)], axis=1)
            gW += z.T @ da; gb += da.sum(0)
            dz = da @ self.p["W"].T
            dx[:, t] = dz[:, :F]; dh_next = dz[:, F:]
        return dx, {"W": gW, "b": gb}


class GRU:
    """Single-layer GRU returning all hidden states (B,T,H)."""

    def __init__(self, rng, F, H):
        self.H = H
        self.p = {"Wzr": glorot(rng, F + H, 2 * H, (F + H, 2 * H)), "bzr": np.zeros(2 * H),
                  "Wx": glorot(rng, F, H, (F, H)), "Wh": glorot(rng, H, H, (H, H)), "bn": np.zeros(H)}

    def forward(self, x):
        B, T, F = x.shape
        H = self.H
        h = np.zeros((B, H)); hs = np.zeros((B, T, H)); self.cache = []
        for t in range(T):
            xt = x[:, t]
            zc = np.concatenate([xt, h], 1)
            a = zc @ self.p["Wzr"] + self.p["bzr"]
            u = sigmoid(a[:, :H]); r = sigmoid(a[:, H:])
            rh = r * h
            n = np.tanh(xt @ self.p["Wx"] + rh @ self.p["Wh"] + self.p["bn"])
            h_new = (1 - u) * n + u * h
            self.cache.append((xt, zc, u, r, h, rh, n))
            h = h_new; hs[:, t] = h
        self.F = F
        return hs

    def backward(self, dhs):
        B, T, H = dhs.shape
        F = self.F
        g = {k: np.zeros_like(v) for k, v in self.p.items()}
        dx = np.zeros((B, T, F)); dh_next = np.zeros((B, H))
        for t in reversed(range(T)):
            xt, zc, u, r, h_prev, rh, n = self.cache[t]
            dh = dhs[:, t] + dh_next
            dn = dh * (1 - u); du = dh * (h_prev - n); dh_prev = dh * u
            dan = dn * (1 - n ** 2)
            g["Wx"] += xt.T @ dan; g["Wh"] += rh.T @ dan; g["bn"] += dan.sum(0)
            dxt = dan @ self.p["Wx"].T
            drh = dan @ self.p["Wh"].T
            dr = drh * h_prev; dh_prev += drh * r
            da = np.concatenate([du * u * (1 - u), dr * r * (1 - r)], 1)
            g["Wzr"] += zc.T @ da; g["bzr"] += da.sum(0)
            dzc = da @ self.p["Wzr"].T
            dxt += dzc[:, :F]; dh_prev += dzc[:, F:]
            dx[:, t] = dxt; dh_next = dh_prev
        return dx, g


class LastStep:
    def __init__(self, *a):
        self.p = {}

    def forward(self, hs):
        self.shape = hs.shape
        return hs[:, -1]

    def backward(self, d):
        dhs = np.zeros(self.shape); dhs[:, -1] = d
        return dhs, {}


class AdditiveAttention:
    """Bahdanau-style temporal attention pooling: e_t = v^T tanh(W h_t + b)."""

    def __init__(self, rng, H, A):
        self.p = {"W": glorot(rng, H, A, (H, A)), "b": np.zeros(A), "v": glorot(rng, A, 1, (A,))}

    def forward(self, hs):
        u = np.tanh(hs @ self.p["W"] + self.p["b"])        # (B,T,A)
        e = u @ self.p["v"]                                # (B,T)
        e = e - e.max(1, keepdims=True)
        al = np.exp(e); al /= al.sum(1, keepdims=True)
        ctx = np.einsum("bt,bth->bh", al, hs)
        self.cache = (hs, u, al)
        self.alpha = al
        return ctx

    def backward(self, dctx):
        hs, u, al = self.cache
        dal = np.einsum("bh,bth->bt", dctx, hs)
        dhs = al[:, :, None] * dctx[:, None, :]
        de = al * (dal - (dal * al).sum(1, keepdims=True))
        g = {"v": np.einsum("bt,bta->a", de, u)}
        du = de[:, :, None] * self.p["v"][None, None, :]
        dpre = du * (1 - u ** 2)
        g["W"] = np.einsum("bth,bta->ha", hs, dpre); g["b"] = dpre.sum((0, 1))
        dhs += dpre @ self.p["W"].T
        return dhs, g


class Dense:
    def __init__(self, rng, H, O=1):
        self.p = {"W": glorot(rng, H, O, (H, O)), "b": np.zeros(O)}

    def forward(self, h):
        self.h = h
        return h @ self.p["W"] + self.p["b"]

    def backward(self, d):
        return d @ self.p["W"].T, {"W": self.h.T @ d, "b": d.sum(0)}


# ---------------------------------------------------------------- model
class SeqRegressor:
    def __init__(self, kind, F, H=32, C=16, K=3, A=16, seed=0):
        rng = np.random.default_rng(seed)
        self.kind = kind
        layers = []
        f_in = F
        # kind = [cnn_]{lstm|gru}[_att]; e.g. lstm, gru, cnn_lstm, cnn_lstm_att, lstm_att, cnn_gru_att
        conv, att, cell = kind.startswith("cnn_"), kind.endswith("_att"), ("gru" if "gru" in kind else "lstm")
        if conv:
            layers.append(Conv1DCausal(rng, F, C, K)); f_in = C
        layers.append(GRU(rng, f_in, H) if cell == "gru" else LSTM(rng, f_in, H))
        layers.append(AdditiveAttention(rng, H, A) if att else LastStep())
        layers.append(Dense(rng, H, 1))
        self.layers = layers

    def n_params(self):
        return int(sum(v.size for L in self.layers for v in L.p.values()))

    def forward(self, x):
        for L in self.layers:
            x = L.forward(x)
        return x[:, 0]

    def backward(self, dy):
        d = dy[:, None]
        grads = []
        for L in reversed(self.layers):
            d, g = L.backward(d)
            grads.append(g)
        return list(reversed(grads))

    def params(self):
        return [L.p for L in self.layers]

    def state(self):
        return [{k: v.copy() for k, v in L.p.items()} for L in self.layers]

    def load(self, st):
        for L, s in zip(self.layers, st):
            for k in s:
                L.p[k][...] = s[k]

    def predict(self, X, bs=2048):
        return np.concatenate([self.forward(X[i:i + bs]) for i in range(0, len(X), bs)])


class Adam:
    def __init__(self, params, lr=1e-3, b1=0.9, b2=0.999, eps=1e-8, clip=1.0):
        self.params, self.lr, self.b1, self.b2, self.eps, self.clip = params, lr, b1, b2, eps, clip
        self.m = [{k: np.zeros_like(v) for k, v in p.items()} for p in params]
        self.v = [{k: np.zeros_like(v) for k, v in p.items()} for p in params]
        self.t = 0

    def step(self, grads):
        self.t += 1
        # global-norm gradient clipping
        gn = np.sqrt(sum((g[k] ** 2).sum() for g in grads for k in g))
        s = min(1.0, self.clip / (gn + 1e-12))
        for p, g, m, v in zip(self.params, grads, self.m, self.v):
            for k in p:
                gk = g[k] * s
                m[k] = self.b1 * m[k] + (1 - self.b1) * gk
                v[k] = self.b2 * v[k] + (1 - self.b2) * gk ** 2
                mh = m[k] / (1 - self.b1 ** self.t); vh = v[k] / (1 - self.b2 ** self.t)
                p[k] -= self.lr * mh / (np.sqrt(vh) + self.eps)


def train(model, Xtr, ytr, Xva, yva, epochs=60, bs=64, lr=2e-3, patience=10, seed=0, verbose=False):
    rng = np.random.default_rng(seed + 1000)
    opt = Adam(model.params(), lr=lr)
    best, best_state, wait, hist = np.inf, model.state(), 0, []
    n = len(Xtr)
    for ep in range(epochs):
        perm = rng.permutation(n); tl = 0.0
        for s in range(0, n, bs):
            b = perm[s:s + bs]
            yhat = model.forward(Xtr[b])
            err = yhat - ytr[b]
            tl += (err ** 2).sum()
            grads = model.backward(2 * err / len(b))
            opt.step(grads)
        tl /= n
        vl = float(np.mean((model.predict(Xva) - yva) ** 2))
        hist.append((tl, vl))
        if verbose:
            print(ep, round(tl, 5), round(vl, 5))
        if vl < best - 1e-6:
            best, best_state, wait = vl, model.state(), 0
        else:
            wait += 1
            if wait >= patience:
                break
    model.load(best_state)
    return np.array(hist), best
