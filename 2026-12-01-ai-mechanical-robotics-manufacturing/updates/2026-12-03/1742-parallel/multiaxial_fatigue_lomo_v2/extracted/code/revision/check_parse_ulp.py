# -*- coding: utf-8 -*-
"""Does pandas' default float parser misround v4 prediction values by 1 ulp?"""
import csv
import sys
import numpy as np
import pandas as pd

for f in sys.argv[1:]:
    with open(f, encoding="utf-8") as fh:
        exact = np.array([float(r["yp"]) for r in csv.DictReader(fh)])
    dflt = pd.read_csv(open(f, encoding="utf-8")).yp.values
    rt = pd.read_csv(open(f, encoding="utf-8"), float_precision="round_trip").yp.values
    print("%s  rows %d | default parser != exact: %d (max %.2e) | round_trip != exact: %d"
          % (f.split("\\")[-1], len(exact), int((dflt != exact).sum()), float(np.abs(dflt - exact).max()),
             int((rt != exact).sum())))
