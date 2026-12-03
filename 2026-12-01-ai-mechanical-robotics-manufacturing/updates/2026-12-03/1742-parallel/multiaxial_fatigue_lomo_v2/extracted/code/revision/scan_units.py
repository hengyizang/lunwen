# -*- coding: utf-8 -*-
"""Systematic scan for unit-type outliers: loading severity (amplitude / yield) of
each test against its own domain. Flags tests whose severity is far from the domain
median (> 8x or < 1/8) or absurd in absolute terms (> 20x yield)."""
import sys
import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
tab = pd.read_csv(open(r"C:\runs\ijf_rev\data\released\dataset_tab.csv", encoding="utf-8"))
tab["sev"] = np.sqrt(tab.amp1_n ** 2 + tab.amp2_n ** 2)
med = tab.groupby("group").sev.transform("median")
tab["ratio"] = tab.sev / med
flag = (tab.ratio > 8) | (tab.ratio < 1 / 8) | (tab.sev > 20)
print("flagged %d of %d tests" % (int(flag.sum()), len(tab)))
cols = ["file", "ctrl", "material", "amp1_n", "amp2_n", "sev", "ratio", "logNf", "FS"]
print(tab.loc[flag, cols].sort_values("ratio", ascending=False).to_string(index=False))
print("\nseverity distribution (all tests): 50/95/99/99.9 pct:",
      np.round(np.percentile(tab.sev, [50, 95, 99, 99.9]), 3))
