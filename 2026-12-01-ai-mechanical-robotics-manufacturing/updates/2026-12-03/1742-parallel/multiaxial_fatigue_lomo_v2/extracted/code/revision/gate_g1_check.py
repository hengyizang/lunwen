# -*- coding: utf-8 -*-
"""Gate G1 verdict against the ORIGINAL v4 chunk files.

The merged v4 files (lomo_pred_*_all.csv) were rewritten by 04_merge_ensemble.py after
reading the chunks with pandas' default parser, which misrounds ~14% of values by
1 ulp, so they are not the computed values. The chunk files lomo_pred_*_c<k>.csv
were written directly by 02_seq_models.py (repr-exact) and are the true reference.
Reads out/gates/G1_preds.csv (from gate_g1.py) and writes out/gates/G1.json.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

A = (r"C:\Users\Newton\OneDrive - Recep Tayyip Erdoğan Üniversitesi\Claude\Polymers\fatigue\study2\analysis")
g = pd.read_csv(open(os.path.join(C.ROOT, "out", "gates", "G1_preds.csv"), encoding="utf-8"),
                float_precision="round_trip").set_index("file")
mats = list(C.load_variant("released")[0].mat.unique())
prev = C.read_json(os.path.join(C.ROOT, "out", "gates", "G1.json")) or {}
mat = prev.get("material", mats[0])
k = mats.index(mat) % 4                       # run_all_v4.py: chunks = mats[k::4]


def ref(name):
    p = pd.read_csv(open(os.path.join(A, name), encoding="utf-8"), float_precision="round_trip").set_index("file")
    return p.loc[g.index, "yp"].values


res = dict(prev, material=mat, chunk=k)
fails = []
for col, fname in [("hybrid_ens3", "lomo_pred_hybrid-ens3_all_c%d.csv" % k),
                   ("cnnbigru_m0", "lomo_pred_cnnbigru_all_c%d.csv" % k)]:
    d = np.abs(g[col].values - ref(fname))
    res[col + "_vs_chunk_maxabs"] = float(d.max())
    res[col + "_vs_chunk_ndiff"] = int((d != 0).sum())
    if d.max() != 0:
        fails.append("%s differs from %s (max %.3e)" % (col, fname, d.max()))
res["G1"] = "PASS" if not fails else "FAIL: " + "; ".join(fails)
res["note"] = ("compared with the original v4 chunk files; the merged files differ by <=1 ulp "
               "because 04_merge_ensemble.py re-parsed the chunks with pandas' default parser")
C.atomic_write_json(os.path.join(C.ROOT, "out", "gates", "G1.json"), res)
print(json.dumps(res, indent=1))
sys.exit(1 if fails else 0)
