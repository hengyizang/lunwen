# -*- coding: utf-8 -*-
"""Shared core of the v5 revision runs (IJF study2).

One network = one job. `train_member` reproduces one ensemble member of
02_seq_models.py `run_fold` exactly (same split, scalers, Ridge backbone, seeding
and training rule); the v4 ensemble prediction is the mean of members 0..2 with
seeds seed + 101*k. With device='cpu' and one thread this is bit-identical to v4
(gate G1). With device='cuda' the same procedure runs on the GPU, but it is a
fresh seed realisation, not a replay: dropout then draws from the CUDA generator,
so the CPU generator that orders the batches advances differently from epoch 2 on,
and cuDNN arithmetic differs anyway. Comparisons are therefore always made
between runs on the same device (both E1 arms on the GPU; gate G3 checks that the
environment change moves the ensembles only within seed noise).

Everything written here is atomic (tmp + fsync + os.replace): a power cut leaves
either the old file or the new one, never a torn file. A job counts as done only
when its JSON marker parses; the marker is written after the prediction CSV.

Runs under Python 3.7 / pandas 0.24 / torch 1.13 (v4 environment, gate G1) and
Python 3.12 / pandas 3 / torch 2.6+cu124 (GPU lane).
"""
import json
import os
import time

import numpy as np
import pandas as pd

ROOT = os.environ.get("IJF_ROOT", r"C:\runs\ijf_rev")        # tests point this elsewhere
DATA = os.environ.get("IJF_DATA", r"C:\runs\ijf_rev\data")   # read-only inputs
OUT = os.path.join(ROOT, "out", "jobs")

PROPS = ["E", "TS", "SY", "NU", "is_stress", "is_hot"]
PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]

# hyperparameter configurations; "v4" is the published setting (Table 2)
HP = {
    "v4": dict(lr=1e-3, width=1, dropout=0.15),
}
for _lr in (1e-3, 3e-4):
    for _w in (1, 2):
        for _dp in (0.15, 0.30):
            HP["lr%g_w%d_dp%g" % (_lr, _w, _dp)] = dict(lr=_lr, width=_w, dropout=_dp)
HP_GRID = [k for k in HP if k != "v4"]          # 8 configs; lr0.001_w1_dp0.15 == v4
# E10 (added 2026-11-03 21:45, user-approved): the v4 setting trained for 3000 epochs
# with no early stopping; the checkpoint is still the best validation epoch under the
# v4 rule (improvement > 1e-4), so with the same seed the run follows the v4 run's
# trajectory and only continues past its stopping epoch. Defined AFTER HP_GRID on
# purpose: it must never enter the tuning grid (make_jobs / select_hp).
HP["v4_long"] = dict(lr=1e-3, width=1, dropout=0.15, max_epochs=3000, patience=None)


# ------------------------------------------------------------------ atomic I/O
def atomic_write_bytes(path, data):
    tmp = "%s.%d.tmp" % (path, os.getpid())
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    for i in range(20):                       # a reader may hold the target briefly
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.2 * (i + 1))
    os.replace(tmp, path)


def atomic_write_text(path, text):
    atomic_write_bytes(path, text.encode("utf-8"))


def atomic_write_json(path, obj):
    atomic_write_text(path, json.dumps(obj, indent=1, default=str))


def read_json(path):
    """parsed JSON, or None when missing or unreadable (torn = not done)"""
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return None


def df_to_csv_text(df):
    # repr-exact floats so a round trip through the CSV is lossless
    return df.to_csv(index=False, float_format="%.17g")


# ------------------------------------------------------------------ data
_CACHE = {}


def load_variant(variant):
    """(tab, X_seq, y) of a dataset variant in data/<variant>/; cached"""
    if variant in _CACHE:
        return _CACHE[variant]
    d = os.path.join(DATA, variant)
    Z = np.load(os.path.join(d, "dataset.npz"))
    X, y = Z["X_seq"], Z["y"].astype(np.float64)
    with open(os.path.join(d, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
        tab = pd.read_csv(fh)
    assert len(tab) == len(X) == len(y), variant
    tab["mat"] = tab.material.str.strip()
    tab["is_stress"] = (tab.ctrl == "stress").astype(float)
    tab["is_hot"] = (tab.temp_C > 100).astype(float)
    _CACHE[variant] = (tab, X, y)
    return _CACHE[variant]


def subset(variant, sub):
    tab, X, y = load_variant(variant)
    sel = np.ones(len(tab), bool) if sub == "all" else (tab.ctrl == "strain").values
    return tab[sel].reset_index(drop=True), X[sel], y[sel]


# ------------------------------------------------------------------ model
def build_net(arch, n_props, width=1, dropout=0.15):
    import torch.nn as nn

    class SeqNet(nn.Module):
        def __init__(self):
            super().__init__()
            self.arch = arch
            w = int(width)
            if arch == "gru":
                self.rnn = nn.GRU(2, 32 * w, batch_first=True)
                seq_out = 32 * w
            elif arch == "cnn":
                self.conv = nn.Sequential(
                    nn.Conv1d(2, 16 * w, 9, padding=4), nn.ReLU(), nn.MaxPool1d(4),
                    nn.Conv1d(16 * w, 32 * w, 9, padding=4), nn.ReLU(),
                    nn.AdaptiveAvgPool1d(1))
                seq_out = 32 * w
            else:  # cnnbigru (also the hybrid's residual net)
                self.conv = nn.Sequential(
                    nn.Conv1d(2, 16 * w, 9, padding=4), nn.ReLU(), nn.MaxPool1d(4))
                self.rnn = nn.GRU(16 * w, 24 * w, batch_first=True, bidirectional=True)
                seq_out = 48 * w
            self.props = nn.Sequential(nn.Linear(n_props, 32 * w), nn.ReLU())
            self.head = nn.Sequential(nn.Linear(seq_out + 32 * w, 64 * w), nn.ReLU(),
                                      nn.Dropout(dropout), nn.Linear(64 * w, 1))

        def forward(self, xs, xp):
            import torch
            if self.arch == "gru":
                h = self.rnn(xs)[1][-1]
            elif self.arch == "cnn":
                h = self.conv(xs.transpose(1, 2)).squeeze(-1)
            else:
                c = self.conv(xs.transpose(1, 2)).transpose(1, 2)
                hh = self.rnn(c)[1]
                h = torch.cat([hh[0], hh[1]], dim=1)
            return self.head(torch.cat([h, self.props(xp)], dim=1)).squeeze(-1)

    return SeqNet()


def setup_torch(device, threads=1):
    if device == "cuda":
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
    import torch
    torch.set_num_threads(threads)
    if device == "cuda":
        torch.backends.cudnn.benchmark = False
        torch.backends.cudnn.deterministic = True
        torch.use_deterministic_algorithms(True, warn_only=True)
    return torch


def fit_seqnet(torch, device, arch, Xs_tr, Xp_tr, y_tr, Xs_va, Xp_va, y_va, seed,
               lr=1e-3, width=1, dropout=0.15, max_epochs=300, patience=25, batch=32):
    """02_seq_models.fit_seqnet with a device and the hyperparameters exposed.
    Initial weights and the batch order come from the CPU generator in both
    cases; only dropout masks use the device generator."""
    import torch.nn as nn
    torch.manual_seed(seed)
    np.random.seed(seed)
    net = build_net(arch, Xp_tr.shape[1], width, dropout)
    dev = torch.device(device)
    if device != "cpu":
        net = net.to(dev)
    opt = torch.optim.Adam(net.parameters(), lr=lr, weight_decay=1e-4)
    lossf = nn.MSELoss()
    ts = lambda a: torch.tensor(a, dtype=torch.float32, device=dev)
    Xs_tr, Xp_tr, y_trT = ts(Xs_tr), ts(Xp_tr), ts(y_tr)
    Xs_va, Xp_va, y_vaT = ts(Xs_va), ts(Xp_va), ts(y_va)
    best, best_state, wait = np.inf, None, 0
    n = len(y_trT)
    ep_run, best_ep = 0, 0
    for ep in range(max_epochs):
        net.train()
        perm = torch.randperm(n)
        if device != "cpu":
            perm = perm.to(dev)
        for i in range(0, n, batch):
            j = perm[i:i + batch]
            opt.zero_grad()
            loss = lossf(net(Xs_tr[j], Xp_tr[j]), y_trT[j])
            loss.backward()
            opt.step()
        net.eval()
        with torch.no_grad():
            vl = lossf(net(Xs_va, Xp_va), y_vaT).item()
        ep_run = ep + 1
        if vl < best - 1e-4:
            best, wait, best_ep = vl, 0, ep + 1
            best_state = {k: v.clone() for k, v in net.state_dict().items()}
        else:
            wait += 1
            if patience is not None and wait >= patience:     # None = no early stopping (E10)
                break
    if best_state is not None:
        net.load_state_dict(best_state)
    net.eval()
    return net, dict(epochs=ep_run, best_epoch=best_ep, best_val=float(best))


def predict(torch, device, net, Xs, Xp, chunk=256):
    dev = torch.device(device)
    out = []
    with torch.no_grad():
        for i in range(0, len(Xs), chunk):
            out.append(net(torch.tensor(Xs[i:i + chunk], dtype=torch.float32, device=dev),
                           torch.tensor(Xp[i:i + chunk], dtype=torch.float32, device=dev)).cpu().numpy())
    return np.concatenate(out)


def train_member(torch, device, arch, d, Xs, y, tr, te, sk, hp="v4"):
    """One member of 02_seq_models.run_fold (seed sk = seed + 101*k).
    tr/te: boolean masks over d. Returns (yp_te float64 array, info dict)."""
    from sklearn.linear_model import Ridge
    from sklearn.preprocessing import StandardScaler
    cfg = HP[hp]
    rng = np.random.RandomState(sk)
    itr = np.where(tr)[0]
    rng.shuffle(itr)
    nva = max(int(0.1 * len(itr)), 8)
    va, trr = itr[:nva], itr[nva:]
    scp = StandardScaler().fit(d[PROPS].values[trr])
    Xp = scp.transform(d[PROPS].values)
    mu = Xs[trr].mean(axis=(0, 1), keepdims=True)
    sd = Xs[trr].std(axis=(0, 1), keepdims=True) + 1e-8
    Xsn = (Xs - mu) / sd
    t0 = time.time()
    if arch == "hybrid":
        P = d[PHYS].values.astype(float)
        Pc = np.clip(P, P[trr].min(axis=0), P[trr].max(axis=0))
        scf = StandardScaler().fit(Pc[trr])
        ridge = Ridge(alpha=1.0).fit(scf.transform(Pc[trr]), y[trr])
        base = ridge.predict(scf.transform(Pc))
        res = y - base
        net, info = fit_seqnet(torch, device, "cnnbigru", Xsn[trr], Xp[trr], res[trr],
                               Xsn[va], Xp[va], res[va], sk, **cfg)
        yp = base[te] + predict(torch, device, net, Xsn[te], Xp[te])
    else:
        net, info = fit_seqnet(torch, device, arch, Xsn[trr], Xp[trr], y[trr],
                               Xsn[va], Xp[va], y[va], sk, **cfg)
        yp = predict(torch, device, net, Xsn[te], Xp[te])
    info["train_s"] = round(time.time() - t0, 2)
    info["n_train"], info["n_val"], info["n_te"] = int(len(trr)), int(len(va)), int(te.sum())
    return np.asarray(yp, dtype=np.float64), info


# ------------------------------------------------------------------ job records
def job_paths(job_id):
    return os.path.join(OUT, job_id + ".csv"), os.path.join(OUT, job_id + ".json")


def job_done(job_id):
    m = read_json(job_paths(job_id)[1])
    return bool(m) and m.get("status") == "ok"


def write_job(job_id, pred_df, meta):
    csv_p, json_p = job_paths(job_id)
    atomic_write_text(csv_p, df_to_csv_text(pred_df))
    meta = dict(meta)
    meta["status"] = "ok"
    meta["n_rows"] = int(len(pred_df))
    meta["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    atomic_write_json(json_p, meta)          # marker last


def read_job(job_id):
    csv_p, _ = job_paths(job_id)
    with open(csv_p, "r", encoding="utf-8") as fh:
        return pd.read_csv(fh, float_precision="round_trip")   # default parser misrounds by 1 ulp
