# -*- coding: utf-8 -*-
"""CPU lane of the v5 revision (v4 environment: Python 3.7, XGBoost 1.6.2).

Steps run in order; each leaves an atomic marker out/cpu_steps/<step>.json only
after it succeeded, so after a power cut finished steps are skipped and an
interrupted step reruns from its start (each is deterministic) or, for the long
nested-tuning step, from its last finished outer fold.

  g4_released     work/A0_released: v4 01_tabular_gap.py -> outputs must be
                  byte-identical to v4 (gate G4)
  tab_audited     work/A1_audited : 01_tabular_gap.py, 07_ablation.py
  tab_nucorr      work/A1_nucorr  : 01_tabular_gap.py (E1b, tabular)
  freq            E8 loading-frequency sensitivity (tab_freq.py)
  nested_trees    E2 nested LOMO + nested random split for Ridge/RF/XGBoost
Exit 0 when all steps are done (guard writes DONE); non-zero on a failure.
"""
import filecmp
import glob
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v5common as C

ROOT = C.ROOT
V4 = os.path.join(ROOT, "v4code")
WORK = os.path.join(ROOT, "work")
STEPS = os.path.join(ROOT, "out", "cpu_steps")
LOGS = os.path.join(ROOT, "logs")
for d in (WORK, STEPS, LOGS, os.path.join(ROOT, "out", "gates")):
    os.makedirs(d, exist_ok=True)
PY = sys.executable


def say(msg):
    line = "%s cpu  %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), msg)
    with open(os.path.join(LOGS, "lane_cpu.log"), "a", encoding="utf-8") as fh:
        fh.write(line)
    print(line, end="", flush=True)


def done(step):
    m = C.read_json(os.path.join(STEPS, step + ".json"))
    return bool(m) and m.get("status") == "ok"


def mark(step, **info):
    info.update(status="ok", finished=time.strftime("%Y-%m-%dT%H:%M:%S"))
    C.atomic_write_json(os.path.join(STEPS, step + ".json"), info)


# only the analysis scripts the downstream needs; the v4 folder also holds scripts
# that rewrite main.tex, the Zenodo zip and the submitted Overleaf zip, which must
# never be runnable from a work folder (00 and 02 are copied as source: 16 and 15 exec them)
SCRIPTS = ["01_tabular_gap.py", "03_aggregate.py", "05_conformal.py", "06_paired_bootstrap.py",
           "06b_bootstrap_material_cluster.py", "07_ablation.py", "08_stratified.py", "09_fig_strat.py",
           "11_loso_ood.py", "12_decile_null.py", "14_fig_extra.py", "16_nu_sensitivity.py",
           "17_fig_ablation.py", "audit.py", "00_build_dataset.py", "02_seq_models.py", "15_gru_protocol.py"]


def make_workdir(name, variant):
    """work/<name>/analysis: the needed v4 scripts + the variant's data files;
    work/<name>/paper/figures exists so 14 and 17 write there, not to OneDrive"""
    d = os.path.join(WORK, name, "analysis")
    os.makedirs(d, exist_ok=True)
    os.makedirs(os.path.join(WORK, name, "paper", "figures"), exist_ok=True)
    for f in SCRIPTS:
        shutil.copyfile(os.path.join(V4, f), os.path.join(d, f))
    # v5 audit rule (15 records): every arm is scored on the same 1152 tests
    shutil.copyfile(os.path.join(C.DATA, "audit_v5.py"), os.path.join(d, "audit.py"))
    for f in ("dataset.npz", "dataset_tab.csv", "material_groups.csv", "group_material_map.csv"):
        shutil.copyfile(os.path.join(C.DATA, variant, f), os.path.join(d, f))
    return d


def run_script(workdir, script, log_name):
    log = os.path.join(LOGS, log_name)
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    with open(log, "w", encoding="utf-8") as fh:
        rc = subprocess.call([PY, "-u", script], cwd=workdir, stdout=fh, stderr=subprocess.STDOUT, env=env)
    if rc != 0:
        raise RuntimeError("%s in %s exited %d (see %s)" % (script, workdir, rc, log))


def step_g4():
    """01_tabular_gap.py on the released data must reproduce v4: the summary table
    byte-identical, XGBoost and Ridge predictions bit-identical, random-forest
    predictions within 1e-12 (scikit-learn sums the trees across n_jobs=4 threads
    in completion order, which moves the last bits; measured max 6e-15)"""
    import pandas as pd
    d = make_workdir("A0_released", "released")
    run_script(d, "01_tabular_gap.py", "cpu_g4_01.log")
    res = dict(gap_results_byte_identical=filecmp.cmp(os.path.join(d, "gap_results.csv"),
                                                       os.path.join(V4, "gap_results.csv"), shallow=False))
    ok = res["gap_results_byte_identical"]
    for f, keys in [("lomo_pred_tab.csv", ["model", "subset", "file"]),
                    ("rand_pred_tab.csv", ["model", "subset", "seed", "file"])]:
        a = pd.read_csv(open(os.path.join(d, f), encoding="utf-8"), float_precision="round_trip")
        v = pd.read_csv(open(os.path.join(V4, f), encoding="utf-8"), float_precision="round_trip")
        if not a[keys].equals(v[keys]) or not (a.y.values == v.y.values).all():
            ok = False
            res[f] = "rows/keys/y differ"
            continue
        for m in sorted(a.model.unique()):
            dm = float((a.yp[a.model == m] - v.yp[v.model == m].values).abs().max())
            res["%s|%s" % (f, m)] = dm
            ok &= (dm == 0.0) if m != "RandomForest" else (dm <= 1e-12)
    res["G4"] = "PASS" if ok else "FAIL"
    C.atomic_write_json(os.path.join(ROOT, "out", "gates", "G4.json"), res)
    if not ok:
        raise RuntimeError("gate G4 FAILED: %s" % res)
    return res


def step_tab(name, variant, scripts):
    d = make_workdir(name, variant)
    for s in scripts:
        run_script(d, s, "cpu_%s_%s.log" % (name, s.split(".")[0]))
    return dict(workdir=d, scripts=scripts)


def step_py(script, log_name):
    log = os.path.join(LOGS, log_name)
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    with open(log, "a", encoding="utf-8") as fh:
        rc = subprocess.call([PY, "-u", os.path.join(HERE, script)], cwd=HERE, stdout=fh,
                             stderr=subprocess.STDOUT, env=env)
    if rc != 0:
        raise RuntimeError("%s exited %d (see %s)" % (script, rc, log))
    return dict(script=script)


PLAN = [
    ("g4_released", step_g4),
    ("tab_audited", lambda: step_tab("A1_audited", "audited", ["01_tabular_gap.py", "07_ablation.py"])),
    ("tab_nucorr", lambda: step_tab("A1_nucorr", "nucorr", ["01_tabular_gap.py"])),
    ("tab_plastic", lambda: step_tab("A1_plastic", "plastic", ["01_tabular_gap.py", "07_ablation.py"])),
    ("freq", lambda: step_py("tab_freq.py", "cpu_freq.log")),
    ("nested_trees", lambda: step_py("tab_nested.py", "cpu_nested.log")),
]


STOPS = [os.path.join(ROOT, "STOP"), os.environ.get("IJF_GUARD_STOP", r"C:\runs\ijf_cpu\STOP")]
MAX_FAIL = 2


def n_fail(step):
    return len(glob.glob(os.path.join(STEPS, step + ".fail.*")))


def main():
    """steps are independent: a failing step is recorded and the next one runs;
    a step that failed MAX_FAIL times is set aside. Exit 0 = all done; 1 = some step
    failed but may be retried (guard relaunches); 6 = everything left is set aside."""
    say("start (python %s)" % PY)
    retry = False
    for name, fn in PLAN:
        if any(os.path.exists(s) for s in STOPS):
            say("STOP file present: exiting")
            return 4
        if done(name):
            say("skip %s (done)" % name)
            continue
        if n_fail(name) >= MAX_FAIL:
            say("skip %s (set aside after %d failures)" % (name, MAX_FAIL))
            continue
        say("step %s start" % name)
        t0 = time.time()
        try:
            info = fn() or {}
        except Exception as e:
            C.atomic_write_text(os.path.join(STEPS, "%s.fail.%d" % (name, int(time.time()))), repr(e))
            say("step %s FAILED (%d/%d): %s" % (name, n_fail(name), MAX_FAIL, e))
            retry = True
            continue
        mark(name, seconds=round(time.time() - t0, 1), **info)
        say("step %s done (%.0f s)" % (name, time.time() - t0))
    left = [n for n, _ in PLAN if not done(n)]
    if not left:
        say("all steps done")
        return 0
    if retry and any(n_fail(n) < MAX_FAIL for n in left):
        say("steps not done yet: %s (will be retried)" % left)
        return 1
    say("steps set aside: %s" % left)
    return 6


if __name__ == "__main__":
    sys.exit(main())
