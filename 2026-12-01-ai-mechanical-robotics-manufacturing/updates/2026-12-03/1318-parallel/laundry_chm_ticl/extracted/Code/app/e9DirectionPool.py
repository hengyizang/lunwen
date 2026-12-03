"""Bounded airflow lookahead for independent E9 facility designs and wind bearings."""
from queue import Empty, Queue
from concurrent.futures import FIRST_COMPLETED, Future, ProcessPoolExecutor, wait
from contextvars import ContextVar
import json
import math
import multiprocessing
import os
import threading

from .common import StopRequested
from .computePolicy import apply_desktop_cpu_budget, cpu_threads, memory_limited_workers


active_direction_pool = ContextVar("e9_directions", default=None)


def _initialize_worker(running, stopping, gpu):
    global _running, _stopping
    _running, _stopping = running, stopping
    apply_desktop_cpu_budget()
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "NUMBA_NUM_THREADS"):
        os.environ[name] = "1"
    import pyarrow as pa
    import scipy.linalg
    try:
        import cvxopt.cholmod
    except (ImportError, OSError):
        pass
    from threadpoolctl import threadpool_limits
    from . import flow
    from .e9Stencil import transport
    pa.set_cpu_count(1)
    pa.set_io_thread_count(1)
    threadpool_limits(limits=1)
    flow.E9_WORKER = True
    flow.USE_CUDSS = gpu
    flow._transport = transport


def _checkpoint():
    while not _running.wait(.2):
        if _stopping.is_set():
            raise StopRequested("已停止风场复算。")
    if _stopping.is_set():
        raise StopRequested("已停止风场复算。")


def _solve_direction(candidate, design, bearing, dx, params):
    from .flow import _run_direction
    _checkpoint()
    return _run_direction(candidate, design, bearing, dx, params, checkpoint=_checkpoint)


def _design_key(candidate, design):
    return str(candidate["candidate_id"]), json.dumps(design, sort_keys=True)


class VerificationDirections:
    def __init__(self, ctx):
        self.ctx = ctx
        self.pools = {}
        self.relay = None
        self.dispatcher = None
        self.jobs = Queue()
        self.futures = {}
        self.failure = None
        self.finished = threading.Event()

    def __enter__(self):
        self.token = active_direction_pool.set(self)
        return self

    def __exit__(self, *exc):
        active_direction_pool.reset(self.token)
        if self.pools:
            self.finished.set()
            if self.relay:
                self.relay.join()
            self.stopping.set()
            self.running.set()
            if self.dispatcher:
                self.dispatcher.join()
            for pool in self.pools.values():
                pool.shutdown(wait=True, cancel_futures=True)

    def _start(self):
        from .sampleCities import _relay_controls
        from .cudss import is_available
        spawn = multiprocessing.get_context("spawn")
        self.running, self.stopping = spawn.Event(), spawn.Event()
        self.running.set()
        cells = math.ceil(80 / self.dx) ** 2 * math.ceil(32 / self.dx)
        workers = min(max(1, int(self.ctx.config.get("workers", cpu_threads()))),
                      memory_limited_workers(cpu_threads(), 640 * 1024**2 + 4096 * cells))
        gpu_workers = 0
        if is_available():
            from .resources import Nvidia
            try:
                monitor = Nvidia()
                sample = monitor.sample()
                monitor.lib.nvmlShutdown()
                free_mb = sample["gpu_memory_total_mb"] - sample["gpu_memory_used_mb"]
                # Retain space for the selected TabICL model and the Windows compositor.
                gpu_workers = min(6, workers, max(0, (free_mb - 2048) // 320))
            except (OSError, KeyError):
                gpu_workers = 1
        self.limits = {True: gpu_workers, False: workers - gpu_workers}
        for gpu, count in self.limits.items():
            if count:
                self.pools[gpu] = ProcessPoolExecutor(count, mp_context=spawn, initializer=_initialize_worker,
                                                      initargs=(self.running, self.stopping, gpu))
        if hasattr(self.ctx, "engine"):
            self.relay = threading.Thread(target=_relay_controls,
                                          args=(self.ctx.engine, self.running, self.stopping, self.finished),
                                          name="e9-airflow-controls", daemon=True)
            self.relay.start()
        self.ctx.log(f"E9 风场并行使用 {workers - gpu_workers} 个 CPU 工位和 {gpu_workers} 个 GPU 工位。")

    def prepare(self, chosen, scenarios, candidate_map, params, cache, weather_cache):
        from . import physics
        from .flow import _occupied_bearings
        self.dx = float(params.get("detailed", {}).get("dx_m", 2.))
        self.params = params
        jobs = {}
        window_bearings = {}
        reference = physics.default_designs()[0]
        options = [(str(o.option_id), str(o.candidate_id), json.loads(o.design_json)) for o in chosen.itertuples()]
        options.extend(("reference_baseline_" + cid, cid, reference) for cid in chosen.candidate_id.astype(str).unique())
        scenario_windows = [(str(s.scenario_id), str(s.window_id)) for s in scenarios.itertuples()]
        for option_id, cid, design in options:
            candidate = candidate_map[cid]
            key = _design_key(candidate, design)
            for scenario_id, window in scenario_windows:
                if (option_id, scenario_id) in cache:
                    continue
                if window not in window_bearings:
                    self.ctx.checkpoint()
                    if window not in weather_cache:
                        weather_cache[window] = physics.load_weather_window(self.ctx, candidate["patch_id"], window)
                    window_bearings[window] = _occupied_bearings(weather_cache[window])
                for bearing in window_bearings[window]:
                    jobs.setdefault((key, bearing), (candidate, design, bearing))
        patch = str(chosen.iloc[0].patch_id)
        pending = self.futures[patch] = {key: Future() for key in jobs}
        if jobs and not self.pools:
            self._start()
        for key, (candidate, design, bearing) in jobs.items():
            self.jobs.put((pending[key], candidate, design, bearing, self.dx, params))
        if jobs and self.dispatcher is None:
            self.dispatcher = threading.Thread(target=self._dispatch, name="e9-airflow-dispatch", daemon=True)
            self.dispatcher.start()

    def release(self, patch):
        self.futures.pop(str(patch), None)

    def _dispatch(self):
        pending = {}
        slots = self.limits.copy()
        try:
            while not self.stopping.is_set() and not self.finished.is_set():
                for gpu, pool in self.pools.items():
                    while slots[gpu]:
                        try:
                            output, *args = self.jobs.get_nowait()
                        except Empty:
                            break
                        future = pool.submit(_solve_direction, *args)
                        pending[future] = (output, gpu)
                        slots[gpu] -= 1
                if not pending:
                    self.finished.wait(.1)
                    continue
                ready, _ = wait(pending, timeout=.25, return_when=FIRST_COMPLETED)
                for future in ready:
                    output, gpu = pending.pop(future)
                    slots[gpu] += 1
                    try:
                        output.set_result(future.result())
                    except Exception as exc:
                        output.set_exception(exc)
        except Exception as exc:
            self.failure = exc

    def resolve(self, candidate, design, bearings):
        key = _design_key(candidate, design)
        patch_futures = self.futures[str(candidate["patch_id"])]
        ordered = [patch_futures[(key, bearing)] for bearing in bearings]
        pending = {f for f in ordered if not f.done()}
        while pending:
            self.ctx.checkpoint()
            if self.failure is not None:
                raise self.failure
            _, pending = wait(pending, timeout=.3, return_when=FIRST_COMPLETED)
        return [f.result() for f in ordered]
