# -*- coding: utf-8 -*-
"""E3b: build data/plastic = audited data with plasticity-corrected FS/SWT.

Cyclic constants K', n' per material class from data/constants_e3.json (primary
method 'medians' = Meggiolaro & Castro 2004, the default below since the 07:44
relaunch; 'uml' is the cross-check; classes the estimation methods do not cover keep their elastic
features and are listed). Features from float64 paths (data/raw/X_raw.npy) with
plastic_features.path_features_plastic; only FS, SWT, logFS, logSWT are rewritten,
in place under their v4 names (the v4 scripts read only those names), and only for
corrected rows; every other byte is the audited table's.
Writes data/plastic/{dataset.npz, dataset_tab.csv, maps} and plastic_report.csv.
"""
import csv
import io
import os
import shutil
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C
from classical_e3 import constants
from plastic_features import path_features_plastic

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
CF = os.path.join(C.DATA, "constants_e3.json")
METHOD = sys.argv[1] if len(sys.argv) > 1 else "medians"     # primary set (constants_e3.json)
src, dst = os.path.join(C.DATA, "audited"), os.path.join(C.DATA, "plastic")
os.makedirs(dst, exist_ok=True)
tab = pd.read_csv(open(os.path.join(src, "dataset_tab.csv"), encoding="utf-8"))
with open(os.path.join(src, "dataset_tab.csv"), "r", encoding="utf-8", newline="") as fh:
    lines = fh.readlines()
hdr, body = lines[0], lines[1:]
cols = hdr.rstrip("\r\n").split(",")
raw = np.load(os.path.join(C.DATA, "raw", "X_raw.npy"))
files = pd.read_csv(open(os.path.join(C.DATA, "raw", "files.csv"), encoding="utf-8")).file.tolist()
pos = {f: i for i, f in enumerate(files)}
gmap = pd.read_csv(open(os.path.join(src, "group_material_map.csv"), encoding="utf-8"))
g2cat = dict(zip(gmap.group, gmap.category))

out, rep = [hdr], []
for i, l in enumerate(body):
    r = tab.iloc[i]
    k = constants(g2cat[r.group], r.TS, r.E * 1000.0, METHOD, CF, material=r.material)
    if k is None or not np.isfinite(k["K"]):
        out.append(l)
        rep.append(dict(file=r.file, group=int(r.group), category=g2cat[r.group], corrected=False))
        continue
    f = path_features_plastic(raw[pos[r.file]], r.ctrl, r.E, r.SY, r.NU, k["K"], k["n"])
    vals = next(csv.reader([l.rstrip("\r\n")]))
    for name, v in zip(["FS", "SWT", "logFS", "logSWT"], f[6:10]):
        vals[cols.index(name)] = repr(float(v))
    buf = io.StringIO()
    csv.writer(buf, lineterminator=l[len(l.rstrip("\r\n")):]).writerow(vals)
    out.append(buf.getvalue())
    rep.append(dict(file=r.file, group=int(r.group), category=g2cat[r.group], corrected=True, cls=k["cls"],
                    correction_factor=f[10], logFS_el=r.logFS, logFS_pl=f[8], logSWT_el=r.logSWT, logSWT_pl=f[9]))
C.atomic_write_text(os.path.join(dst, "dataset_tab.csv"), "".join(out))
for fn in ("dataset.npz", "material_groups.csv", "group_material_map.csv"):
    shutil.copyfile(os.path.join(src, fn), os.path.join(dst, fn))
rp = pd.DataFrame(rep)
rp.to_csv(open(os.path.join(dst, "plastic_report.csv"), "w", encoding="utf-8", newline=""), index=False)
print("method %s: corrected %d of %d tests; not covered: %s"
      % (METHOD, int(rp.corrected.sum()), len(rp), sorted(rp[~rp.corrected].category.unique())))
c = rp[rp.corrected]
print("correction factor: median %.3f, min %.3f, max %.3f; |dlogFS| median %.3f, max %.3f"
      % (c.correction_factor.median(), c.correction_factor.min(), c.correction_factor.max(),
         (c.logFS_pl - c.logFS_el).abs().median(), (c.logFS_pl - c.logFS_el).abs().max()))
