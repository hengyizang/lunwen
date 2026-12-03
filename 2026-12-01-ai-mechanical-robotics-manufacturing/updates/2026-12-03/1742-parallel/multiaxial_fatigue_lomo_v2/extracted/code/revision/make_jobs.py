# -*- coding: utf-8 -*-
"""Write the v5 GPU job manifests (manifests/NN_*.jsonl) and the inner folds.

One job = one network. Order inside and across manifests is the priority order
(workers take jobs round-robin by global index, so all ranks advance through the
stages together and the early gate G3 is known first).

  10_e1_released   E1 arm A0: LOMO, hybrid + CNN-BiGRU, 40 folds x 3 members
  20_e1_audited    E1 arm A1: same on the audited data
  30_rand_audited  random 80/20 split, gru/cnn/cnnbigru/hybrid x strain/all x 3 seeds
  40_loso_audited  E5: the 3 multi-domain sources held out whole, 2 archs x 3 members
  50_inner_audited E2: nested tuning, 40 outer folds x 8 configs x 3 inner folds x 2 archs
  60_refit_audited E2: per outer fold, best config by pooled inner RMSE, 3 members
  70_e1b_nucorr    E1b: LOMO on the nu-corrected audited data, 2 archs x 40 x 3

Re-running rewrites the same files (deterministic); job ids never change.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v5common import ROOT, HP_GRID, atomic_write_text, atomic_write_json, load_variant

MAN = os.path.join(ROOT, "manifests")
os.makedirs(MAN, exist_ok=True)
ARCHS = ["hybrid", "cnnbigru"]
MEMBERS = [0, 1, 2]


def write_manifest(name, jobs):
    atomic_write_text(os.path.join(MAN, name + ".jsonl"),
                      "".join(json.dumps(j, sort_keys=True) + "\n" for j in jobs))
    print("%-18s %5d jobs" % (name, len(jobs)))


tab_r, _, _ = load_variant("released")
tab_a, _, _ = load_variant("audited")
MATS = list(tab_r.mat.unique())                      # v4 order (02_seq_models.py)
assert len(MATS) == 40 and list(tab_a.mat.unique()) == MATS
MI = {m: i for i, m in enumerate(MATS)}


def lomo_jobs(variant, tag):
    out = []
    for m in MATS:
        for arch in ARCHS:
            for k in MEMBERS:
                out.append(dict(id="lomo.%s.%s.m%02d.k%d" % (tag, arch, MI[m], k), kind="lomo",
                                variant=variant, arch=arch, subset="all", mat=m, member=k,
                                seed=101 * k, hp="v4", deps=[]))
    return out


write_manifest("10_e1_released", lomo_jobs("released", "released"))
write_manifest("20_e1_audited", lomo_jobs("audited", "audited"))


def seedrep_jobs(variant, tag, ks=(3, 4, 5)):
    """extra ensemble members (seed 101*k) for the seed-spread analysis: with 6 members
    per fold, 20 distinct 3-member ensembles give an empirical spread (gate G3, and
    the seed-sensitivity section)"""
    out = []
    for m in MATS:
        for arch in ARCHS:
            for k in ks:
                out.append(dict(id="lomo.%s.%s.m%02d.k%d" % (tag, arch, MI[m], k), kind="lomo",
                                variant=variant, arch=arch, subset="all", mat=m, member=k,
                                seed=101 * k, hp="v4", deps=[]))
    return out


# added 2026-11-03 after G3 failed marginally (hybrid dR2 -0.0306 vs tolerance 0.03)
write_manifest("25_seedrep", seedrep_jobs("released", "released") + seedrep_jobs("audited", "audited"))

# random split: the strain subset (Table 2, the comparison with the published GRU) on
# the data AS RELEASED, as the authors had it; the 'all' subset (Table 3) on audited
rand = []
for seed in range(3):
    for sub, variant in [("strain", "released"), ("all", "audited")]:
        for arch in ["hybrid", "cnnbigru", "gru", "cnn"]:
            rand.append(dict(id="rand.%s.%s.%s.s%d" % (variant, arch, sub, seed), kind="random",
                             variant=variant, arch=arch, subset=sub, member=0, seed=seed,
                             hp="v4", deps=[]))
write_manifest("30_rand", rand)

gmap = pd.read_csv(open(os.path.join(ROOT, "data", "audited", "group_material_map.csv"),
                        "r", encoding="utf-8"))
g2src = dict(zip(gmap.group, gmap.source))
src_of = tab_a.group.map(g2src)
assert src_of.notna().all()
multi = sorted(s for s in src_of.unique() if tab_a.mat[src_of == s].nunique() > 1)
assert len(multi) == 3, multi
loso = []
for si, s in enumerate(multi):
    for arch in ARCHS:
        for k in MEMBERS:
            loso.append(dict(id="loso.audited.%s.src%d.k%d" % (arch, si, k), kind="loso",
                             variant="audited", arch=arch, subset="all", source=s,
                             mats=sorted(tab_a.mat[src_of == s].unique().tolist()),
                             member=k, seed=101 * k, hp="v4", deps=[]))
write_manifest("40_loso_audited", loso)


def inner_folds(nfold):
    """per outer material: training materials split into nfold groups, greedy by
    test count (largest first, to the fold with the fewest tests; ties -> lowest
    index), material order fixed by MATS -> deterministic"""
    cnt = tab_a.mat.value_counts().to_dict()
    folds = {}
    for m in MATS:
        rest = sorted([x for x in MATS if x != m], key=lambda x: (-cnt[x], MI[x]))
        bins, load = [[] for _ in range(nfold)], [0] * nfold
        for x in rest:
            j = int(np.argmin(load))
            bins[j].append(x)
            load[j] += cnt[x]
        folds[m] = bins
    return folds


F3, F5 = inner_folds(3), inner_folds(5)
atomic_write_json(os.path.join(MAN, "inner_folds_deep.json"), F3)
atomic_write_json(os.path.join(MAN, "inner_folds_trees.json"), F5)

inner, refit = [], []
for m in MATS:
    for arch in ARCHS:
        ids = []
        for hp in HP_GRID:
            for f in range(3):
                jid = "inner.audited.%s.m%02d.%s.f%d" % (arch, MI[m], hp, f)
                ids.append(jid)
                inner.append(dict(id=jid, kind="inner", variant="audited", arch=arch, subset="all",
                                  mat=m, inner_fold=f, inner_mats=F3[m][f], member=0, seed=0,
                                  hp=hp, deps=[]))
        for k in MEMBERS:
            refit.append(dict(id="refit.audited.%s.m%02d.k%d" % (arch, MI[m], k), kind="refit",
                              variant="audited", arch=arch, subset="all", mat=m, member=k,
                              seed=101 * k, hp="selected", deps=ids,
                              reuse_if_v4="lomo.audited.%s.m%02d.k%d" % (arch, MI[m], k)))
write_manifest("50_inner_audited", inner)
write_manifest("60_refit_audited", refit)
write_manifest("70_e1b_nucorr", lomo_jobs("nucorr", "nucorr"))
# E3b: plasticity-corrected FS/SWT change only the hybrid's Ridge backbone inputs
write_manifest("75_e3b_plastic", [j for j in lomo_jobs("plastic", "plastic") if j["arch"] == "hybrid"])

# E10 (user-approved 2026-11-03 21:45): were the LOMO deep models under-trained?
# Member 0 (seed 0, same validation split as lomo.audited.*.k0) of both deep models,
# 3000 epochs, no early stopping. Last manifest = runs after everything else.
write_manifest("80_e10_long", [dict(j, id=j["id"].replace("lomo.audited.", "long.audited."), hp="v4_long")
                               for j in lomo_jobs("audited", "audited") if j["member"] == 0])

# E7 before the inner jobs, so its 20 long (3000-epoch) runs do not form a tail
import e7_gru
write_manifest("45_e7_gru", e7_gru.jobs())

allj = [l for f in sorted(os.listdir(MAN)) if f.endswith(".jsonl")
        for l in open(os.path.join(MAN, f), encoding="utf-8")]
ids = [json.loads(l)["id"] for l in allj]
assert len(ids) == len(set(ids)), "duplicate job ids"
print("total %d jobs, ids unique" % len(ids))
