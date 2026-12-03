# -*- coding: utf-8 -*-
"""Everything downstream of the corrected-properties arm (data/propcorr, option C 2026-11-04), in order, after the
510 GPU jobs (manifests/91_propcorr.jsonl) and cpu_propcorr.py (trees 01 + ablation 07) are finished.
Resumable: a step leaves out/post_propcorr_steps/<step>.json only after exit 0 and is skipped when rerun.
Outputs carry the suffix _propcorr (out/post, out/freq) or live in work/A1_propcorr and out/e9/*__propcorr;
the audited-arm files are never overwritten (assemble.py rewrites them byte-identically).
Usage: python post_propcorr.py        (any interpreter; each step runs in its own environment)
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = r"C:\runs\ijf_rev"
VENV = r"C:\paper1\.venv\Scripts\python.exe"
ANA = r"C:\Users\Newton\anaconda3\python.exe"
MK = os.path.join(ROOT, "out", "post_propcorr_steps")
LOG = os.path.join(ROOT, "logs", "post_propcorr.log")
AN = os.path.join(ROOT, "work", "A1_propcorr", "analysis")
P = {"IJF_ARM": "propcorr"}
STEPS = [
    ("assemble", VENV, ["assemble.py", "all"], {}),
    ("downstream", VENV, ["run_downstream.py", "A1_propcorr"], {}),
    ("seeds", VENV, ["post_seeds.py"], {}),
    ("loso_deep", VENV, ["post_loso_deep.py"], P),
    ("loso_trees", ANA, ["e5_trees_benchmark.py"], P),
    ("conformal", VENV, ["post_conformal.py", AN, "propcorr"], {}),
    ("partial_corr", VENV, ["post_partial_corr.py", AN, "propcorr"], {}),
    ("e3a", ANA, ["e3a_elastic.py"], P),
    ("classical_vs_ml", VENV, ["post_classical_vs_ml.py", "A1_propcorr", "propcorr"], P),
    ("freq", ANA, ["tab_freq.py"], P),
    ("e9_eval", VENV, ["e9_eval.py", "external"], {"IJF_E9_TRAIN": "propcorr"}),
    ("e9_eval_sens", VENV, ["e9_eval.py", "external_sens"], {"IJF_E9_TRAIN": "propcorr"}),
    ("compare", VENV, ["compare_arms.py"], {"IJF_CMP": "propcorr"}),
]


def say(m):
    line = "%s  %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), m)
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write(line)
    print(line, end="", flush=True)


def precheck():
    ids = [json.loads(l)["id"] for l in open(os.path.join(ROOT, "manifests", "91_propcorr.jsonl"), encoding="utf-8")]
    missing = [i for i in ids if not os.path.exists(os.path.join(ROOT, "out", "jobs", i + ".json"))]
    if missing:
        raise SystemExit("GPU jobs not finished: %d of %d missing" % (len(missing), len(ids)))
    for f in ("lomo_pred_tab.csv", "gap_results.csv", "ablation_results.csv"):
        if not os.path.exists(os.path.join(AN, f)):
            raise SystemExit("cpu_propcorr.py not finished: %s missing" % f)


def main():
    precheck()
    os.makedirs(MK, exist_ok=True)
    for name, py, args, env in STEPS:
        mk = os.path.join(MK, name + ".json")
        if os.path.exists(mk):
            say("%-16s skip (done)" % name)
            continue
        t0 = time.time()
        lg = os.path.join(ROOT, "logs", "pp_%s.log" % name)
        with open(lg, "w", encoding="utf-8") as fh:
            rc = subprocess.call([py, "-u"] + args, cwd=HERE, stdout=fh, stderr=subprocess.STDOUT,
                                 env=dict(os.environ, PYTHONIOENCODING="utf-8", **env))
        if rc != 0:
            say("%-16s FAILED rc=%d (see %s)" % (name, rc, lg))
            return 1
        tmp = mk + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(dict(status="ok", seconds=round(time.time() - t0, 1), log=lg), fh)
        os.replace(tmp, mk)
        say("%-16s ok (%.0f s)" % (name, time.time() - t0))
    say("ALL DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
