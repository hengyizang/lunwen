# -*- coding: utf-8 -*-
"""Full from-scratch rerun of the study2 pipeline after the unit fix (v4).
RESUMABLE and power-cut safe: every step checks its own outputs and is skipped
when complete; the deep jobs checkpoint per material / per seed inside
02_seq_models.py, so a restart continues where the cut happened.
Relaunch at any time with RESUME_v4.bat (or the logon task 'Study2_v4_resume').

1. backup of the previous (unit-bug) outputs -> _backup_v3_unitbug_2026-08-29/
2. 00 build dataset -> 01 tabular gap (+ per-test predictions)
3. 18 deep jobs in a 4-process pool (2 torch threads each, 8 CPUs)
4. assemble seq_results.csv (log only; 03 scores from per-test predictions)
5. 04 merge ens3 chunks -> 03 -> build_group_map -> 05 -> 06 -> 07 -> 08 -> 09 -> 10
Progress lines: STEP / JOB / DONE / SKIP / FAIL; last line '=== ALL DONE ===' or
'=== FAILED ... ==='. Everything is appended to logs_v4/driver.log.
"""
import os, sys, glob, shutil, time, subprocess, itertools
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
LOGD = os.path.join(HERE, "logs_v4"); os.makedirs(LOGD, exist_ok=True)
# pid written BEFORE the slow pandas import: the resume launcher treats the pid
# as a liveness fallback, and the old post-import write left a ~2 min window in
# which a second launcher saw no driver and could start a duplicate
with open(os.path.join(LOGD, "driver.pid"), "w") as fh:
    fh.write(str(os.getpid()))
import pandas as pd

DLOG = os.path.join(LOGD, "driver.log")
BACKUP = os.path.join(HERE, "_backup_v3_unitbug_2026-08-29")
os.environ["PYTHONIOENCODING"] = "utf-8"
T0 = time.time()

def say(msg):
    line = f"[{time.strftime('%H:%M')} +{(time.time()-T0)/60:6.1f} min] {msg}"
    print(line, flush=True)
    with open(DLOG, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")

def exists(*names):
    return all(os.path.exists(os.path.join(HERE, n)) and os.path.getsize(os.path.join(HERE, n)) > 0 for n in names)

def run(name, args, outputs=()):
    if outputs and exists(*outputs):
        say(f"SKIP {name} (outputs present)"); return
    log = os.path.join(LOGD, name + ".log")
    say(f"STEP {name} start")
    with open(log, "w", encoding="utf-8") as fh:
        rc = subprocess.call([PY] + args, cwd=HERE, stdout=fh, stderr=subprocess.STDOUT)
    if rc != 0:
        say(f"FAIL {name} (exit {rc}) see {log}")
        say(f"=== FAILED at {name} ===")
        raise SystemExit(1)
    say(f"DONE {name}")

say("=== driver start (resume-capable) ===")

# ------------------------------------------------------------ 1. backup (once)
marker = os.path.join(LOGD, ".backup_done")
# a lost/deleted marker must never sweep live v4 outputs into the backup dir:
# any deep checkpoint on disk proves the backup already happened
if not os.path.exists(marker) and glob.glob(os.path.join(HERE, "lomo_pred_*_c*.csv")):
    open(marker, "w").write("done (recreated: v4 outputs present)")
if not os.path.exists(marker):
    os.makedirs(BACKUP, exist_ok=True)
    moved = 0
    for pat in ["*.csv", "*.npz", "*.png", "*.tex"]:
        for f in glob.glob(os.path.join(HERE, pat)):
            shutil.move(f, os.path.join(BACKUP, os.path.basename(f))); moved += 1
    open(marker, "w").write("done")
    say(f"STEP backup: moved {moved} generated files to {os.path.basename(BACKUP)}")
else:
    say("SKIP backup (already done)")

# ------------------------------------------------------------ 2. dataset + tabular
run("00_build_dataset", ["00_build_dataset.py"], outputs=("dataset.npz", "dataset_tab.csv", "material_groups.csv"))
run("01_tabular_gap", ["01_tabular_gap.py"], outputs=("gap_results.csv", "lomo_by_material.csv", "rand_pred_tab.csv", "lomo_pred_tab.csv"))

# ------------------------------------------------------------ 3. deep jobs
tab = pd.read_csv(open(os.path.join(HERE, "dataset_tab.csv"), encoding="utf-8"))
mats = list(tab.material.str.strip().unique())          # 40 names, same order as 02
chunks = [mats[i::4] for i in range(4)]
# expected row counts, to reject torn-but-parseable checkpoints (power cut):
nmat = tab.material.str.strip().value_counts().to_dict()      # per material, subset all
n_all, n_strain = len(tab), int((tab.ctrl == "strain").sum())
nte = {"all": n_all - int(0.8 * n_all), "strain": n_strain - int(0.8 * n_strain)}

def pred_complete(path, key, want, counts=None):
    """True when the prediction file holds every value in `want` for column `key`
    with, when `counts` is given, at least the expected number of rows each --
    a power cut can leave a torn tail that still parses but is missing rows"""
    p = os.path.join(HERE, path)
    if not (os.path.exists(p) and os.path.getsize(p) > 0):
        return False
    try:
        # dropna first: a torn tail can leave a NaN-padded row that still
        # carries the mat/seed value and would otherwise inflate the count
        have = pd.read_csv(open(p, encoding="utf-8")).dropna()[key].value_counts().to_dict()
    except Exception:
        return False
    for w in want:
        if w not in have:
            return False
        if counts is not None and have[w] < counts.get(w, 0):
            return False
    return True

# 8 single-thread workers on the 8 logical CPUs (4 physical cores): small nets
# gain nothing from 2 threads each and the previous 4x2 layout oversubscribed
# the cores. Queue order = what the manuscript needs first.
WORKERS, THR = 8, "1"
jobs = []   # (name, args, completeness check)
for arch in ["cnnbigru", "hybrid"]:
    for k, ch in enumerate(chunks):
        jobs.append((f"lomo_{arch}_ens3_c{k}",
                     ["02_seq_models.py", "--arch", arch, "--protocol", "lomo", "--subset", "all",
                      "--ensemble", "3", "--mats", "|".join(ch), "--tag", f"_c{k}", "--threads", THR],
                     lambda arch=arch, k=k, ch=ch: pred_complete(f"lomo_pred_{arch}-ens3_all_c{k}.csv", "mat", ch, counts=nmat)))
for arch, sub in [("gru", "strain"), ("cnn", "strain"), ("cnnbigru", "strain"), ("hybrid", "strain"),
                  ("cnnbigru", "all"), ("hybrid", "all"), ("gru", "all"), ("cnn", "all")]:
    jobs.append((f"random_{arch}_{sub}",
                 ["02_seq_models.py", "--arch", arch, "--protocol", "random", "--subset", sub,
                  "--seeds", "3", "--tag", f"_r_{arch}_{sub}", "--threads", THR],
                 lambda arch=arch, sub=sub: pred_complete(f"rand_pred_{arch}_{sub}.csv", "seed", [0, 1, 2],
                                                          counts={s: nte[sub] for s in (0, 1, 2)})))
# single-seed LOMO only for the CNN-BiGRU (the seed-instability finding); the
# hybrid single-seed run is not reported and is dropped to save ~8 h of CPU.
# Chunked like the ensembles so it does not become a 40-fold serial tail.
for k, ch in enumerate(chunks):
    jobs.append((f"lomo_cnnbigru_single_c{k}",
                 ["02_seq_models.py", "--arch", "cnnbigru", "--protocol", "lomo", "--subset", "all",
                  "--mats", "|".join(ch), "--tag", f"_c{k}", "--threads", THR],
                 lambda k=k, ch=ch: pred_complete(f"lomo_pred_cnnbigru_all_c{k}.csv", "mat", ch, counts=nmat)))

todo = [(n, a) for n, a, done in jobs if not done()]
say(f"STEP deep: {len(jobs)} jobs, {len(jobs) - len(todo)} already complete, {len(todo)} to run, pool of {WORKERS}")

def job(name, args):
    log = os.path.join(LOGD, name + ".log")
    t = time.time()
    with open(log, "a", encoding="utf-8") as fh:          # append: keeps the pre-cut log
        fh.write(f"\n===== (re)start {time.strftime('%Y-%m-%d %H:%M')} =====\n"); fh.flush()
        rc = subprocess.call([PY] + args, cwd=HERE, stdout=fh, stderr=subprocess.STDOUT)
    return name, rc, (time.time() - t) / 60

failed = []
if todo:
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = [ex.submit(job, n, a) for n, a in todo]
        for f in as_completed(futs):
            name, rc, mins = f.result()
            say(f"JOB {name} {'ok' if rc == 0 else 'FAIL rc=%d' % rc} ({mins:.0f} min)")
            if rc != 0:
                failed.append(name)
if failed:
    say(f"=== FAILED in deep jobs: {failed} ===")
    raise SystemExit(1)

# ------------------------------------------------------------ 4. collect seq_results (log only)
def read_csv_safe(p):
    """None for a missing/blank/torn file -- a power cut mid-write must not
    wedge the driver here (seq_results is a log; 03 scores from per-test preds)"""
    if not (os.path.exists(p) and os.path.getsize(p) > 0):
        return None
    try:
        return pd.read_csv(open(p, encoding="utf-8"))
    except Exception as e:
        say("WARN unreadable %s (%s) -- skipped" % (os.path.basename(p), e))
        return None

main = os.path.join(HERE, "seq_results.csv")
frames, used = [], []
for p in sorted(glob.glob(os.path.join(HERE, "seq_results_r_*.csv"))):
    f = read_csv_safe(p)
    if f is not None:
        frames.append(f); used.append(p)
mf = read_csv_safe(main)
if mf is not None:
    frames.append(mf)
if frames:
    allr = pd.concat(frames, ignore_index=True).drop_duplicates(subset=["arch", "protocol", "subset", "seed"])
    allr.to_csv(open(main, "w", encoding="utf-8", newline=""), index=False)
    for p in used:
        os.remove(p)
    say(f"STEP seq_results.csv assembled: {len(allr)} rows")

# ------------------------------------------------------------ 5. downstream (always re-run; fast)
run("04_merge_cnnbigru_single", ["04_merge_ensemble.py", "cnnbigru"])      # 4 single-seed chunks -> lomo_pred_cnnbigru_all.csv
run("04_merge_cnnbigru", ["04_merge_ensemble.py", "cnnbigru-ens3"])
run("04_merge_hybrid", ["04_merge_ensemble.py", "hybrid-ens3"])
run("03_aggregate", ["03_aggregate.py"])
run("build_group_map", ["build_group_map.py"])
run("05_conformal", ["05_conformal.py"])
run("06_paired_bootstrap", ["06_paired_bootstrap.py"])
run("07_ablation", ["07_ablation.py"])
run("08_stratified", ["08_stratified.py"])
run("09_fig_strat", ["09_fig_strat.py"])
run("10_check_defects", ["10_check_defects.py"])

rf = pd.read_csv(open(os.path.join(HERE, "results_final.csv"), encoding="utf-8"))
say("results_final.csv (audited):\n" + rf.to_string(index=False))
say("=== ALL DONE ===")
