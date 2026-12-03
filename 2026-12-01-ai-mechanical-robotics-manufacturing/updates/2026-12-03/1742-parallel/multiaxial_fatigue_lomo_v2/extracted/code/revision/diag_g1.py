# -*- coding: utf-8 -*-
"""Where does the 1-ulp G1 difference come from? Compare v5 G1 predictions with v4."""
import numpy as np
import pandas as pd

g = pd.read_csv(r"C:\runs\ijf_rev\out\gates\G1_preds.csv", float_precision="round_trip").set_index("file")
v4h = pd.read_csv(r"C:\runs\ijf_rev\v4code\lomo_pred_hybrid-ens3_all.csv", float_precision="round_trip").set_index("file")
v4c = pd.read_csv(r"C:\runs\ijf_rev\v4code\lomo_pred_cnnbigru_all.csv", float_precision="round_trip").set_index("file")
f = g.index
for name, mine, ref in [("hybrid_ens3", g.hybrid_ens3, v4h.loc[f, "yp"]), ("cnnbigru_m0", g.cnnbigru_m0, v4c.loc[f, "yp"])]:
    d = (mine - ref).values
    print(name, "n diff:", int((d != 0).sum()), "of", len(d), " max", np.abs(d).max())
    for a, b in list(zip(mine.values, ref.values))[:6]:
        print("   mine %r  v4 %r  f32(mine)==mine %s  f32(v4)==v4 %s  ulp %.0f"
              % (a, b, np.float32(a) == a, np.float32(b) == b, (a - b) / np.spacing(b) if a != b else 0))
# alternative ensemble orders for the hybrid
m = g[["hybrid_m0", "hybrid_m1", "hybrid_m2"]].values
cands = {"np.mean(list)": np.mean([m[:, 0], m[:, 1], m[:, 2]], axis=0),
         "(a+b+c)/3": (m[:, 0] + m[:, 1] + m[:, 2]) / 3,
         "sum/3 pairwise": m.sum(axis=1) / 3}
ref = v4h.loc[f, "yp"].values
for k, v in cands.items():
    print("%-16s n diff vs v4: %d" % (k, int((v != ref).sum())))
