#!/usr/bin/env python3
"""Make a deterministic 200-row coverage subset from the official 6,839-row CSV."""
import csv
from pathlib import Path

src = Path(__file__).with_name("danxiangnew.csv")
out = Path(__file__).with_name("representative_unique_200.csv")
rows = []
seen = set()
with src.open(encoding="utf-8-sig", newline="") as f:
    for raw in csv.reader(f):
        if len(raw) != 49:
            raise SystemExit(f"expected 49 fields, got {len(raw)}")
        key = tuple(raw[1:])  # leading column is a constant zero; author script implicitly treats it as the index
        if key not in seen:
            seen.add(key)
            rows.append(raw)
rows.sort(key=lambda r: (sum(float(x) > 0.5 for x in r[22:49]), tuple(map(float, r[1:]))))
pick = [round(i * (len(rows) - 1) / 199) for i in range(200)]
header = ["constant_zero"] + [f"stress_{i}" for i in range(1, 22)] + [f"voxel_{i}" for i in range(1, 28)]
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(header + ["hard_voxel_count"])
    for i in pick:
        r = rows[i]
        w.writerow(r + [sum(float(x) > 0.5 for x in r[22:49])])
print(f"raw_rows=6839 unique_rows={len(rows)} subset_rows={len(pick)}")
