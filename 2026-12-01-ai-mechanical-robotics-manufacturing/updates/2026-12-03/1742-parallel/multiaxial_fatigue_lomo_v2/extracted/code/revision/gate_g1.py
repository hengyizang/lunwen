# -*- coding: utf-8 -*-
"""Gate G1 - port fidelity. In the v4 environment, on the CPU with one thread,
v5common.train_member must reproduce the v4 predictions BIT-IDENTICALLY:
  - hybrid: mean of members 0..2 vs lomo_pred_hybrid-ens3_all.csv
  - cnnbigru: member 0 vs lomo_pred_cnnbigru_all.csv (v4 single-seed run)
for one held-out material. Writes out/gates/G1.json; exit 1 on any difference.
Run:  python gate_g1.py [material_index]
"""
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
torch = C.setup_torch("cpu", 1)
mi = int(sys.argv[1]) if len(sys.argv) > 1 else 0
V4 = os.path.join(C.ROOT, "v4code")
d, Xs, y = C.subset("released", "all")
mats = list(d.mat.unique())
mat = mats[mi]
te = (d.mat == mat).values
tr = ~te
files = d.file.values[te]
res = dict(material=mat, n_te=int(te.sum()), torch=torch.__version__, started=time.strftime("%H:%M:%S"))


def v4_rows(fname):
    # round_trip: pandas' default parser misrounds ~14% of these values by 1 ulp
    p = pd.read_csv(open(os.path.join(V4, fname), encoding="utf-8"), float_precision="round_trip")
    p = p[p.mat == mat].set_index("file")
    return p.loc[files, "yp"].values.astype(np.float64)


fails = []
members = []
for k in range(3):
    yp, info = C.train_member(torch, "cpu", "hybrid", d, Xs, y, tr, te, 101 * k)
    members.append(yp)
    print("hybrid member %d: %d epochs, %.0f s" % (k, info["epochs"], info["train_s"]), flush=True)
ens = np.mean(members, axis=0)
ref = v4_rows("lomo_pred_hybrid-ens3_all.csv")
dh = float(np.max(np.abs(ens - ref)))
res["hybrid_ens3_maxabs"] = dh
if dh != 0.0:
    fails.append("hybrid ens3 differs (max %.3e)" % dh)

yp0, info = C.train_member(torch, "cpu", "cnnbigru", d, Xs, y, tr, te, 0)
print("cnnbigru member 0: %d epochs, %.0f s" % (info["epochs"], info["train_s"]), flush=True)
ref = v4_rows("lomo_pred_cnnbigru_all.csv")
dc = float(np.max(np.abs(yp0 - ref)))
res["cnnbigru_single_maxabs"] = dc
if dc != 0.0:
    fails.append("cnnbigru single-seed differs (max %.3e)" % dc)

os.makedirs(os.path.join(C.ROOT, "out", "gates"), exist_ok=True)
C.atomic_write_text(os.path.join(C.ROOT, "out", "gates", "G1_preds.csv"), C.df_to_csv_text(pd.DataFrame(
    dict(file=list(files), hybrid_m0=members[0], hybrid_m1=members[1], hybrid_m2=members[2],
         hybrid_ens3=ens, cnnbigru_m0=yp0))))
res["G1"] = "PASS" if not fails else "FAIL: " + "; ".join(fails)
res["finished"] = time.strftime("%H:%M:%S")
os.makedirs(os.path.join(C.ROOT, "out", "gates"), exist_ok=True)
C.atomic_write_json(os.path.join(C.ROOT, "out", "gates", "G1.json"), res)
print(res)
sys.exit(1 if fails else 0)
