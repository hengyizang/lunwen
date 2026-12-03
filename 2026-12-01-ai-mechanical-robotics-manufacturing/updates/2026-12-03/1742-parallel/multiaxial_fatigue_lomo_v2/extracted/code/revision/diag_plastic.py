# -*- coding: utf-8 -*-
"""Inspect extreme plasticity-correction factors: amplitudes in native units per domain."""
import sys
import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
rp = pd.read_csv(r"C:\runs\ijf_rev\data\plastic\plastic_report.csv")
tab = pd.read_csv(open(r"C:\runs\ijf_rev\data\audited\dataset_tab.csv", encoding="utf-8"))
raw = np.load(r"C:\runs\ijf_rev\data\raw\X_raw.npy")
files = pd.read_csv(r"C:\runs\ijf_rev\data\raw\files.csv").file.tolist()
pos = {f: i for i, f in enumerate(files)}
t = tab.merge(rp[["file", "corrected", "correction_factor"]], on="file")
amp = np.array([(raw[pos[f]][:, 0].max() - raw[pos[f]][:, 0].min()) / 2 for f in t.file])
amp2 = np.array([(raw[pos[f]][:, 1].max() - raw[pos[f]][:, 1].min()) / 2 for f in t.file])
t["amp_ch1"], t["amp_ch2"] = amp, amp2
t["ey"] = t.SY / (t.E * 1000)
c = t[t.corrected]
print("per domain: control, median/min/max correction, max channel amplitudes, yield strain")
g = c.groupby(["material", "ctrl"]).agg(n=("file", "size"), corr_med=("correction_factor", "median"),
                                          corr_min=("correction_factor", "min"), corr_max=("correction_factor", "max"),
                                          amp1_max=("amp_ch1", "max"), amp2_max=("amp_ch2", "max"), ey=("ey", "first"),
                                          SY=("SY", "first"), TS=("TS", "first"))
print(g.sort_values("corr_min").head(12).to_string())
print("...")
print(g.sort_values("corr_max", ascending=False).head(8).to_string())
