# -*- coding: utf-8 -*-
"""Assemble finished GPU jobs into the v4 deep-prediction file contract, per work
folder, and evaluate gate G3. Safe to rerun; writes atomically; refuses to write a
file whose jobs are not all done.

Contract (dependency audit, logs/dependency_check.md section 3):
  lomo_pred_<arch>-ens3_all.csv  file,mat,y,yp; one row per test of the folder's
                                 dataset_tab.csv, all 40 materials, yp = mean of members
                                 0..2 (same summation order as 02_seq_models), y copied
  lomo_pred_cnnbigru_all.csv     single-seed LOMO = member 0
  rand_pred_<arch>_<sub>.csv     seed,file,mat,y,yp (audited only)
  no other columns, no NaN, no duplicate files

Folders: A0_released (released), A1_audited (audited), A1_nucorr (nucorr),
A1_tuned (audited data, refit jobs as the -ens3 files).
Usage: assemble.py [g3|all]
"""
import json
import os
import shutil
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WORK = os.path.join(C.ROOT, "work")
V4 = os.path.join(C.ROOT, "v4code")
sys.path.insert(0, C.DATA)
from audit_v5 import audited_mask          # 15 records: all arms scored on the same 1152 tests

MAN = os.path.join(C.ROOT, "manifests")
JOBS = {}
for f in sorted(os.listdir(MAN)):
    if f.endswith(".jsonl"):
        for l in open(os.path.join(MAN, f), encoding="utf-8"):
            j = json.loads(l)
            JOBS[j["id"]] = j
MATS = list(C.load_variant("released")[0].mat.unique())
MI = {m: i for i, m in enumerate(MATS)}


def folder(name, variant):
    d = os.path.join(WORK, name, "analysis")
    os.makedirs(d, exist_ok=True)
    return d


def collect(ids):
    missing = [i for i in ids if not C.job_done(i)]
    if missing:
        return None, missing
    return [C.read_job(i) for i in ids], []


def assemble_lomo(variant, prefix, arch, members=(0, 1, 2)):
    """per-test mean over members, in the folder's dataset_tab order"""
    tab, _, y = C.load_variant(variant)
    per_member = []
    for k in members:
        ids = ["%s.%s.m%02d.k%d" % (prefix, arch, MI[m], k) for m in MATS]
        parts, missing = collect(ids)
        if missing:
            return None, missing
        p = pd.concat(parts, ignore_index=True).set_index("file")
        assert p.index.is_unique and len(p) == len(tab), (prefix, arch, k, len(p), len(tab))
        per_member.append(p.loc[tab.file.values, "yp"].values.astype(np.float64))
    yp = np.mean(per_member, axis=0) if len(per_member) > 1 else per_member[0]
    out = pd.DataFrame(dict(file=tab.file.values, mat=tab.mat.values, y=y, yp=yp))
    check_contract(out, tab, y)
    return out, []


def check_contract(out, tab, y):
    assert list(out.columns) == ["file", "mat", "y", "yp"]
    assert len(out) == len(tab) and out.file.is_unique and out.mat.nunique() == 40
    assert not out.isna().any().any()
    assert np.array_equal(out.y.values, y)


def write(d, name, df):
    C.atomic_write_text(os.path.join(d, name), C.df_to_csv_text(df))
    print("  wrote %s (%d rows)" % (os.path.join(os.path.basename(os.path.dirname(d)), name), len(df)))


def r2_aud(df):
    m = np.asarray(audited_mask(df.file), dtype=bool)
    yy, pp = df.y.values[m], df.yp.values[m]
    return float(1 - np.sum((yy - pp) ** 2) / np.sum((yy - yy.mean()) ** 2)), int(m.sum())


def gate_g3():
    res, fails = {}, []
    tol = {"hybrid": 0.03, "cnnbigru": 0.05}
    for arch in ("hybrid", "cnnbigru"):
        gpu, missing = assemble_lomo("released", "lomo.released", arch)
        if missing:
            print("G3: %s not complete (%d jobs missing)" % (arch, len(missing)))
            return None
        v4 = pd.read_csv(open(os.path.join(V4, "lomo_pred_%s-ens3_all.csv" % arch), encoding="utf-8"),
                         float_precision="round_trip")
        r_gpu, n = r2_aud(gpu)
        r_v4, _ = r2_aud(v4)
        res[arch] = dict(R2_gpu=round(r_gpu, 4), R2_v4_cpu=round(r_v4, 4), dR2=round(r_gpu - r_v4, 4), n_eval=n,
                         tolerance=tol[arch])
        if abs(r_gpu - r_v4) > tol[arch]:
            fails.append("%s dR2 %.4f > %.2f" % (arch, r_gpu - r_v4, tol[arch]))
    rank_ok = (res["hybrid"]["R2_gpu"] > res["cnnbigru"]["R2_gpu"]) == (res["hybrid"]["R2_v4_cpu"] > res["cnnbigru"]["R2_v4_cpu"])
    if not rank_ok:
        fails.append("hybrid/CNN-BiGRU ranking changed")
    res["G3"] = "PASS" if not fails else "FAIL: " + "; ".join(fails)
    os.makedirs(os.path.join(C.ROOT, "out", "gates"), exist_ok=True)
    gp = os.path.join(C.ROOT, "out", "gates", "G3.json")
    old = C.read_json(gp) or {}          # keep post_seeds.py's statistical_resolution / G3_final
    old.update(res)
    C.atomic_write_json(gp, old)
    print("G3:", json.dumps(res, indent=1))
    return res


def assemble_all():
    plan = [("A0_released", "released", "lomo.released"), ("A1_audited", "audited", "lomo.audited"),
            ("A1_nucorr", "nucorr", "lomo.nucorr"), ("A1_tuned", "audited", "refit.audited"),
            ("A1_propcorr", "propcorr", "lomo.propcorr")]          # corrected properties, option C 2026-11-04
    for name, variant, prefix in plan:
        d = folder(name, variant)
        print("[%s]" % name)
        for arch in ("hybrid", "cnnbigru"):
            out, missing = assemble_lomo(variant, prefix, arch)
            if missing:
                print("  %s-ens3: %d jobs missing, not written" % (arch, len(missing)))
                continue
            write(d, "lomo_pred_%s-ens3_all.csv" % arch, out)
        # single-seed CNN-BiGRU = member 0 (for A1_tuned: refit member 0, added 2026-11-04
        # when E2 failed its rule and the tuned arm needed the full v4 file set)
        out, missing = assemble_lomo(variant, prefix, "cnnbigru", members=(0,))
        if not missing:
            write(d, "lomo_pred_cnnbigru_all.csv", out)
        if name == "A1_audited":
            write_rand(d)
        if name == "A1_propcorr":
            write_rand(d, all_variant="propcorr")
    # E3b: plasticity-corrected FS/SWT enter only the hybrid's Ridge backbone, so the
    # CNN-BiGRU files (sequences + 6 properties, no FS/SWT) are the audited ones
    d = folder("A1_plastic", "plastic")
    print("[A1_plastic]")
    out, missing = assemble_lomo("plastic", "lomo.plastic", "hybrid")
    if missing:
        print("  hybrid-ens3: %d jobs missing, not written" % len(missing))
    else:
        write(d, "lomo_pred_hybrid-ens3_all.csv", out)
    for arch, members, fname in (("cnnbigru", (0, 1, 2), "lomo_pred_cnnbigru-ens3_all.csv"),
                                 ("cnnbigru", (0,), "lomo_pred_cnnbigru_all.csv")):
        out, missing = assemble_lomo("audited", "lomo.audited", arch, members=members)
        if not missing:
            tab_p, _, y_p = C.load_variant("plastic")
            assert list(tab_p.file) == list(out.file) and np.array_equal(y_p, out.y.values)
            write(d, fname, out)


def write_rand(d, all_variant="audited"):
    """random-split files (Table 2 strain on released, Table 3 all on the arm's own data: audited, or propcorr
    for A1_propcorr; Table 2 stays on the released data by design, it reproduces the published setting)"""
    for arch in ("hybrid", "cnnbigru", "gru", "cnn"):
        for sub, rv in (("strain", "released"), ("all", all_variant)):
            ids = ["rand.%s.%s.%s.s%d" % (rv, arch, sub, s) for s in range(3)]
            parts, missing = collect(ids)
            if missing:
                print("  rand %s %s: %d missing" % (arch, sub, len(missing)))
                continue
            df = pd.concat([p.assign(seed=s)[["seed", "file", "mat", "y", "yp"]]
                            for s, p in enumerate(parts)], ignore_index=True)
            write(d, "rand_pred_%s_%s.csv" % (arch, sub), df)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("g3", "all"):
        gate_g3()
    if what in ("all", "assemble"):
        assemble_all()
