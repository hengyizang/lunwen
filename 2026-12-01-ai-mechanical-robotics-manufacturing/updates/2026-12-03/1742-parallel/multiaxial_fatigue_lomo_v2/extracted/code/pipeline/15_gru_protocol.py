# -*- coding: utf-8 -*-
"""Does test-set checkpoint selection account for the published GRU score?

The manuscript reports the GRU at R2 = 0.703 under validation-based model
selection against a published 0.915, and currently states that the difference
"cannot be attributed uniquely to this factor". This script tests that factor
directly, on the same strain-controlled random 80/20 split.

  A  validation-selected  train on 90% of the train split, early-stop (patience
                          25) on the held-out 10%            -> the paper's protocol
  B  test-selected        train on the FULL train split, keep the epoch with the
                          lowest TEST loss, no early stopping -> the published
                          protocol, per the 02_seq_models.py docstring:
                          "no validation split and checkpointed on the test set"

Only the checkpoint rule and the train/val partition differ; architecture,
optimiser, batch size, epoch budget and seeding are identical because the model
code is taken from 02_seq_models.py itself rather than copied.

Writes gru_protocol.csv.  Run:  python 15_gru_protocol.py [--seeds 3]
"""
import argparse, io, os, sys

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_squared_error

if sys.version_info[0] == 3:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))

# --- load the pipeline's own data + architecture (everything before argparse)
SRC = os.path.join(HERE, "02_seq_models.py")
src = io.open(SRC, encoding="utf-8-sig").read()   # the file carries a BOM
cut = src.index("ap = argparse.ArgumentParser()")
M = {"__name__": "_seqmod", "__file__": SRC}
exec(compile(src[:cut], SRC, "exec"), M)

SeqNet, PROPS, tab = M["SeqNet"], M["PROPS"], M["tab"]
X_seq_all, y_all = M["X_seq_all"], M["y_all"]

ap = argparse.ArgumentParser()
ap.add_argument("--seeds", type=int, default=3)
ap.add_argument("--epochs", type=int, default=300)
args = ap.parse_args()

sel = (tab.ctrl == "strain").values
d = tab[sel].reset_index(drop=True)
Xs = X_seq_all[sel]
y = y_all[sel]
print("strain-controlled subset: %d tests" % len(d), flush=True)


def fit_monitor(Xs_tr, Xp_tr, y_tr, Xs_mon, Xp_mon, y_mon, seed,
                max_epochs, patience):
    """Mirror of fit_seqnet, but the monitor set is explicit and patience may be
    None (run the full budget, keep the best monitored epoch)."""
    torch.manual_seed(seed); np.random.seed(seed)
    net = SeqNet("gru", Xp_tr.shape[1])
    opt = torch.optim.Adam(net.parameters(), lr=1e-3, weight_decay=1e-4)
    lossf = nn.MSELoss()
    ts = lambda a: torch.tensor(a, dtype=torch.float32)
    Xs_tr, Xp_tr, y_trT = ts(Xs_tr), ts(Xp_tr), ts(y_tr)
    Xs_mo, Xp_mo, y_moT = ts(Xs_mon), ts(Xp_mon), ts(y_mon)
    best, best_state, wait = np.inf, None, 0
    n = len(y_trT)
    for ep in range(max_epochs):
        net.train()
        perm = torch.randperm(n)
        for i in range(0, n, 32):
            j = perm[i:i + 32]
            opt.zero_grad()
            loss = lossf(net(Xs_tr[j], Xp_tr[j]), y_trT[j])
            loss.backward(); opt.step()
        net.eval()
        with torch.no_grad():
            ml = lossf(net(Xs_mo, Xp_mo), y_moT).item()
        if ml < best - 1e-4:
            best, wait = ml, 0
            best_state = {k: v.clone() for k, v in net.state_dict().items()}
        else:
            wait += 1
            if patience is not None and wait >= patience:
                break
    if best_state is not None:
        net.load_state_dict(best_state)
    net.eval()
    return net


def scale(trr):
    scp = StandardScaler().fit(d[PROPS].values[trr])
    Xp = scp.transform(d[PROPS].values)
    mu = Xs[trr].mean(axis=(0, 1), keepdims=True)
    sd = Xs[trr].std(axis=(0, 1), keepdims=True) + 1e-8
    return (Xs - mu) / sd, Xp


rows = []
for seed in range(args.seeds):
    rng = np.random.RandomState(seed)
    idx = rng.permutation(len(d))
    ntr = int(0.8 * len(d))
    tr = np.zeros(len(d), bool); tr[idx[:ntr]] = True
    te = ~tr

    # ---- A: validation-selected (the paper's protocol, matches run_fold)
    rs = np.random.RandomState(seed)
    itr = np.where(tr)[0]
    rs.shuffle(itr)
    nva = max(int(0.1 * len(itr)), 8)
    va, trr = itr[:nva], itr[nva:]
    Xsn, Xp = scale(trr)
    netA = fit_monitor(Xsn[trr], Xp[trr], y[trr], Xsn[va], Xp[va], y[va],
                       seed, args.epochs, 25)
    ypA = M["predict"](netA, Xsn[te], Xp[te])

    # ---- B: test-selected (the published protocol), full train split
    trf = np.where(tr)[0]
    Xsn2, Xp2 = scale(trf)
    netB = fit_monitor(Xsn2[trf], Xp2[trf], y[trf], Xsn2[te], Xp2[te], y[te],
                       seed, args.epochs, None)
    ypB = M["predict"](netB, Xsn2[te], Xp2[te])

    r = dict(seed=seed,
             R2_validation_selected=round(float(r2_score(y[te], ypA)), 4),
             RMSE_validation_selected=round(float(np.sqrt(mean_squared_error(y[te], ypA))), 4),
             R2_test_selected=round(float(r2_score(y[te], ypB)), 4),
             RMSE_test_selected=round(float(np.sqrt(mean_squared_error(y[te], ypB))), 4),
             n_test=int(te.sum()))
    rows.append(r)
    print(r, flush=True)

df = pd.DataFrame(rows)
df.to_csv(open(os.path.join(HERE, "gru_protocol.csv"), "w", encoding="utf-8",
               newline=""), index=False)

a, b = df.R2_validation_selected, df.R2_test_selected
print("\n" + "=" * 68)
print("GRU, strain-controlled random 80/20, %d seeds" % len(df))
print("  validation-selected : %.3f +/- %.3f   (manuscript reports 0.703)"
      % (a.mean(), a.std(ddof=1) if len(a) > 1 else 0))
print("  test-selected       : %.3f +/- %.3f   (published value is 0.915)"
      % (b.mean(), b.std(ddof=1) if len(b) > 1 else 0))
print("  gap explained by checkpoint rule: %.3f" % (b.mean() - a.mean()))
print("=" * 68)
