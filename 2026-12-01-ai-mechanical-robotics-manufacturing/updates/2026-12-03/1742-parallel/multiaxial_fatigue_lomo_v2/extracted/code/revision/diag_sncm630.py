# -*- coding: utf-8 -*-
"""SNCM630 strain amplitudes per test vs other strain-controlled steels (native units)."""
import sys
import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
tab = pd.read_csv(open(r"C:\runs\ijf_rev\data\audited\dataset_tab.csv", encoding="utf-8"))
raw = np.load(r"C:\runs\ijf_rev\data\raw\X_raw.npy")
files = pd.read_csv(r"C:\runs\ijf_rev\data\raw\files.csv").file.tolist()
pos = {f: i for i, f in enumerate(files)}
s = tab[tab.material.str.strip() == "SNCM630"]
rows = []
for _, r in s.iterrows():
    a = raw[pos[r.file]]
    rows.append(dict(file=r.file, eps_a=(a[:, 0].max() - a[:, 0].min()) / 2, gam_a=(a[:, 1].max() - a[:, 1].min()) / 2,
                     logNf=r.logNf, FS=r.FS, SWT=r.SWT, amp1_n=r.amp1_n))
print(pd.DataFrame(rows).to_string(index=False))
st = tab[(tab.ctrl == "strain")]
amps = np.array([(raw[pos[f]][:, 0].max() - raw[pos[f]][:, 0].min()) / 2 for f in st.file])
print("\nall strain-controlled tests: axial amplitude percentiles 50/95/99/max:",
      np.round(np.percentile(amps, [50, 95, 99, 100]), 5))
print("tests with axial strain amplitude > 0.05:", st.file.values[amps > 0.05].tolist())
