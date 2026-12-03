# -*- coding: utf-8 -*-
"""E7 (R3.5): decompose the GRU gap (published R2 0.915 vs our 0.703).

The authors' GRU+FCNN.ipynb (PyTorch) is reproduced cell for cell in
`authors_model` / `run_config` below, then its protocol is moved towards ours one
factor at a time (forward path S0..S6) and ours towards theirs (reverse path R1..R5).
The only adapters to the released data: the summary table is the released CSV (they
read an .xls) with numbers parsed as in 00_build_dataset.py, and file names are
resolved by 00_build_dataset.py's resolver (the released names contain typos; their
loop skipped missing files, which would misalign inputs and labels).

Factors (True = authors' choice):
  ckpt_test   checkpoint = epoch with the lowest TEST loss (else 10% validation split)
  long        3000 epochs, no early stopping (else max 300, patience 25)
  scaler_all  property scaler fitted on all rows incl. test (else training rows)
  split42     sklearn train_test_split(random_state=42) (else our RandomState(seed) split)
  raw_inputs  raw loading paths, unnormalised (else physics-normalised + standardised)
  arch_auth   their model/optimiser: GRU(5) full-sequence flatten + DNN 200/100/100,
              AdamW 1e-3, batch 20, 4 raw properties (else our two-branch GRU(32),
              Adam 1e-3 wd 1e-4, batch 32, 6-element property vector)
"""
import math
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

AUTH = dict(ckpt_test=True, long=True, scaler_all=True, split42=True, raw_inputs=True, arch_auth=True)
OURS = {k: False for k in AUTH}


def _flags(**kw):
    f = dict(AUTH)
    f.update(kw)
    return f


# forward path: authors -> ours (cumulative); reverse path: ours -> authors
STEPS = {
    "S0_authors": dict(AUTH),
    "S1_val_ckpt": _flags(ckpt_test=False),
    "S2_short_es": _flags(ckpt_test=False, long=False),
    "S3_scaler_train": _flags(ckpt_test=False, long=False, scaler_all=False),
    "S4_our_splits": _flags(ckpt_test=False, long=False, scaler_all=False, split42=False),
    "S5_norm_inputs": _flags(ckpt_test=False, long=False, scaler_all=False, split42=False, raw_inputs=False),
    "S6_ours": dict(OURS),
    "R1_test_ckpt": dict(OURS, ckpt_test=True),
    "R2_long": dict(OURS, ckpt_test=True, long=True),
    "R3_arch_auth": dict(OURS, ckpt_test=True, long=True, arch_auth=True),
    "R4_raw_inputs": dict(OURS, ckpt_test=True, long=True, arch_auth=True, raw_inputs=True),
    "R5_scaler_all": dict(OURS, ckpt_test=True, long=True, arch_auth=True, raw_inputs=True, scaler_all=True),
    # added 2026-11-03 21:30 after the first E7 read: S1 vs S2 showed that training length
    # (not test-set checkpointing) carries most of the authors' gain; the reverse path adds
    # 'long' only after 'ckpt_test', so this isolates long training on OUR model without
    # any test information (validation-split checkpoint, 3000 epochs, no early stopping)
    "X1_ours_long": dict(OURS, long=True),
}


def seeds_for(step):
    f = STEPS[step]
    if f["split42"]:
        return [0, 1, 2, 3, 4] if step == "S0_authors" else [0, 1, 2]     # torch seeds, one split
    return [0, 1, 2]                                                      # split seed = torch seed (ours)


_DATA = {}


def data():
    """strain subset in the v4 row order: raw paths (float64), summary properties, labels"""
    if "d" in _DATA:
        return _DATA["d"]
    tab, Xs, y = C.subset("released", "strain")
    raw = np.load(os.path.join(C.DATA, "raw", "X_raw.npy"))
    with open(os.path.join(C.DATA, "raw", "files.csv"), "r", encoding="utf-8") as fh:
        files = pd.read_csv(fh).file.tolist()
    tab_all, _, _ = C.load_variant("released")
    assert files == tab_all.file.tolist()
    sel = (tab_all.ctrl == "strain").values
    X_raw = raw[sel]
    _DATA["d"] = (tab, Xs, X_raw, y)
    return _DATA["d"]


def authors_model(torch, dim_num, seq_len):
    import torch.nn as nn
    import torch.nn.functional as F

    class DNNModel(nn.Module):                  # cell 43 (unused layers kept for identical init order)
        def __init__(self):
            super().__init__()
            self.nor = nn.BatchNorm1d(dim_num)
            self.lin1 = nn.Linear(dim_num, 200)
            self.lin2 = nn.Linear(200, 100)
            self.lin3 = nn.Linear(100, 100)
            self.out = nn.Linear(10, 1)
            self.flatten = nn.Flatten()

        def forward(self, x):
            x = F.relu(self.lin1(x))
            x = F.relu(self.lin2(x))
            return F.relu(self.lin3(x))

    class GRUModel(nn.Module):                  # cell 45
        def __init__(self):
            super().__init__()
            self.nor = nn.BatchNorm1d(dim_num)
            self.gru = nn.GRU(input_size=2, hidden_size=5, batch_first=True)
            self.flatten = nn.Flatten()
            self.lin1 = nn.Linear(5 * seq_len, 100)

        def forward(self, x):
            x, _ = self.gru(x)
            return self.lin1(self.flatten(x))

    class BigModel(nn.Module):                  # cell 47 (attention layer built but unused)
        def __init__(self):
            super().__init__()
            self.strct_block = DNNModel()
            self.gru_block = GRUModel()
            self.flatten = nn.Flatten()
            self.att = nn.TransformerEncoderLayer(100, 2)
            self.lin1 = nn.Linear(200, 100)
            self.lin2 = nn.Linear(100, 100)
            self.out = nn.Linear(100, 1)

        def forward(self, b_x, b_x_csv):
            x = torch.stack((self.strct_block(b_x), self.gru_block(b_x_csv)), dim=1)
            x = self.flatten(x)
            x = F.relu(self.lin1(x))
            x = F.relu(self.lin2(x))
            return self.out(x).squeeze(-1)

    return BigModel()


def run_config(torch, device, step, seed):
    """returns (pred DataFrame for the test rows, info dict)"""
    import torch.nn as nn
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.impute import SimpleImputer
    f = STEPS[step]
    tab, Xs, X_raw, y = data()
    n = len(tab)
    idx = np.arange(n)
    if f["split42"]:
        tr_idx, te_idx = train_test_split(idx, test_size=0.2, random_state=42)
    else:
        perm = np.random.RandomState(seed).permutation(n)
        ntr = int(0.8 * n)
        tr_idx, te_idx = perm[:ntr], perm[ntr:]
    # validation split (only used when the checkpoint is not taken on the test set)
    rng = np.random.RandomState(seed)
    tr_shuf = np.sort(tr_idx)          # 02_seq_models: itr = np.where(tr)[0] (sorted), then shuffled
    rng.shuffle(tr_shuf)
    nva = max(int(0.1 * len(tr_shuf)), 8)
    va_idx, fit_idx = (tr_shuf[:nva], tr_shuf[nva:]) if not f["ckpt_test"] else (np.array([], int), tr_idx)

    # properties
    if f["arch_auth"]:
        P = tab[["E", "TS", "SY", "NU"]].values.astype(float)      # their num_cols
        imp_rows = idx if f["scaler_all"] else fit_idx
        imp = SimpleImputer(strategy="median").fit(P[imp_rows])
        P = imp.transform(P)
    else:
        P = tab[C.PROPS].values.astype(float)
    sc_rows = idx if f["scaler_all"] else fit_idx
    Pn = StandardScaler().fit(P[sc_rows]).transform(P)
    # sequences
    if f["raw_inputs"]:
        S = X_raw.astype(np.float64)
    else:
        mu = Xs[fit_idx].mean(axis=(0, 1), keepdims=True)
        sd = Xs[fit_idx].std(axis=(0, 1), keepdims=True) + 1e-8
        S = (Xs - mu) / sd

    torch.manual_seed(seed)
    np.random.seed(seed)
    dev = torch.device(device)
    if f["arch_auth"]:
        net = authors_model(torch, Pn.shape[1], S.shape[1]).to(dev)
        opt = torch.optim.AdamW(net.parameters(), lr=1e-3)
        batch = 20
    else:
        net = C.build_net("gru", Pn.shape[1]).to(dev)
        opt = torch.optim.Adam(net.parameters(), lr=1e-3, weight_decay=1e-4)
        batch = 32
    lossf = nn.MSELoss()
    T = lambda a: torch.tensor(a, dtype=torch.float32, device=dev)
    S_t, P_t, y_t = T(S), T(Pn), T(y)
    fit_t = torch.tensor(fit_idx, dtype=torch.long)
    sel_idx = te_idx if f["ckpt_test"] else va_idx
    max_ep, patience = (3000, None) if f["long"] else (300, 25)
    if os.environ.get("E7_EPOCH_CAP"):                # smoke tests only
        max_ep = min(max_ep, int(os.environ["E7_EPOCH_CAP"]))

    def fwd(ix):
        ix_d = ix.to(dev) if hasattr(ix, "to") else torch.tensor(ix, dtype=torch.long, device=dev)
        return net(P_t[ix_d], S_t[ix_d]) if f["arch_auth"] else net(S_t[ix_d], P_t[ix_d])

    def sel_loss():
        # authors: mean over batches of 20 of the batch MSE (cell 40 test()); ours: MSE
        net.eval()
        with torch.no_grad():
            if f["arch_auth"]:
                ls = [lossf(fwd(sel_idx[i:i + 20]), y_t[torch.tensor(sel_idx[i:i + 20], device=dev)]).item()
                      for i in range(0, len(sel_idx), 20)]
                return float(np.mean(ls))
            return lossf(fwd(sel_idx), y_t[torch.tensor(sel_idx, device=dev)]).item()

    best, best_state, wait, ep_run, best_ep = math.inf, None, 0, 0, 0
    nfit = len(fit_idx)
    for ep in range(max_ep):
        net.train()
        perm = torch.randperm(nfit)
        for i in range(0, nfit, batch):
            j = fit_t[perm[i:i + batch]]
            opt.zero_grad()
            loss = lossf(fwd(j), y_t[j.to(dev)])
            loss.backward()
            opt.step()
        vl = sel_loss()
        ep_run = ep + 1
        improved = vl < best if f["ckpt_test"] or f["long"] else vl < best - 1e-4
        if improved:
            best, best_ep, wait = vl, ep + 1, 0
            best_state = {k: v.clone() for k, v in net.state_dict().items()}
        else:
            wait += 1
            if patience is not None and wait >= patience:
                break
    net.load_state_dict(best_state)
    net.eval()
    with torch.no_grad():
        yp = fwd(te_idx).cpu().numpy().astype(np.float64)
    yt = y[te_idx]
    r2 = 1.0 - np.sum((yt - yp) ** 2) / np.sum((yt - yt.mean()) ** 2)
    pred = pd.DataFrame(dict(file=list(tab.file.values[te_idx]), mat=list(tab.mat.values[te_idx]),
                             y=list(yt), yp=list(yp)))
    info = dict(step=step, factors=f, seed=seed, epochs=ep_run, best_epoch=best_ep, best_sel_loss=best,
                R2=float(r2), n_train=int(len(fit_idx)), n_val=int(len(va_idx)), n_test=int(len(te_idx)))
    return pred, info


def jobs():
    out = []
    for step in STEPS:
        for s in seeds_for(step):
            out.append(dict(id="e7.%s.s%d" % (step, s), kind="e7", step=step, seed=s, variant="released",
                            deps=[]))
    return out
