# -*- coding: utf-8 -*-
"""One GPU worker of the v5 lane. Several run side by side (lane_gpu.py).

Power-cut safety:
  - a job is claimed by creating claims/<id>.claim exclusively (O_EXCL); the claim
    holds the worker's pid AND process creation time, so after a cut or crash a
    claim of a dead process is recognised at once (pid reuse cannot fool it);
  - results are written atomically, the JSON marker last (v5common.write_job);
    a missing or unreadable marker means "not done", so a torn job just reruns;
  - a job that raises is recorded in failed/ and retried once by any worker; after
    MAX_FAIL failures it is set aside (never blocks the queue) and reported;
  - a STOP file makes the worker exit (code 4) after the current job.
Order: own partition (global index % nworkers == rank) first, then other workers'
unclaimed jobs from the END of the queue. Exit 0 when every job is done or set aside.
"""
import argparse
import ctypes
import ctypes.wintypes as wt
import glob
import json
import os
import re
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

ap = argparse.ArgumentParser()
ap.add_argument("--rank", type=int, required=True)
ap.add_argument("--nworkers", type=int, required=True)
ap.add_argument("--device", default="cuda")
ap.add_argument("--threads", type=int, default=1)
ap.add_argument("--only", default="", help="comma-separated job ids (smoke tests)")
ap.add_argument("--max-jobs", type=int, default=0, help="exit 3 after this many jobs (tests)")
args = ap.parse_args()

torch = C.setup_torch(args.device, args.threads)
if args.device == "cuda" and not torch.cuda.is_available():
    print("FATAL: CUDA requested but not available; refusing to fall back to CPU", flush=True)
    sys.exit(2)
import numpy as np
import pandas as pd

MAN = os.path.join(C.ROOT, "manifests")
CLAIMS = os.path.join(C.ROOT, "claims")
FAILED = os.path.join(C.ROOT, "failed")
DEVFAULT = os.path.join(FAILED, "device_faults")
LOGS = os.path.join(C.ROOT, "logs")
# the guard's STOP (C:\runs\ijf_gpu\STOP) and the run's STOP are both honoured
STOPS = [os.path.join(C.ROOT, "STOP"), os.environ.get("IJF_GUARD_STOP", r"C:\runs\ijf_gpu\STOP")]
for d in (C.OUT, CLAIMS, FAILED, DEVFAULT, LOGS):
    os.makedirs(d, exist_ok=True)
MAX_FAIL = 2
MAX_SET_ASIDE = 20          # more than this is systemic: exit 6 (not DONE)
MAX_CONSEC_FAIL = 3         # circuit breaker: restart the process (fresh CUDA context)
CLAIM_MAX_AGE = 3 * 3600    # a live claim older than this belongs to a hung worker
PID = os.getpid()
EXIT_DEVICE = 5
DEVICE_ERR = re.compile(r"CUDA|cuDNN|CUBLAS|cublas|device-side|AcceleratorError|out of memory|"
                        r"driver|NVML|illegal memory", re.I)

# ------------------------------------------------------------------ process identity
k32 = ctypes.WinDLL("kernel32", use_last_error=True)
k32.OpenProcess.restype = wt.HANDLE
k32.OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
k32.GetProcessTimes.argtypes = [wt.HANDLE] + [ctypes.POINTER(wt.FILETIME)] * 4
k32.GetExitCodeProcess.argtypes = [wt.HANDLE, ctypes.POINTER(wt.DWORD)]
k32.CloseHandle.argtypes = [wt.HANDLE]


def proc_ctime(pid):
    """creation time of a RUNNING process, or None"""
    h = k32.OpenProcess(0x1000, False, int(pid))      # QUERY_LIMITED_INFORMATION
    if not h:
        return None
    try:
        code = wt.DWORD()
        if not k32.GetExitCodeProcess(h, ctypes.byref(code)) or code.value != 259:  # STILL_ACTIVE
            return None
        c, e, k, u = wt.FILETIME(), wt.FILETIME(), wt.FILETIME(), wt.FILETIME()
        if not k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u)):
            return None
        return (c.dwHighDateTime << 32) | c.dwLowDateTime
    finally:
        k32.CloseHandle(h)


CTIME = proc_ctime(PID)


def log(msg):
    line = "%s w%d pid%d  %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), args.rank, PID, msg)
    with open(os.path.join(LOGS, "gpu_w%d.log" % args.rank), "a", encoding="utf-8") as fh:
        fh.write(line)
    print(line, end="", flush=True)


# ------------------------------------------------------------------ claims
def claim_path(jid):
    return os.path.join(CLAIMS, jid + ".claim")


def claim_is_live(c):
    if not c or "pid" not in c or "ctime" not in c:
        return False
    return proc_ctime(c["pid"]) == c["ctime"]


def try_claim(jid):
    p = claim_path(jid)
    for _ in range(2):
        try:
            fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            c = C.read_json(p)
            try:
                age = time.time() - os.path.getmtime(p)
            except OSError:
                continue                             # vanished: retry the create
            if c is None:
                # empty/torn: a claimant may be writing it this instant -> stale only
                # when clearly old, or dated in the future (clock jumped back after a cut)
                if -120 < age < 120:
                    return False
            elif c.get("pid") == PID and c.get("ctime") == CTIME:
                return True
            elif claim_is_live(c) and age < CLAIM_MAX_AGE:
                return False
            # stale (dead or hung claimant): delete only if it is still the SAME
            # claim we judged, so a fresh claim of another worker is never removed
            if C.read_json(p) == c:
                try:
                    os.remove(p)
                except OSError:
                    pass
            continue
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(dict(pid=PID, ctime=CTIME, rank=args.rank, t=time.strftime("%Y-%m-%dT%H:%M:%S")), fh)
            fh.flush()
            os.fsync(fh.fileno())
        return True
    return False


def release(jid):
    try:
        os.remove(claim_path(jid))
    except OSError:
        pass


def n_failures(jid):
    return len(glob.glob(os.path.join(FAILED, glob.escape(jid) + "__*.txt")))


# ------------------------------------------------------------------ manifests
_man_cache = {}


def load_jobs():
    jobs = []
    for f in sorted(glob.glob(os.path.join(MAN, "*.jsonl"))):
        st = os.stat(f).st_mtime
        if f not in _man_cache or _man_cache[f][0] != st:
            with open(f, "r", encoding="utf-8") as fh:
                _man_cache[f] = (st, [json.loads(l) for l in fh if l.strip()])
        jobs.extend(_man_cache[f][1])
    if args.only:
        want = set(args.only.split(","))
        jobs = [j for j in jobs if j["id"] in want]
    return jobs


# ------------------------------------------------------------------ job execution
def select_hp(job):
    """best config by pooled inner RMSE over the 3 inner folds (ties -> grid order)"""
    rmse = {}
    for hp in C.HP_GRID:
        parts = [C.read_job(d) for d in job["deps"] if ".%s.f" % hp in d]
        p = pd.concat(parts, ignore_index=True)
        rmse[hp] = float(np.sqrt(np.mean((p.y.values - p.yp.values) ** 2)))
    best = min(C.HP_GRID, key=lambda h: (rmse[h], C.HP_GRID.index(h)))
    return best, rmse


def run_job(job):
    kind = job["kind"]
    inj = os.environ.get("IJF_INJECT_DEVICE_FAULT", "")    # tests only
    if inj and job["id"] == inj and not glob.glob(os.path.join(DEVFAULT, "*_" + glob.escape(inj) + ".txt")):
        raise RuntimeError("CUDA error: injected test fault")
    if kind == "e7":                                  # GRU gap decomposition (e7_gru.py)
        import e7_gru
        t0 = time.time()
        pred, info = e7_gru.run_config(torch, args.device, job["step"], job["seed"])
        meta = {k: v for k, v in job.items() if k != "deps"}
        meta.update(job_id=job["id"], device=args.device, torch=torch.__version__,
                    gpu=(torch.cuda.get_device_name(0) if args.device == "cuda" else ""),
                    rank=args.rank, pid=PID, wall_s=round(time.time() - t0, 2), **info)
        return pred, meta
    d, Xs, y = C.subset(job["variant"], job["subset"])
    extra = {}
    if kind in ("lomo", "refit"):
        te = (d.mat == job["mat"]).values
        tr = ~te
    elif kind == "loso":
        te = d.mat.isin(job["mats"]).values
        tr = ~te
    elif kind == "inner":
        outer = (d.mat == job["mat"]).values
        te = d.mat.isin(job["inner_mats"]).values
        tr = ~outer & ~te
    elif kind == "random":
        rng = np.random.RandomState(job["seed"])
        idx = rng.permutation(len(d))
        tr = np.zeros(len(d), bool)
        tr[idx[:int(0.8 * len(d))]] = True
        te = ~tr
    else:
        raise ValueError(kind)
    hp = job["hp"]
    if kind == "refit":
        hp, inner_rmse = select_hp(job)
        extra.update(selected_hp=hp, inner_rmse=inner_rmse)
        if hp == "lr0.001_w1_dp0.15" and C.job_done(job["reuse_if_v4"]):
            src = job["reuse_if_v4"]
            pred = C.read_job(src)
            smeta = C.read_json(C.job_paths(src)[1]) or {}
            meta = {k: v for k, v in job.items() if k != "deps"}
            meta.update(job_id=job["id"], hp_used=hp, reused_from=src, device=smeta.get("device"),
                        torch=smeta.get("torch"), gpu=smeta.get("gpu"),
                        **{k: smeta.get(k) for k in ("epochs", "best_epoch", "best_val", "train_s",
                                                     "n_train", "n_val", "n_te")})
            meta.update(extra)
            return pred, meta
    t0 = time.time()
    yp, info = C.train_member(torch, args.device, job["arch"], d, Xs, y, tr, te, job["seed"], hp)
    pred = pd.DataFrame(dict(file=list(d.file.values[te]), mat=list(d.mat.values[te]),
                             y=list(y[te]), yp=list(yp)))
    meta = {k: v for k, v in job.items() if k != "deps"}
    meta.update(job_id=job["id"], hp_used=hp, device=args.device, torch=torch.__version__,
                gpu=(torch.cuda.get_device_name(0) if args.device == "cuda" else ""),
                rank=args.rank, pid=PID, wall_s=round(time.time() - t0, 2), **info)
    meta.update(extra)
    return pred, meta


# ------------------------------------------------------------------ main loop
def heartbeat(what):
    try:
        C.atomic_write_text(os.path.join(LOGS, "hb_w%d.txt" % args.rank),
                            "%s pid%d %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), PID, what))
    except Exception:
        pass


def main():
    log("start: device=%s torch=%s nworkers=%d root=%s" % (args.device, torch.__version__, args.nworkers, C.ROOT))
    done = set()
    njobs_run = 0
    consec_fail = 0
    last_status = 0.0
    while True:
        heartbeat("idle")
        if any(os.path.exists(s) for s in STOPS):
            log("STOP file present: exiting (not finished)")
            return 4
        jobs = load_jobs()
        pending = []
        for j in jobs:
            if j["id"] in done:
                continue
            if C.job_done(j["id"]):
                done.add(j["id"])
            else:
                pending.append(j)
        terminal = [j for j in pending if n_failures(j["id"]) >= MAX_FAIL]
        tset = set(j["id"] for j in terminal)
        # a job whose dependency was set aside can never run: set it aside too
        # (else the lane would wait for it forever and never exit)
        grew = True
        while grew:
            grew = False
            for j in pending:
                if j["id"] not in tset and any(dd in tset for dd in j["deps"]):
                    tset.add(j["id"])
                    terminal.append(j)
                    grew = True
        live = [j for j in pending if j["id"] not in tset]
        if args.rank == 0 and time.time() - last_status > 120:
            write_status(jobs, done, tset)
            last_status = time.time()
        if not live:
            if args.rank == 0:
                write_status(jobs, done, tset)
            if terminal:
                C.atomic_write_text(os.path.join(LOGS, "SET_ASIDE.txt"),
                                    "\n".join(sorted(tset)) + "\n")
                log("finished with %d job(s) set aside (logs\\SET_ASIDE.txt): %s"
                    % (len(tset), ", ".join(sorted(tset)[:20])))
                if len(tset) > MAX_SET_ASIDE:
                    log("more than %d set aside: systemic problem, exiting 6 (not DONE)" % MAX_SET_ASIDE)
                    return 6
            else:
                log("all %d jobs done" % len(jobs))
            return 0
        order = {j["id"]: i for i, j in enumerate(jobs)}
        runnable = [j for j in live if all(dd in done or C.job_done(dd) for dd in j["deps"])]
        own = [j for j in runnable if order[j["id"]] % args.nworkers == args.rank]
        others = [j for j in reversed(runnable) if order[j["id"]] % args.nworkers != args.rank]
        picked = None
        for j in own + others:
            if try_claim(j["id"]):
                if C.job_done(j["id"]):              # finished by someone meanwhile
                    release(j["id"])
                    done.add(j["id"])
                    continue
                picked = j
                break
        if picked is None:
            time.sleep(15)
            continue
        jid = picked["id"]
        heartbeat("job " + jid)
        try:
            pred, meta = run_job(picked)
            C.write_job(jid, pred, meta)
            done.add(jid)
            consec_fail = 0
            log("done %s  ep=%s  %.1fs" % (jid, meta.get("epochs", "-"), meta.get("wall_s", 0.0)))
        except Exception as e:
            tb = traceback.format_exc()
            n_dev = len(glob.glob(os.path.join(DEVFAULT, "*_" + glob.escape(jid) + ".txt")))
            if (DEVICE_ERR.search(str(e)) or DEVICE_ERR.search(type(e).__name__)) and n_dev < 2:
                # a GPU/driver fault is not the job's fault and may poison this CUDA
                # context: record it (not counted against the job) and restart the process
                C.atomic_write_text(os.path.join(DEVFAULT, "%d_%d_%s.txt" % (int(time.time()), PID, jid)), tb)
                log("DEVICE FAULT on %s: %s -> exiting %d for a fresh CUDA context"
                    % (jid, tb.strip().splitlines()[-1], EXIT_DEVICE))
                release(jid)
                return EXIT_DEVICE
            C.atomic_write_text(os.path.join(FAILED, "%s__%d_%d.txt" % (jid, PID, int(time.time()))), tb)
            consec_fail += 1
            log("FAILED %s (%d/%d): %s" % (jid, n_failures(jid), MAX_FAIL, tb.strip().splitlines()[-1]))
            if consec_fail >= MAX_CONSEC_FAIL:
                release(jid)
                log("%d consecutive failures: exiting %d (process restart)" % (consec_fail, EXIT_DEVICE))
                return EXIT_DEVICE
        finally:
            release(jid)
        njobs_run += 1
        if args.max_jobs and njobs_run >= args.max_jobs:
            log("max-jobs reached: exiting (test mode)")
            return 3


def write_status(jobs, done, tset):
    by = {}
    for j in jobs:
        g = j["id"].split(".")[0] + "." + j.get("variant", "")
        t = by.setdefault(g, [0, 0, 0])
        t[0] += 1
        t[1] += j["id"] in done
        t[2] += j["id"] in tset
    lines = ["%s  progress (done/total, set-aside):" % time.strftime("%Y-%m-%d %H:%M:%S")]
    for g, (n, dn, fl) in by.items():
        lines.append("   %-18s %5d/%-5d %s" % (g, dn, n, ("  set aside %d" % fl) if fl else ""))
    tot = sum(v[0] for v in by.values())
    dn = sum(v[1] for v in by.values())
    lines.append("   TOTAL              %5d/%-5d (%.1f%%)" % (dn, tot, 100.0 * dn / max(tot, 1)))
    C.atomic_write_text(os.path.join(LOGS, "progress.txt"), "\n".join(lines) + "\n")
    with open(os.path.join(LOGS, "progress.log"), "a", encoding="utf-8") as fh:
        fh.write("%s  done %d/%d  set-aside %d\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), dn, tot, len(tset)))


if __name__ == "__main__":
    sys.exit(main())
