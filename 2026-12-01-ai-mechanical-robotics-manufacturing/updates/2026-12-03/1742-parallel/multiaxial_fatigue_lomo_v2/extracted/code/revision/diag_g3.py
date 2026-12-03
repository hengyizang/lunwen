# -*- coding: utf-8 -*-
"""G3 diagnosis: seed spread of single networks and sub-ensembles (GPU, as released),
against the v4 CPU single-seed and ensemble values, all on the 1152 audited tests."""
import itertools
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C
sys.path.insert(0, C.DATA)
from audit_v5 import audited_mask

tab, _, y = C.load_variant("released")
MATS = list(tab.mat.unique())
m = np.asarray(audited_mask(tab.file), dtype=bool)


def r2(pred):
    yy, pp = y[m], pred[m]
    return 1 - np.sum((yy - pp) ** 2) / np.sum((yy - yy.mean()) ** 2)


V4 = os.path.join(C.ROOT, "v4code")
for arch in ("hybrid", "cnnbigru"):
    mem = []
    for k in range(3):
        p = pd.concat([C.read_job("lomo.released.%s.m%02d.k%d" % (arch, i, k)) for i in range(40)]).set_index("file")
        mem.append(p.loc[tab.file, "yp"].values)
    singles = [r2(x) for x in mem]
    pairs = [r2(np.mean([mem[a], mem[b]], axis=0)) for a, b in itertools.combinations(range(3), 2)]
    ens = r2(np.mean(mem, axis=0))
    print("%-9s GPU single members R2: %s  (mean %.3f, SD %.3f)" % (arch, np.round(singles, 3), np.mean(singles), np.std(singles, ddof=1)))
    print("          GPU 2-member ensembles: %s ; 3-member: %.4f" % (np.round(pairs, 3), ens))
    v4e = pd.read_csv(os.path.join(V4, "lomo_pred_%s-ens3_all.csv" % arch)).set_index("file").loc[tab.file, "yp"].values
    print("          v4 CPU 3-member: %.4f" % r2(v4e))
    if arch == "cnnbigru":
        v4s = pd.read_csv(os.path.join(V4, "lomo_pred_cnnbigru_all.csv")).set_index("file").loc[tab.file, "yp"].values
        print("          v4 CPU single (member 0): %.4f" % r2(v4s))
