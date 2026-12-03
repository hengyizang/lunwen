# -*- coding: utf-8 -*-
"""Merge the 4 parallel LOMO ensemble chunks (cnnbigru-ens3) and report.

Combines lomo_pred_cnnbigru-ens3_all_c*.csv -> one prediction file, computes
overall metrics, appends the overall row to seq_results.csv, and prints the
single-seed vs ensemble comparison plus the correlation/offset decomposition.
"""
import os, glob, sys, re
import numpy as np
import pandas as pd
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

ARCH = sys.argv[1] if len(sys.argv) > 1 else "cnnbigru-ens3"
BASE = ARCH.replace("-ens3", "")
HERE = os.path.dirname(os.path.abspath(__file__))
# exact chunk names only: a OneDrive conflict copy ('..._c3-<PC>.csv') left by
# an unclean shutdown also matches the glob and must never feed the merge
parts = sorted(f for f in glob.glob(os.path.join(HERE, "lomo_pred_%s_all_c*.csv" % ARCH))
               if re.search(r"_c\d+\.csv$", f))
print("chunks found:", [os.path.basename(p) for p in parts])
p = pd.concat([pd.read_csv(open(f, "r", encoding="utf-8")) for f in parts],
              ignore_index=True).dropna().drop_duplicates(subset=["file"], keep="last")
print("rows:", len(p), "materials:", p.mat.nunique())

y, yp = p.y.values, p.yp.values
m = dict(R2=r2_score(y, yp),
         RMSE=float(np.sqrt(mean_squared_error(y, yp))),
         MAE=mean_absolute_error(y, yp),
         within3=float(np.mean(np.abs(y - yp) <= np.log10(3)) * 100))
print("\ncnnbigru ENSEMBLE(3) LOMO overall:",
      {k: round(v, 3) for k, v in m.items()})

# single-seed comparison (only where a single-seed run exists)
spath = os.path.join(HERE, "lomo_pred_%s_all.csv" % BASE)
if os.path.exists(spath) and os.path.getsize(spath) > 0:
    old = pd.read_csv(open(spath, "r", encoding="utf-8")).dropna()
    mo = dict(R2=r2_score(old.y, old.yp),
              RMSE=float(np.sqrt(mean_squared_error(old.y, old.yp))),
              within3=float(np.mean(np.abs(old.y - old.yp) <= np.log10(3)) * 100))
    print("%s single-seed LOMO overall :" % BASE,
          {k: round(v, 3) for k, v in mo.items()})
else:
    print("(no single-seed LOMO file for %s; comparison skipped)" % BASE)

# decomposition: within-material correlation vs offset
rows = []
for mat, g in p.groupby("mat"):
    off = float((g.yp - g.y).mean())
    cor = np.corrcoef(g.y, g.yp)[0, 1] if len(g) >= 4 and g.y.std() > .05 else np.nan
    rows.append((mat, len(g), round(cor, 3) if cor == cor else np.nan,
                 round(off, 3), round(float(np.sqrt(((g.y-g.yp)**2).mean())), 3)))
dec = pd.DataFrame(rows, columns=["material", "n", "corr_within",
                                  "offset_dec", "RMSE"]).sort_values("offset_dec")
print("\nper-material decomposition (ensemble):")
print(dec.to_string(index=False))
print("\nmedian within-material corr:", dec.corr_within.median(),
      "| materials |offset|>1 decade:", int((dec.offset_dec.abs() > 1).sum()))

# persist: merged predictions + results row
p.to_csv(open(os.path.join(HERE, "lomo_pred_%s_all.csv" % ARCH), "w",
              encoding="utf-8", newline=""), index=False)
rpath = os.path.join(HERE, "seq_results.csv")
row = pd.DataFrame([dict(arch=ARCH, protocol="lomo", subset="all",
                         seed=0, **m)])
row.to_csv(open(rpath, "a", encoding="utf-8", newline=""), index=False, header=False)
print("\nappended to seq_results.csv; merged predictions saved.")

