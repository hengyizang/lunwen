"""Evaluate one facility's held-out windows and publish in scenario order."""
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from contextvars import copy_context
import hashlib
import json
import os

from . import physics


def compute_option(ctx, candidate, design, option_id, scenarios, weather_cache, params,
                   cache, physical_rows, checkpoints, signature, predictions=None):
    patch = str(candidate["patch_id"])
    jobs = [(i, s) for i, s in enumerate(scenarios.itertuples()) if (option_id, str(s.scenario_id)) not in cache]
    if not jobs:
        return
    for _, s in jobs:
        window = str(s.window_id)
        if window not in weather_cache:
            weather_cache[window] = physics.load_weather_window(ctx, patch, window)
    selected = predictions is not None
    if selected:
        import pyarrow as pa
        import pyarrow.parquet as pq
        relative_folder = f"verification/trajectories/{patch}"
        (ctx.out / relative_folder).mkdir(parents=True, exist_ok=True)

    def calculate(job):
        index, scenario = job
        window, fabric, scenario_id = str(scenario.window_id), str(scenario.fabric), str(scenario.scenario_id)
        result = physics.simulate_case(candidate, design, weather_cache[window], fabric, params,
                                       detailed=True, return_trajectory=selected)
        flow = result.pop("flow_validation", None)
        item = dict(option_id=option_id, candidate_id=str(candidate["candidate_id"]), patch_id=patch,
                    scenario_id=scenario_id, window_id=window, fabric=fabric)
        if selected:
            suffix = hashlib.sha256(scenario_id.encode()).hexdigest()[:12]
            relative = f"{relative_folder}/{option_id}_{suffix}.parquet"
            path = ctx.out / relative
            temp = path.with_suffix(".tmp.parquet")
            table = pa.Table.from_pandas(result.pop("trajectory"), preserve_index=False, nthreads=1)
            pq.write_table(table, temp, compression="snappy")
            os.replace(temp, path)
            item["predicted_Q24_kg"] = float(predictions[index])
            item.update(result, physical_signature=signature, record_role="selected_design", trajectory_path=relative)
        else:
            item.update(record_role="same_site_baseline_reference", physical_signature=signature, **result)
        item["flow_summary_json"] = json.dumps(flow, default=str) if flow is not None else ""
        return item

    def publish(item):
        if selected:
            ctx.artifact(ctx.out / item["trajectory_path"])
        cache[(option_id, item["scenario_id"])] = item
        physical_rows.append(item)
        if len(physical_rows) % 8 == 0:
            if checkpoints is not None:
                checkpoints.flush()
            else:
                import pandas as pd
                from .analysisModels import _emit
                _emit(ctx, pd.DataFrame(physical_rows), "verification/physical_option_scenarios.parquet")

    # The first window populates the detailed building-horizon cache shared by all fabrics.
    ctx.checkpoint()
    publish(calculate(jobs[0]))
    if len(jobs) == 1:
        return
    with ThreadPoolExecutor(max_workers=4, thread_name_prefix="e9-window") as pool:
        remaining = iter(jobs[1:])
        queue = deque()
        for _ in range(min(4, len(jobs) - 1)):
            queue.append(pool.submit(copy_context().run, calculate, next(remaining)))
        while queue:
            ctx.checkpoint()
            publish(queue.popleft().result())
            job = next(remaining, None)
            if job is not None:
                queue.append(pool.submit(copy_context().run, calculate, job))
