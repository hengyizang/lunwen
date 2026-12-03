# -*- coding: utf-8 -*-
"""Recover the float64 loading paths (X_raw, native units) of the v4 dataset.

dataset.npz stores X_seq as float32. The Fatemi-Socie critical plane is chosen by
argmax over near-equal shear amplitudes for non-proportional paths, so float32
rounding flips the plane for ~12% of tests. Every recomputed feature variant
(nucorr, plastic, robust plane) must therefore start from float64 data.

This runs 00_build_dataset.py's OWN code (read-only on the raw CSVs) up to the
point where X_raw and the feature table exist, then verifies that the table is
identical to the stored v4 dataset_tab.csv and that X_raw/scale reproduces
the stored float32 X_seq. Writes data/raw/X_raw.npy and data/raw/files.csv.
Run in the v4 environment.
"""
import io
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v5common import ROOT, DATA, atomic_write_bytes, atomic_write_text

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

V4 = os.path.join(ROOT, "v4code")
ORIG = (r"C:\Users\Newton\OneDrive - Recep Tayyip Erdoğan Üniversitesi\Claude"
        r"\Polymers\fatigue\study2\analysis\00_build_dataset.py")   # DS resolves from here

src = io.open(os.path.join(V4, "00_build_dataset.py"), encoding="utf-8-sig").read()
cut = src.index("# physics-normalized sequences")
ns = {"__name__": "_build", "__file__": ORIG}
exec(compile(src[:cut], "00_build_dataset.py", "exec"), ns)
X_raw, tab_new = ns["X_raw"], ns["tab"]
print("X_raw", X_raw.shape, X_raw.dtype)

with open(os.path.join(V4, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
    tab_old = pd.read_csv(fh)
fails = []
if list(tab_new.file) != list(tab_old.file):
    fails.append("row order/file names differ")
for c in tab_old.columns:
    a, b = tab_new[c].values, tab_old[c].values
    if a.dtype.kind in "fc":
        dev = float(np.nanmax(np.abs(a - b) / np.maximum(np.abs(b), 1e-300)))
        print("  %-9s max rel dev %.2e" % (c, dev))
        if dev > 1e-12:
            fails.append("%s rel dev %.2e" % (c, dev))
    elif not (pd.Series(a).astype(str).values == pd.Series(b).astype(str).values).all():
        fails.append("%s differs" % c)
Z = np.load(os.path.join(V4, "dataset.npz"))
scale = np.where(tab_new.ctrl.values == "strain",
                 tab_new.SY.values / (tab_new.E.values * 1000.0), tab_new.SY.values)
xs32 = (X_raw / scale[:, None, None]).astype(np.float32)
if not np.array_equal(xs32, Z["X_seq"]):
    fails.append("X_raw/scale does not reproduce stored X_seq")
else:
    print("  X_raw/scale -> float32 reproduces stored X_seq exactly")

if fails:
    print("FAIL:", fails)
    sys.exit(1)
d = os.path.join(DATA, "raw")
os.makedirs(d, exist_ok=True)
buf = io.BytesIO()
np.save(buf, X_raw.astype(np.float64))
atomic_write_bytes(os.path.join(d, "X_raw.npy"), buf.getvalue())
atomic_write_text(os.path.join(d, "files.csv"), tab_new[["file"]].to_csv(index=False))
print("PASS: wrote data/raw/X_raw.npy (float64) for %d tests" % len(tab_new))
