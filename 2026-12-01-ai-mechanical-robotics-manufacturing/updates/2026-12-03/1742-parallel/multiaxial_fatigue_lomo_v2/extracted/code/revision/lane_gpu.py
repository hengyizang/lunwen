# -*- coding: utf-8 -*-
"""GPU lane of the v5 revision: runs N gpu_worker.py processes side by side.

Started by run_guard.ps1 (C:\\runs\\_kit) through the LongRun-ijf_gpu task, so it
is relaunched after crashes and after every boot. A worker that dies, reports a
device fault (exit 5) or stops heart-beating for HB_MAX s is restarted (its claim
is recognised as dead and any worker may take the job). Exit codes:
0 every worker finished (all jobs done, at most a few set aside) -> guard writes DONE;
4 STOP requested; 6 too many jobs set aside (systemic); 1 a worker kept failing.
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("IJF_ROOT", r"C:\runs\ijf_rev")
LOGS = os.path.join(ROOT, "logs")
os.makedirs(LOGS, exist_ok=True)
N_FILE = os.path.join(ROOT, "gpu_workers.txt")


def n_workers():
    """worker count: ROOT\\gpu_workers.txt when present and valid (read at every lane
    start, so the count changes with a lane restart and survives power cuts without
    touching the guard's run.json), else IJF_GPU_WORKERS, else 4"""
    try:
        with open(N_FILE, "r", encoding="utf-8-sig") as fh:     # -sig: Notepad may add a BOM
            n = int(fh.read().strip())
        if 1 <= n <= 8:
            return n
    except (OSError, ValueError):
        pass
    return int(os.environ.get("IJF_GPU_WORKERS", "4"))


N = n_workers()
MAX_RESTARTS = 10
HB_MAX = 90 * 60            # no single network takes this long (longest E7 run ~15 min)
STOPS = [os.path.join(ROOT, "STOP"), os.environ.get("IJF_GUARD_STOP", r"C:\runs\ijf_gpu\STOP")]


def say(msg):
    line = "%s lane  %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), msg)
    with open(os.path.join(LOGS, "lane_gpu.log"), "a", encoding="utf-8") as fh:
        fh.write(line)
    print(line, end="", flush=True)


def stopped():
    return any(os.path.exists(s) for s in STOPS)


def spawn(rank):
    env = dict(os.environ, OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
               PYTHONIOENCODING="utf-8", CUBLAS_WORKSPACE_CONFIG=":4096:8")
    out = open(os.path.join(LOGS, "gpu_w%d.out" % rank), "a", encoding="utf-8")
    p = subprocess.Popen([sys.executable, "-u", os.path.join(HERE, "gpu_worker.py"),
                          "--rank", str(rank), "--nworkers", str(N), "--device", "cuda"],
                         cwd=HERE, env=env, stdout=out, stderr=subprocess.STDOUT)
    p.started = time.time()
    return p


def hb_age(rank, p):
    f = os.path.join(LOGS, "hb_w%d.txt" % rank)
    try:
        t = os.path.getmtime(f)
    except OSError:
        t = 0
    return time.time() - max(t, p.started)


def kill_tree(p):
    subprocess.call(["taskkill", "/PID", str(p.pid), "/T", "/F"],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    say("start: %d workers, python %s" % (N, sys.executable))
    procs = {r: spawn(r) for r in range(N)}
    restarts = {r: 0 for r in range(N)}
    result = {}
    while procs:
        time.sleep(10)
        for r, p in list(procs.items()):
            code = p.poll()
            if code is None:
                if hb_age(r, p) > HB_MAX:
                    say("worker %d silent for %.0f min: killing it" % (r, hb_age(r, p) / 60))
                    kill_tree(p)
                    p.wait()
                    code = -9
                else:
                    continue
            del procs[r]
            if code == 0:
                result[r] = 0
                say("worker %d finished" % r)
            elif code == 4 or stopped():
                result[r] = 4
                say("worker %d stopped (STOP)" % r)
            elif code == 6:
                result[r] = 6
                say("worker %d: too many jobs set aside (see logs\\SET_ASIDE.txt)" % r)
            elif restarts[r] < MAX_RESTARTS:
                restarts[r] += 1
                wait = 60 if code == 5 else 30
                say("worker %d exited with %s; restart %d/%d in %d s" % (r, code, restarts[r], MAX_RESTARTS, wait))
                time.sleep(wait)
                if stopped():
                    result[r] = 4
                    continue
                procs[r] = spawn(r)
            else:
                result[r] = 1
                say("worker %d exited with %s after %d restarts: giving up on it" % (r, code, MAX_RESTARTS))
    vals = set(result.values())
    if vals == {0}:
        say("all workers finished: lane complete")
        return 0
    for code in (4, 6, 1):
        if code in vals:
            say("lane ends with code %d (results %s)" % (code, result))
            return code
    return 1


if __name__ == "__main__":
    sys.exit(main())
