# -*- coding: utf-8 -*-
"""Diagnose why recomputing path features from dataset.npz differs from the stored
dataset_tab.csv values for some tests (read-only)."""
import io, os, sys
import numpy as np
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
V4 = r"C:\runs\ijf_rev\v4code"
src = io.open(os.path.join(V4, "00_build_dataset.py"), encoding="utf-8-sig").read()
ns = {"np": np}
exec(compile(src[src.index("TH = np.deg2rad"):src.index("FEAT = [")], "00", "exec"), ns)
pf = ns["path_features"]
FEAT = ["amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len", "FS", "SWT", "logFS", "logSWT"]
Z = np.load(os.path.join(V4, "dataset.npz"))
print("X_seq dtype", Z["X_seq"].dtype)
t = pd.read_csv(open(os.path.join(V4, "dataset_tab.csv"), encoding="utf-8"))
X = Z["X_seq"].astype(np.float64)
scale = np.where(t.ctrl.values == "strain", t.SY.values / (t.E.values * 1000.0), t.SY.values)
Xr = X * scale[:, None, None]
re = pd.DataFrame([pf(Xr[i], t.ctrl[i], t.E[i], t.SY[i], t.NU[i]) for i in range(len(t))], columns=FEAT)
for c in FEAT:
    d = np.abs(re[c].values - t[c].values)
    rel = d / np.maximum(np.abs(t[c].values), 1e-12)
    print("%-9s max abs %.3e  max rel %.3e  n(rel>1e-6) %d" % (c, d.max(), rel.max(), int((rel > 1e-6).sum())))
d = np.abs(re.logFS.values - t.logFS.values)
idx = np.argsort(-d)[:8]
print(t.loc[idx, ["file", "ctrl", "material", "FS", "logFS", "SWT"]].assign(FS_re=re.FS.values[idx], logFS_re=re.logFS.values[idx]).to_string())
