# -*- coding: utf-8 -*-
"""E5 (R1.4): LOSO for the deep models, same metric as 11_loso_ood.py Part 1.

For the three sources contributing more than one domain, the whole source was held
out (40_loso jobs, 3-member ensembles). Per-domain RMSE on the audited tests of the
nine affected domains, LOSO vs LOMO (A1 ensembles), and the macro mean over the
domains, exactly as 11_loso_ood.py reports it for the trees.
Writes out/post/loso_deep.csv and loso_deep_by_domain.csv.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUTD = os.path.join(C.ROOT, "out", "post")
os.makedirs(OUTD, exist_ok=True)
ARM = os.environ.get("IJF_ARM", "audited")      # propcorr = corrected properties (2026-11-04)
SFX = "" if ARM == "audited" else "_" + ARM
tab, _, y = C.load_variant(ARM)
MATS = list(C.load_variant("released")[0].mat.unique())
MI = {m: i for i, m in enumerate(MATS)}
JOBS = [json.loads(l) for l in open(os.path.join(C.ROOT, "manifests", "40_loso_audited.jsonl"), encoding="utf-8")]
gmap = pd.read_csv(open(os.path.join(C.DATA, ARM, "group_material_map.csv"), encoding="utf-8"))
g2src, g2mat = dict(zip(gmap.group, gmap.source)), dict(zip(gmap.group, gmap.material))
f2g = dict(zip(tab.file, tab.group))


def ens(ids):
    parts = [C.read_job(i).set_index("file").yp for i in ids]
    return pd.concat(parts, axis=1).mean(axis=1)     # mean of the 3 members per test


rows_dom, rows = [], []
for arch in ("hybrid", "cnnbigru"):
    loso = pd.concat([ens(["loso.%s.%s.src%d.k%d" % (ARM, arch, si, k) for k in range(3)])
                      for si in range(3)])
    lomo = pd.concat([ens(["lomo.%s.%s.m%02d.k%d" % (ARM, arch, MI[m], k) for k in range(3)])
                      for m in MATS])
    yy = pd.Series(y, index=tab.file.values)
    for g in sorted(set(f2g[f] for f in loso.index)):
        fs = [f for f in loso.index if f2g[f] == g]
        rows_dom.append(dict(model=arch + "-ens3", group=g, material=g2mat[g], source=g2src[g], n=len(fs),
                             rmse_lomo=float(np.sqrt(np.mean((lomo[fs] - yy[fs]) ** 2))),
                             rmse_loso=float(np.sqrt(np.mean((loso[fs] - yy[fs]) ** 2)))))
dom = pd.DataFrame(rows_dom)
dom["delta"] = dom.rmse_loso - dom.rmse_lomo
for m, gg in dom.groupby("model"):
    rows.append(dict(model=m, n_domains_affected=len(gg), n_tests_affected=int(gg.n.sum()),
                     macro_rmse_lomo_affected=round(float(gg.rmse_lomo.mean()), 4),
                     macro_rmse_loso_affected=round(float(gg.rmse_loso.mean()), 4),
                     delta_affected=round(float(gg.delta.mean()), 4)))
dom.round(4).to_csv(open(os.path.join(OUTD, "loso_deep_by_domain%s.csv" % SFX), "w", encoding="utf-8", newline=""),
                    index=False)
pd.DataFrame(rows).to_csv(open(os.path.join(OUTD, "loso_deep%s.csv" % SFX), "w", encoding="utf-8", newline=""),
                          index=False)
print(pd.DataFrame(rows).to_string(index=False))
