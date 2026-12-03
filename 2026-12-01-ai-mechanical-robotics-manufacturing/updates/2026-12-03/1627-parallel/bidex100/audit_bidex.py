#!/usr/bin/env python3
"""Recompute local structural checks for the fixed BiDex-100 evidence package."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import pyarrow.parquet as pq


ROOT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


with (ROOT / "raw/dataset-statistics.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 106
assert sum(int(r["demonstrations"]) for r in rows) == 8080
assert sum(int(r["frames"]) for r in rows) == 6248973
assert abs(sum(float(r["recorded_hours"]) for r in rows) - 69.43303338) < 1e-9

episode_path = ROOT / "raw/cook_egg_episode_000000.parquet"
table = pq.read_table(episode_path)
assert table.num_rows == 828
assert table.num_columns == 18
timestamps = table["timestamp"].to_pylist()
assert abs(timestamps[0]) < 1e-9
assert abs(timestamps[-1] - 33.08000183105469) < 1e-8
assert all(abs((b - a) - 0.04) < 3e-6 for a, b in zip(timestamps, timestamps[1:]))

info = json.loads((ROOT / "raw/info.json").read_text(encoding="utf-8"))
assert info["total_episodes"] == 100
assert info["total_frames"] == 71156
assert info["fps"] == 25.0
assert info["splits"] == {"train": "0:100"}

result = {
    "statistics": {
        "tasks": len(rows),
        "episodes": sum(int(r["demonstrations"]) for r in rows),
        "frames": sum(int(r["frames"]) for r in rows),
        "hours": sum(float(r["recorded_hours"]) for r in rows),
    },
    "representative_episode": {
        "bytes": episode_path.stat().st_size,
        "sha256": sha256(episode_path),
        "rows": table.num_rows,
        "columns": table.num_columns,
        "time_start": timestamps[0],
        "time_end": timestamps[-1],
    },
    "task_split": info["splits"],
}

print(json.dumps(result, indent=2, ensure_ascii=False))
