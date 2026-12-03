# -*- coding: utf-8 -*-
"""Split a partially completed serial single-seed LOMO prediction file
(lomo_pred_cnnbigru_all.csv, appended per material) into the four chunk files
lomo_pred_cnnbigru_all_c{k}.csv used by the chunked jobs in run_all_v4.py, so a
relaunched driver continues the remaining materials 4-way parallel. The serial
file is renamed to *.serial_partial.csv (04_merge rebuilds the merged file)."""
import os
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
tab = pd.read_csv(open(os.path.join(HERE, "dataset_tab.csv"), encoding="utf-8"))
mats = list(tab.material.str.strip().unique())
chunks = [mats[i::4] for i in range(4)]
src = os.path.join(HERE, "lomo_pred_cnnbigru_all.csv")
if not (os.path.exists(src) and os.path.getsize(src) > 0):
    print("no serial file; nothing to split"); raise SystemExit(0)
p = pd.read_csv(open(src, encoding="utf-8"))
done = set(p.mat.unique())
for k, ch in enumerate(chunks):
    part = p[p.mat.isin(ch)]
    dst = os.path.join(HERE, f"lomo_pred_cnnbigru_all_c{k}.csv")
    if len(part):
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            old = pd.read_csv(open(dst, encoding="utf-8"))
            part = pd.concat([old, part[~part.mat.isin(old.mat.unique())]], ignore_index=True)
        part.to_csv(open(dst, "w", encoding="utf-8", newline=""), index=False)
    print(f"chunk {k}: {len(set(ch) & done)}/{len(ch)} materials already done")
os.replace(src, src.replace(".csv", ".serial_partial.csv"))
print(f"split {len(done)} materials from the serial file into chunk files; serial file renamed")
