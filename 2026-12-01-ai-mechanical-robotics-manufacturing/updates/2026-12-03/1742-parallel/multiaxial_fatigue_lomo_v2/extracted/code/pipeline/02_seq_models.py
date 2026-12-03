# -*- coding: utf-8 -*-
"""Sequence models for the IJF study: honest reproduction + improved nets.

Architectures
  gru      : the dataset paper's two-branch idea done honestly — GRU(32) over
             the 241x2 path + FC branch on properties (their protocol had no
             validation split and checkpointed on the test set)
  cnn      : proper temporal 1-D CNN (their published CNN used kernel_size=1
             over the wrong axis)
  cnnbigru : CNN front-end + BiGRU — the study-1/UAV architecture family
  hybrid   : Ridge on physics features (log FS/SWT backbone) + cnnbigru on the
             residual — physics generalizes, the net corrects

Protocols
  random   : 80/20 test split, 10% of train as validation for early stopping,
             repeated over seeds  (comparable to the published benchmark)
  lomo     : leave-one-material-out (grouped by material name)

Usage:
  python 02_seq_models.py --arch cnn --protocol random --subset strain --seeds 3
Results append to seq_results.csv; LOMO per-material rows to seq_lomo_detail.csv.
"""
import os
import argparse
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

torch.set_num_threads(6)
HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ data
Z = np.load(os.path.join(HERE, "dataset.npz"))
X_seq_all, y_all = Z["X_seq"], Z["y"].astype(np.float64)
with open(os.path.join(HERE, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
    tab = pd.read_csv(fh)
assert len(tab) == len(X_seq_all)
tab["mat"] = tab.material.str.strip()
tab["is_stress"] = (tab.ctrl == "stress").astype(float)
tab["is_hot"] = (tab.temp_C > 100).astype(float)

PROPS = ["E", "TS", "SY", "NU", "is_stress", "is_hot"]
PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]

# ------------------------------------------------------------------ models
class SeqNet(nn.Module):
    def __init__(self, arch, n_props):
        super().__init__()
        self.arch = arch
        if arch == "gru":
            self.rnn = nn.GRU(2, 32, batch_first=True)
            seq_out = 32
        elif arch == "cnn":
            self.conv = nn.Sequential(
                nn.Conv1d(2, 16, 9, padding=4), nn.ReLU(), nn.MaxPool1d(4),
                nn.Conv1d(16, 32, 9, padding=4), nn.ReLU(),
                nn.AdaptiveAvgPool1d(1))
            seq_out = 32
        else:  # cnnbigru (also used by hybrid)
            self.conv = nn.Sequential(
                nn.Conv1d(2, 16, 9, padding=4), nn.ReLU(), nn.MaxPool1d(4))
            self.rnn = nn.GRU(16, 24, batch_first=True, bidirectional=True)
            seq_out = 48
        self.props = nn.Sequential(nn.Linear(n_props, 32), nn.ReLU())
        self.head = nn.Sequential(nn.Linear(seq_out + 32, 64), nn.ReLU(),
                                  nn.Dropout(0.15), nn.Linear(64, 1))

    def forward(self, xs, xp):
        if self.arch == "gru":
            h = self.rnn(xs)[1][-1]
        elif self.arch == "cnn":
            h = self.conv(xs.transpose(1, 2)).squeeze(-1)
        else:
            c = self.conv(xs.transpose(1, 2)).transpose(1, 2)
            hh = self.rnn(c)[1]                      # (2, B, 24)
            h = torch.cat([hh[0], hh[1]], dim=1)
        return self.head(torch.cat([h, self.props(xp)], dim=1)).squeeze(-1)


def fit_seqnet(arch, Xs_tr, Xp_tr, y_tr, Xs_va, Xp_va, y_va, seed,
               max_epochs=300, patience=25, lr=1e-3, batch=32):
    torch.manual_seed(seed); np.random.seed(seed)
    net = SeqNet(arch, Xp_tr.shape[1])
    opt = torch.optim.Adam(net.parameters(), lr=lr, weight_decay=1e-4)
    lossf = nn.MSELoss()
    ts = lambda a: torch.tensor(a, dtype=torch.float32)
    Xs_tr, Xp_tr, y_trT = ts(Xs_tr), ts(Xp_tr), ts(y_tr)
    Xs_va, Xp_va, y_vaT = ts(Xs_va), ts(Xp_va), ts(y_va)
    best, best_state, wait = np.inf, None, 0
    n = len(y_trT)
    for ep in range(max_epochs):
        net.train()
        perm = torch.randperm(n)
        for i in range(0, n, batch):
            j = perm[i:i + batch]
            opt.zero_grad()
            loss = lossf(net(Xs_tr[j], Xp_tr[j]), y_trT[j])
            loss.backward(); opt.step()
        net.eval()
        with torch.no_grad():
            vl = lossf(net(Xs_va, Xp_va), y_vaT).item()
        if vl < best - 1e-4:
            best, wait = vl, 0
            best_state = {k: v.clone() for k, v in net.state_dict().items()}
        else:
            wait += 1
            if wait >= patience:
                break
    if best_state is not None:
        net.load_state_dict(best_state)
    net.eval()
    return net


def predict(net, Xs, Xp, chunk=256):
    out = []
    with torch.no_grad():
        for i in range(0, len(Xs), chunk):
            out.append(net(torch.tensor(Xs[i:i + chunk], dtype=torch.float32),
                           torch.tensor(Xp[i:i + chunk], dtype=torch.float32)).numpy())
    return np.concatenate(out)


def metrics(y, yp):
    return dict(R2=r2_score(y, yp),
                RMSE=float(np.sqrt(mean_squared_error(y, yp))),
                MAE=mean_absolute_error(y, yp),
                within3=float(np.mean(np.abs(y - yp) <= np.log10(3)) * 100))


def run_fold(arch, d, Xs, y, tr, te, seed, ensemble=1):
    """train on tr (with inner val split), predict te. Returns yp_te.

    ensemble > 1: train that many nets (different seeds AND different inner
    val splits) and average their predictions — removes single-seed luck."""
    preds = []
    for k in range(ensemble):
        sk = seed + 101 * k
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

        if arch == "hybrid":
            # clip the physics features of every row to the TRAINING range so a
            # linear backbone never extrapolates on an out-of-range (e.g.
            # zero-amplitude) held-out record; fitted on trr only (no leakage)
            P = d[PHYS].values.astype(float)
            Pc = np.clip(P, P[trr].min(axis=0), P[trr].max(axis=0))
            scf = StandardScaler().fit(Pc[trr])
            ridge = Ridge(alpha=1.0).fit(scf.transform(Pc[trr]), y[trr])
            base = ridge.predict(scf.transform(Pc))
            res = y - base
            net = fit_seqnet("cnnbigru", Xsn[trr], Xp[trr], res[trr],
                             Xsn[va], Xp[va], res[va], sk)
            preds.append(base[te] + predict(net, Xsn[te], Xp[te]))
        else:
            net = fit_seqnet(arch, Xsn[trr], Xp[trr], y[trr],
                             Xsn[va], Xp[va], y[va], sk)
            preds.append(predict(net, Xsn[te], Xp[te]))
    return np.mean(preds, axis=0)


# ------------------------------------------------------------------ main
ap = argparse.ArgumentParser()
ap.add_argument("--arch", required=True,
                choices=["gru", "cnn", "cnnbigru", "hybrid"])
ap.add_argument("--protocol", required=True, choices=["random", "lomo"])
ap.add_argument("--subset", default="strain", choices=["strain", "all"])
ap.add_argument("--seeds", type=int, default=3)
ap.add_argument("--ensemble", type=int, default=1,
                help="nets per fold, predictions averaged (deep ensemble)")
ap.add_argument("--mats", default="",
                help="LOMO only: '|'-separated material names to process "
                     "(parallel chunking); overall row skipped when set")
ap.add_argument("--tag", default="", help="suffix for output files (chunk id)")
ap.add_argument("--threads", type=int, default=6)
args = ap.parse_args()
torch.set_num_threads(args.threads)

sel = np.ones(len(tab), bool) if args.subset == "all" else (tab.ctrl == "strain").values
d = tab[sel].reset_index(drop=True)
Xs, y = X_seq_all[sel], y_all[sel]
ARCH = args.arch + ("-ens%d" % args.ensemble if args.ensemble > 1 else "")

def load_ckpt(path):
    """Checkpoint CSV -> DataFrame, tolerating a power-cut-torn tail; None when
    unreadable. Rows whose yp does not parse as a number are dropped so a torn
    block re-runs instead of poisoning the merge (old pandas: error_bad_lines)."""
    err = None
    for kw in ({}, dict(error_bad_lines=False, warn_bad_lines=True)):
        try:
            df = pd.read_csv(open(path, "r", encoding="utf-8"), **kw)
            df["yp"] = pd.to_numeric(df.yp, errors="coerce")
            return df[df.yp.notna()]
        except Exception as e:
            err = e
    print("checkpoint unreadable (%s)" % err, flush=True)
    return None

rows = []
if args.protocol == "random":
    # resumable: seeds already present in the per-test prediction file are
    # skipped -- but only seeds with their full held-out row count (a power cut
    # can leave a torn, partially written block that must re-run)
    rp = os.path.join(HERE, "rand_pred_%s_%s.csv" % (ARCH, args.subset))
    done_seeds = set()
    if os.path.exists(rp) and os.path.getsize(rp) > 0:
        prev = load_ckpt(rp)
        if prev is None:
            os.replace(rp, rp + ".corrupt")
        else:
            nte_exp = len(d) - int(0.8 * len(d))
            cnt = prev.seed.value_counts()
            done_seeds = set(int(s) for s in cnt.index if cnt[s] >= nte_exp)
            if len(done_seeds) < prev.seed.nunique():
                prev = prev[prev.seed.isin(done_seeds)]
                prev.to_csv(open(rp, "w", encoding="utf-8", newline=""), index=False)
        print("checkpoint: seeds already done:", sorted(done_seeds), flush=True)
    for seed in range(args.seeds):
        if seed in done_seeds:
            continue
        rng = np.random.RandomState(seed)
        idx = rng.permutation(len(d))
        ntr = int(0.8 * len(d))
        tr = np.zeros(len(d), bool); tr[idx[:ntr]] = True
        te = ~tr
        yp = run_fold(args.arch, d, Xs, y, tr, te, seed, args.ensemble)
        m = metrics(y[te], yp)
        rows.append(dict(arch=ARCH, protocol="random", subset=args.subset,
                         seed=seed, **m))
        print(rows[-1], flush=True)
        # per-test predictions of the held-out 20% (so downstream can score
        # the audited evaluation set and the as-released set separately)
        ppath = os.path.join(HERE, "rand_pred_%s_%s.csv" % (ARCH, args.subset))
        nte = int(te.sum())   # old pandas cannot broadcast a scalar in a dict
        pd.DataFrame(dict(seed=[seed] * nte, file=list(d.file[te].values),
                          mat=list(d.mat[te].values), y=list(y[te]), yp=list(yp))).to_csv(
            open(ppath, "a", encoding="utf-8", newline=""), index=False,
            header=not (os.path.exists(ppath) and os.path.getsize(ppath) > 0))
else:
    mats = list(d.mat.unique())
    if args.mats:
        want = set(args.mats.split("|"))
        mats = [m for m in mats if m in want]
        missing = want - set(mats)
        if missing:
            print("WARNING: unknown materials skipped:", missing, flush=True)
    yp_all = np.full(len(d), np.nan)
    dpath = os.path.join(HERE, "seq_lomo_detail%s.csv" % args.tag)
    ppath = os.path.join(HERE, "lomo_pred_%s_%s%s.csv" % (ARCH, args.subset, args.tag))
    # resumable / power-cut safe: predictions are appended per material, and on
    # restart the materials already in the prediction file are skipped
    done_mats = set()
    if os.path.exists(ppath) and os.path.getsize(ppath) > 0:
        prev = load_ckpt(ppath)
        if prev is None:
            os.replace(ppath, ppath + ".corrupt")
        else:
            # a material is done only when ALL its test rows are present; a
            # torn block (power cut mid-append) is dropped so it re-runs and
            # no partial block can reach the merge
            nexp = d.mat.value_counts()
            cnt = prev.mat.value_counts()
            done_mats = set(m for m in cnt.index if m in nexp.index and cnt[m] >= nexp[m])
            if len(done_mats) < prev.mat.nunique():
                prev = prev[prev.mat.isin(done_mats)]
                prev.to_csv(open(ppath, "w", encoding="utf-8", newline=""), index=False)
            prev = prev[prev.mat.isin(mats)]
            pos = {f: i for i, f in enumerate(d.file)}
            for f, v in zip(prev.file, prev.yp):
                if f in pos:
                    yp_all[pos[f]] = v
        print("checkpoint: %d materials already done, skipping them" % len(done_mats), flush=True)
    def append_csv(path, df):
        hdr = not (os.path.exists(path) and os.path.getsize(path) > 0)
        df.to_csv(open(path, "a", encoding="utf-8", newline=""), index=False, header=hdr)
    for mat in mats:
        if mat in done_mats:
            continue
        te = (d.mat == mat).values
        yp = run_fold(args.arch, d, Xs, y, ~te, te, seed=0,
                      ensemble=args.ensemble)
        yp_all[te] = yp
        dm = metrics(y[te], yp)
        print("LOMO", mat, {k: round(v, 3) for k, v in dm.items()}, flush=True)
        n = int(te.sum())
        append_csv(ppath, pd.DataFrame(dict(file=list(d.file[te]), mat=[mat] * n,
                                            y=list(y[te]), yp=list(yp))))
        append_csv(dpath, pd.DataFrame([dict(arch=ARCH, subset=args.subset, material=mat,
                                             n=n, **dm)]))
    if not args.mats:                      # overall row only for a full run
        m = metrics(y, yp_all)
        rows.append(dict(arch=ARCH, protocol="lomo", subset=args.subset,
                         seed=0, **m))
        print("LOMO overall:", rows[-1], flush=True)

# results file: per-tag when a tag is given, so parallel jobs never append to
# the same file concurrently (the driver concatenates seq_results_*.csv)
rpath = os.path.join(HERE, "seq_results%s.csv" % (args.tag if args.protocol == "random" else ""))
if rows:   # a chunked LOMO job has no overall row; the old unconditional write
           # left a blank header line that crashed the driver's assembly step
    new = os.path.exists(rpath) and os.path.getsize(rpath) > 0
    pd.DataFrame(rows).to_csv(open(rpath, "a", encoding="utf-8", newline=""),
                              index=False, header=not new)
print("done.")

