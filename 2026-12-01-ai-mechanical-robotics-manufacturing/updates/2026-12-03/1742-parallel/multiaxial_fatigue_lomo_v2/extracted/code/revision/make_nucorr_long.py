# -*- coding: utf-8 -*-
"""E10b (user-approved 2026-11-04, to run after the E9 search): does the E10 long-training damage
on the three Poisson-ratio-outlier alloys come from their implausible nu inputs?

Member 0 (seed 0) of hybrid and CNN-BiGRU, LOMO folds 304SS, Haynes188, mild, on the nu-corrected
data (variant nucorr: nu = 0.30 for those three alloys), 3000 epochs, best-validation checkpoint
(hp v4_long). Partners: lomo.nucorr.<arch>.mXX.k0 (same seed, same data, early stopping) -- already done.
Writes manifests/85_e10b_nucorr_long.jsonl (6 jobs). Does not touch the other manifests.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v5common import ROOT, atomic_write_text, load_variant

MAN = os.path.join(ROOT, "manifests")
MATS = list(load_variant("released")[0].mat.unique())          # v4 order, as make_jobs.py
assert len(MATS) == 40
MI = {m: i for i, m in enumerate(MATS)}
OUTLIERS = ["304SS", "Haynes188", "mild"]
jobs = [dict(id="long.nucorr.%s.m%02d.k0" % (arch, MI[m]), kind="lomo", variant="nucorr", arch=arch,
             subset="all", mat=m, member=0, seed=0, hp="v4_long", deps=[])
        for m in OUTLIERS for arch in ("hybrid", "cnnbigru")]
# the partner of every job must exist and match it in all but id/hp
for j in jobs:
    pid = j["id"].replace("long.nucorr.", "lomo.nucorr.")
    ref = [json.loads(l) for l in open(os.path.join(MAN, "70_e1b_nucorr.jsonl"), encoding="utf-8")
           if json.loads(l)["id"] == pid]
    assert len(ref) == 1, pid
    assert {k: v for k, v in ref[0].items() if k not in ("id", "hp")} == \
           {k: v for k, v in j.items() if k not in ("id", "hp")}, pid
path = os.path.join(MAN, "85_e10b_nucorr_long.jsonl")
atomic_write_text(path, "".join(json.dumps(j, sort_keys=True) + "\n" for j in jobs))
ids = [json.loads(l)["id"] for f in sorted(os.listdir(MAN)) if f.endswith(".jsonl")
       for l in open(os.path.join(MAN, f), encoding="utf-8")]
assert len(ids) == len(set(ids)), "duplicate job ids"
print("wrote %s (%d jobs); all %d manifest ids unique" % (path, len(jobs), len(ids)))
