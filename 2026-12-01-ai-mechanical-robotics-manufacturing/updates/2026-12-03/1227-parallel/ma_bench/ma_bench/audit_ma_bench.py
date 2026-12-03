#!/usr/bin/env python3
"""Audit a fixed-revision MA-Bench HDF5 snapshot.

The input directory must preserve the Hub path layout
``tasks/<task>/episode<N>/agent_<a|b>/trajectory.h5``.  The script emits
machine-readable episode, task, and seed-overlap tables without modifying the
source files.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import h5py
import numpy as np


PATH_RE = re.compile(
    r"(?:^|/)tasks/(?P<task>[^/]+)/episode(?P<episode>\d+)/(?P<agent>agent_[ab])/trajectory\.h5$"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def scalar(value):
    return value.item() if isinstance(value, np.generic) else value


def inspect_file(path: Path) -> dict:
    match = PATH_RE.search(path.as_posix())
    if not match:
        raise ValueError(f"unexpected path: {path}")
    row = match.groupdict()
    row["episode"] = int(row["episode"])
    row["bytes"] = path.stat().st_size
    row["sha256"] = sha256(path)
    with h5py.File(path, "r") as h5:
        ticks = np.asarray(h5["tick"])
        action = np.asarray(h5["action"])
        row.update(
            control_hz=int(scalar(h5.attrs.get("control_hz", -1))),
            scene_seed=int(scalar(h5.attrs.get("scene_seed", -1))),
            steps=int(len(ticks)),
            tick_first=int(ticks[0]) if len(ticks) else None,
            tick_last=int(ticks[-1]) if len(ticks) else None,
            tick_strict=bool(len(ticks) < 2 or np.all(np.diff(ticks) > 0)),
            tick_consecutive=bool(len(ticks) < 2 or np.all(np.diff(ticks) == 1)),
            action_dim=int(action.shape[1]) if action.ndim == 2 else -1,
            action_finite=bool(np.isfinite(action).all()),
        )
        # Video is deliberately sampled every four control ticks (6.25 Hz from
        # the 25 Hz control stream).  Single-arm embodiments expose head+wrist;
        # dual-arm embodiments expose head+left_wrist+right_wrist.
        video_names = sorted(h5["video_tick"].keys()) if "video_tick" in h5 else []
        video_ok = bool(video_names)
        video_lengths = []
        video_strides = []
        for camera in video_names:
            vt = np.asarray(h5[f"video_tick/{camera}"])
            video_lengths.append(len(vt))
            diffs = np.diff(vt)
            stride = int(diffs[0]) if len(diffs) else 1
            video_strides.append(stride)
            expected_video_len = (len(ticks) - 1) // stride + 1 if len(ticks) else 0
            video_ok &= stride in (1, 4)
            video_ok &= len(vt) == expected_video_len
            video_ok &= bool(len(vt) == 0 or vt[0] == ticks[0])
            video_ok &= bool(len(vt) < 2 or np.all(diffs == stride))
            video_ok &= bool(len(vt) == 0 or vt[-1] <= ticks[-1])
        video_ok &= len(set(video_strides)) <= 1
        row["video_streams"] = ";".join(video_names)
        row["video_samples"] = ";".join(map(str, video_lengths))
        row["video_stride_ticks"] = ";".join(map(str, video_strides))
        row["video_tick_nondecreasing_and_aligned"] = bool(video_ok)
    return row


def write_csv(path: Path, rows: list[dict], fields: list[str] | None = None) -> None:
    if not rows:
        return
    fields = fields or list(rows[0])
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    files = sorted(args.input.glob("tasks/*/episode*/agent_*/trajectory.h5"))
    rows = [inspect_file(path) for path in files]
    write_csv(args.output / "agent_files.csv", rows)

    by_episode: dict[tuple[str, int], list[dict]] = defaultdict(list)
    for row in rows:
        by_episode[(row["task"], row["episode"])].append(row)

    episode_rows = []
    for (task, episode), agents in sorted(by_episode.items()):
        agents = sorted(agents, key=lambda item: item["agent"])
        seed_values = sorted({item["scene_seed"] for item in agents})
        step_values = sorted({item["steps"] for item in agents})
        episode_rows.append(
            {
                "task": task,
                "episode": episode,
                "agents": ";".join(item["agent"] for item in agents),
                "agent_count": len(agents),
                "scene_seed": seed_values[0] if len(seed_values) == 1 else ";".join(map(str, seed_values)),
                "paired_seed_equal": len(seed_values) == 1,
                "steps": step_values[0] if len(step_values) == 1 else ";".join(map(str, step_values)),
                "paired_steps_equal": len(step_values) == 1,
                "control_hz": ";".join(map(str, sorted({item["control_hz"] for item in agents}))),
                "action_dims": ";".join(f'{item["agent"]}:{item["action_dim"]}' for item in agents),
                "all_tick_consecutive": all(item["tick_consecutive"] for item in agents),
                "all_action_finite": all(item["action_finite"] for item in agents),
                "all_video_tick_ok": all(item["video_tick_nondecreasing_and_aligned"] for item in agents),
                "bytes": sum(item["bytes"] for item in agents),
            }
        )
    write_csv(args.output / "episodes.csv", episode_rows)

    task_rows = []
    for task in sorted({row["task"] for row in episode_rows}):
        part = [row for row in episode_rows if row["task"] == task]
        seeds = [int(row["scene_seed"]) for row in part if isinstance(row["scene_seed"], int)]
        steps = [int(row["steps"]) for row in part if isinstance(row["steps"], int)]
        task_rows.append(
            {
                "task": task,
                "episodes": len(part),
                "unique_scene_seeds": len(set(seeds)),
                "duplicate_seed_episode_count": len(seeds) - len(set(seeds)),
                "seed_min": min(seeds) if seeds else "",
                "seed_max": max(seeds) if seeds else "",
                "paired_control_steps": sum(steps),
                "min_steps": min(steps) if steps else "",
                "max_steps": max(steps) if steps else "",
                "mean_steps": round(sum(steps) / len(steps), 3) if steps else "",
                "complete_agent_pairs": sum(row["agent_count"] == 2 for row in part),
                "all_pair_seeds_equal": all(row["paired_seed_equal"] for row in part),
                "all_pair_steps_equal": all(row["paired_steps_equal"] for row in part),
                "all_tick_consecutive": all(row["all_tick_consecutive"] for row in part),
                "all_action_finite": all(row["all_action_finite"] for row in part),
                "all_video_tick_ok": all(row["all_video_tick_ok"] for row in part),
                "h5_bytes": sum(row["bytes"] for row in part),
            }
        )
    write_csv(args.output / "tasks.csv", task_rows)

    seed_tasks: dict[int, list[str]] = defaultdict(list)
    for row in task_rows:
        task_eps = [item for item in episode_rows if item["task"] == row["task"]]
        for item in task_eps:
            if isinstance(item["scene_seed"], int):
                seed_tasks[item["scene_seed"]].append(row["task"])
    overlap_rows = [
        {"scene_seed": seed, "task_count": len(tasks), "tasks": ";".join(sorted(tasks))}
        for seed, tasks in sorted(seed_tasks.items())
        if len(tasks) > 1
    ]
    write_csv(args.output / "cross_task_seed_reuse.csv", overlap_rows)

    summary = {
        "agent_files": len(rows),
        "joint_episodes": len(episode_rows),
        "tasks": len(task_rows),
        "paired_control_steps": sum(int(row["paired_control_steps"]) for row in task_rows),
        "stored_agent_steps": sum(row["steps"] for row in rows),
        "h5_bytes": sum(row["bytes"] for row in rows),
        "complete_agent_pairs": sum(row["agent_count"] == 2 for row in episode_rows),
        "within_task_duplicate_seed_episodes": sum(int(row["duplicate_seed_episode_count"]) for row in task_rows),
        "cross_task_reused_seed_values": len(overlap_rows),
        "all_pair_seeds_equal": all(row["paired_seed_equal"] for row in episode_rows),
        "all_pair_steps_equal": all(row["paired_steps_equal"] for row in episode_rows),
        "all_ticks_consecutive": all(row["all_tick_consecutive"] for row in episode_rows),
        "all_actions_finite": all(row["all_action_finite"] for row in episode_rows),
        "all_video_ticks_nondecreasing_and_aligned": all(row["all_video_tick_ok"] for row in episode_rows),
    }
    (args.output / "audit_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
