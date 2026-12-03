"""Evaluate independent candidate features in patch-sized batches."""
import json
import multiprocessing
import threading
from collections import defaultdict
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from types import SimpleNamespace

from app import physics
from app.common import StopRequested
from app.computePolicy import cpu_threads, memory_limited_workers
from app.sampleCities import _relay_controls


def _initialize_features(running, stopping):
    global _running, _stopping
    import pyarrow as pa
    from threadpoolctl import threadpool_limits
    pa.set_cpu_count(1)
    pa.set_io_thread_count(1)
    threadpool_limits(limits=1)
    _running, _stopping = running, stopping


def _worker_checkpoint():
    while not _running.wait(.2):
        if _stopping.is_set():
            raise StopRequested("已停止候选特征计算。")
    if _stopping.is_set():
        raise StopRequested("已停止候选特征计算。")


def _feature_patch(out, patch, items, candidates, windows, material_params, checkpoint=None):
    weather = {}
    ctx = SimpleNamespace(out=out)
    result = []
    for index, spec in items:
        (checkpoint or _worker_checkpoint)()
        cid, wid = spec["candidate_id"], spec["window_id"]
        c, window = candidates[cid], windows[wid]
        if wid not in weather:
            weather[wid] = physics.load_weather_window(ctx, patch, wid)
        feat = physics.build_case_features(c, spec["design"], weather[wid], spec["fabric"])
        feat.update(city=c["city"], season=window["season"], fabric=spec["fabric"],
                    candidate_id=cid, patch_id=patch, window_id=wid,
                    design_id=spec["design"]["design_id"], design_json=json.dumps(spec["design"], sort_keys=True),
                    weather_type=window["weather_type"], split="train")
        feat["nominal_load_kg"] = physics.nominal_capacity(c, spec["design"], spec["fabric"], material_params)
        result.append((index, feat))
    return result


def candidate_features(ctx, specs, candidates, windows, material_params, cycle, cycles):
    by_patch = defaultdict(list)
    for index, spec in enumerate(specs):
        patch = str(candidates[spec["candidate_id"]]["patch_id"])
        by_patch[patch].append((index, spec))
    work = []
    for patch, items in by_patch.items():
        items.sort(key=lambda item: item[1]["window_id"])
        patch_candidates = {s["candidate_id"]: candidates[s["candidate_id"]] for _,s in items}
        patch_windows = {s["window_id"]: windows[s["window_id"]] for _,s in items}
        work.append((ctx.out, patch, items, patch_candidates, patch_windows, material_params))
    workers = min(memory_limited_workers(len(work), 640*1024**2),
                  max(1, int(ctx.config.get("workers", cpu_threads()))),
                  max(1, (len(specs)+511)//512))
    rows = [None] * len(specs)
    completed = 0
    def collect(batch):
        nonlocal completed
        for index, feature in batch:
            rows[index] = feature
        completed += len(batch)
        ctx.update(progress=(cycle + .1 * completed / len(specs)) / cycles * 100,
                   message=f"自适应候选特征：{completed}/{len(specs)} · {workers} 个片区工位")
    if workers == 1:
        for job in work:
            collect(_feature_patch(*job, checkpoint=ctx.checkpoint))
        return rows

    spawn = multiprocessing.get_context("spawn")
    running, stopping = spawn.Event(), spawn.Event()
    running.set()
    finished = threading.Event()
    engine = getattr(ctx, "engine", None)
    relay = None
    pool = ProcessPoolExecutor(workers, mp_context=spawn, initializer=_initialize_features,
                               initargs=(running, stopping))
    try:
        if engine is not None:
            relay = threading.Thread(target=_relay_controls, args=(engine, running, stopping, finished),
                                     name="active-feature-controls", daemon=True)
            relay.start()
        pending = {pool.submit(_feature_patch,*job) for job in work}
        while pending:
            ctx.checkpoint()
            ready, pending = wait(pending, timeout=.4, return_when=FIRST_COMPLETED)
            for future in ready:
                collect(future.result())
    finally:
        finished.set()
        if relay is not None:
            relay.join()
        stopping.set()
        running.set()
        pool.shutdown(wait=True, cancel_futures=True)
    return rows
