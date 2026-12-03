# -*- coding: utf-8 -*-
"""Seed spread with 6 members per fold (seeds 101*k, k=0..5), released and audited.

- single-network LOMO R2 for each of the 6 seeds;
- all C(6,3)=20 three-member ensembles: R2 mean, SD, min, max;
- G3 resolution (released): is the v4 CPU 3-member ensemble inside the GPU
  ensemble distribution? PASS if within [min, max] of the 20 GPU ensembles or within
  mean +/- 2 SD.
All scored on the 1152 audited tests. Writes out/post/seed_spread.csv and updates
out/gates/G3.json with the statistical verdict.
"""
import itertools
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C
sys.path.insert(0, C.DATA)
from audit_v5 import audited_mask

OUT = os.path.join(C.ROOT, "out", "post")
os.makedirs(OUT, exist_ok=True)
V4 = os.path.join(C.ROOT, "v4code")
rows, g3 = [], {}
for variant in ("released", "audited", "propcorr"):          # propcorr added 2026-11-04 (headline arm)
    tab, _, y = C.load_variant(variant)
    mask = np.asarray(audited_mask(tab.file), dtype=bool)
    yy = y[mask]
    r2 = lambda p: float(1 - np.sum((yy - p[mask]) ** 2) / np.sum((yy - yy.mean()) ** 2))
    for arch in ("hybrid", "cnnbigru"):
        mem = []
        for k in range(6):
            ids = ["lomo.%s.%s.m%02d.k%d" % (variant, arch, i, k) for i in range(40)]
            if not all(C.job_done(i) for i in ids):
                raise SystemExit("not complete: %s %s member %d" % (variant, arch, k))
            p = pd.concat([C.read_job(i) for i in ids]).set_index("file")
            mem.append(p.loc[tab.file, "yp"].values)
        singles = [r2(x) for x in mem]
        ens = [r2(np.mean([mem[a], mem[b], mem[c]], axis=0)) for a, b, c in itertools.combinations(range(6), 3)]
        row = dict(variant=variant, model=arch, single_R2=[round(s, 4) for s in singles],
                   single_mean=round(np.mean(singles), 4), single_sd=round(np.std(singles, ddof=1), 4),
                   single_min=round(min(singles), 4), single_max=round(max(singles), 4),
                   ens3_mean=round(np.mean(ens), 4), ens3_sd=round(np.std(ens, ddof=1), 4),
                   ens3_min=round(min(ens), 4), ens3_max=round(max(ens), 4),
                   ens3_members012=round(ens[0], 4), ens6=round(r2(np.mean(mem, axis=0)), 4))
        rows.append(row)
        if variant == "released":
            v4 = pd.read_csv(os.path.join(V4, "lomo_pred_%s-ens3_all.csv" % arch)).set_index("file").loc[tab.file, "yp"].values
            v4r = r2(v4)
            inside = (min(ens) <= v4r <= max(ens)) or abs(v4r - np.mean(ens)) <= 2 * np.std(ens, ddof=1)
            g3[arch] = dict(v4_cpu_ens3=round(v4r, 4), gpu_ens3_mean=row["ens3_mean"], gpu_ens3_sd=row["ens3_sd"],
                            gpu_ens3_range=[row["ens3_min"], row["ens3_max"]],
                            z=round((v4r - np.mean(ens)) / np.std(ens, ddof=1), 2), within_seed_noise=bool(inside))
pd.DataFrame(rows).to_csv(open(os.path.join(OUT, "seed_spread.csv"), "w", encoding="utf-8", newline=""), index=False)
print(pd.DataFrame(rows).drop(columns=["single_R2"]).to_string(index=False))
res = C.read_json(os.path.join(C.ROOT, "out", "gates", "G3.json")) or {}
res["statistical_resolution"] = g3
res["G3_final"] = ("PASS (environment change within seed noise)" if all(v["within_seed_noise"] for v in g3.values())
                   else "FAIL (environment effect beyond seed noise: report and investigate)")
C.atomic_write_json(os.path.join(C.ROOT, "out", "gates", "G3.json"), res)
print(json.dumps(g3, indent=1))
print("G3 final:", res["G3_final"])
