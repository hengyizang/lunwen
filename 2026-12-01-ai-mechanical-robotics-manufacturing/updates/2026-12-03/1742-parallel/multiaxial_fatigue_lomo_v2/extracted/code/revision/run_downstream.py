# -*- coding: utf-8 -*-
"""Run the v4 downstream analysis scripts in a work folder, in the dependency order
of logs/dependency_check.md section 2 (serial lane), in the v4 environment
(Anaconda base, Python 3.7). Usage: run_downstream.py <work folder> [...]

Power-cut safe: a step leaves out/downstream/<folder>/<step>.json only after exit 0,
recording the MD5 of the deep prediction files it ran on; a step is skipped only if
its marker exists AND those inputs are unchanged. 15 (GRU protocol, replaced by E7)
and 16 (nu sensitivity, replaced by E1b; see dependency_check C1) are not run.
"""
import glob
import hashlib
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v5common as C

ROOT = C.ROOT
WORK = os.path.join(ROOT, "work")
LOGS = os.path.join(ROOT, "logs")
PY = r"C:\Users\Newton\anaconda3\python.exe"          # v4 environment (01/07/08/11 trees)
STEPS = ["01_tabular_gap.py", "08_stratified.py", "09_fig_strat.py", "03_aggregate.py", "05_conformal.py",
         "06_paired_bootstrap.py", "06b_bootstrap_material_cluster.py", "11_loso_ood.py",
         "12_decile_null.py", "07_ablation.py", "14_fig_extra.py", "17_fig_ablation.py"]
# A1_tuned (E2 nested arm, make_tuned.py): 01 would retrain UNTUNED trees over the tuned
# lomo_pred_tab.csv, and the ablation (07, 17) stays a v4-setting analysis on A1_audited
SKIP = {"A1_tuned": {"01_tabular_gap.py", "07_ablation.py", "17_fig_ablation.py"}}


def inputs_md5(d):
    h = hashlib.md5()
    for f in sorted(glob.glob(os.path.join(d, "lomo_pred_*.csv")) + glob.glob(os.path.join(d, "rand_pred_*.csv"))
                    + [os.path.join(d, "dataset_tab.csv")]):
        if os.path.basename(f) in ("lomo_pred_tab.csv", "rand_pred_tab.csv"):
            continue                                   # produced by 01 itself
        h.update(os.path.basename(f).encode())
        with open(f, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()


def run(folder):
    d = os.path.join(WORK, folder, "analysis")
    mk = os.path.join(ROOT, "out", "downstream", folder)
    os.makedirs(mk, exist_ok=True)
    os.makedirs(os.path.join(WORK, folder, "paper", "figures"), exist_ok=True)
    for f in ("lomo_pred_hybrid-ens3_all.csv", "lomo_pred_cnnbigru-ens3_all.csv", "dataset_tab.csv",
              "group_material_map.csv", "audit.py"):
        if not os.path.exists(os.path.join(d, f)):
            raise SystemExit("%s: missing %s" % (folder, f))
    sig = inputs_md5(d)
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    for s in STEPS:
        if s in SKIP.get(folder, ()):
            print("%s %-36s skip (not run for this arm)" % (folder, s))
            continue
        m = C.read_json(os.path.join(mk, s + ".json"))
        if s == "01_tabular_gap.py" and os.path.exists(os.path.join(d, "lomo_pred_tab.csv")) \
                and os.path.exists(os.path.join(d, "gap_results.csv")):
            print("%s %-36s skip (01 outputs present from the CPU lane)" % (folder, s))
            continue
        if m and m.get("status") == "ok" and m.get("inputs_md5") == sig:
            print("%s %-36s skip (done)" % (folder, s))
            continue
        t0 = time.time()
        log = os.path.join(LOGS, "ds_%s_%s.log" % (folder, s.split(".")[0]))
        with open(log, "w", encoding="utf-8") as fh:
            rc = subprocess.call([PY, "-u", s], cwd=d, stdout=fh, stderr=subprocess.STDOUT, env=env)
        if rc != 0:
            print("%s %-36s FAILED rc=%d (see %s)" % (folder, s, rc, log))
            return 1
        C.atomic_write_json(os.path.join(mk, s + ".json"),
                            dict(status="ok", inputs_md5=sig, seconds=round(time.time() - t0, 1),
                                 finished=time.strftime("%Y-%m-%dT%H:%M:%S")))
        print("%s %-36s ok (%.0f s)" % (folder, s, time.time() - t0), flush=True)
    return 0


if __name__ == "__main__":
    rc = 0
    for f in sys.argv[1:]:
        rc |= run(f)
    sys.exit(rc)
