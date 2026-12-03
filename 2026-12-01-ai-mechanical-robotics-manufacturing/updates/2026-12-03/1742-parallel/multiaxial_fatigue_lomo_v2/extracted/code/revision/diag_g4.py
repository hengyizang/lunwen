# -*- coding: utf-8 -*-
"""How far do the A0 tabular outputs differ from the v4 files? (numeric, per model)"""
import sys
import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
A = r"C:\runs\ijf_rev\work\A0_released\analysis"
V = r"C:\runs\ijf_rev\v4code"
for f, keys in [("lomo_pred_tab.csv", ["model", "subset", "file"]), ("rand_pred_tab.csv", ["model", "subset", "seed", "file"])]:
    a = pd.read_csv(open(A + "\\" + f, encoding="utf-8"), float_precision="round_trip")
    v = pd.read_csv(open(V + "\\" + f, encoding="utf-8"), float_precision="round_trip")
    print(f, "rows", len(a), len(v), "| same keys order:", a[keys].equals(v[keys]))
    m = a.merge(v, on=keys, suffixes=("_a", "_v"))
    for (mod, sub), g in m.groupby(["model", "subset"]):
        d = (g.yp_a - g.yp_v).abs()
        print("   %-15s %-7s n=%4d  ndiff=%4d  max|d|=%.3e  y equal: %s" % (mod, sub, len(g), int((d > 0).sum()), d.max(),
                                                                       bool((g.y_a == g.y_v).all())))
with open(A + "\\lomo_by_material.csv", encoding="utf-8") as fa, open(V + "\\lomo_by_material.csv", encoding="utf-8") as fv:
    la, lv = fa.read().splitlines(), fv.read().splitlines()
print("lomo_by_material: lines", len(la), len(lv), "first differing line:",
      next(((i, x, y) for i, (x, y) in enumerate(zip(la, lv)) if x != y), None))
