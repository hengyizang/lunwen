#!/usr/bin/env python3
"""Audit the fixed G1 Factory metadata and one complete original episode."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent
TASK_ROOT = ROOT / "official_metadata" / "dataset_tasks"
SAMPLE = ROOT / "raw" / "representative_episode_0000.parquet"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


rows = []
for task_dir in sorted(TASK_ROOT.iterdir()):
    info = json.loads((task_dir / "info.json").read_text(encoding="utf-8"))
    episodes = [json.loads(line) for line in (task_dir / "episodes.jsonl").read_text(encoding="utf-8").splitlines()]
    lengths = [int(row["length"]) for row in episodes]
    assert len(episodes) == info["total_episodes"] == 100
    assert sum(lengths) == info["total_frames"]
    assert info["fps"] == 50
    rows.append({
        "task": task_dir.name,
        "episodes": len(episodes),
        "frames": sum(lengths),
        "min_episode_frames": min(lengths),
        "max_episode_frames": max(lengths),
        "duration_seconds": sum(lengths) / 50,
    })

with (ROOT / "derived" / "task_inventory.csv").open("w", encoding="utf-8", newline="") as fh:
    writer = csv.DictWriter(fh, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

table = pq.read_table(SAMPLE)
timestamps = table["timestamp"].to_pylist()
episodes = set(table["episode_index"].to_pylist())
assert table.num_rows == 331 and table.num_columns == 16
assert episodes == {0}
assert timestamps[0] == 0.0 and abs(timestamps[-1] - 6.6) < 1e-9
assert sha256(SAMPLE) == "889b258dc423ad96be4072182ddfff4816df04fd94ce5cba61a1922da83a51ab"

result = {
    "dataset_revision": "1c5b2fbfaa35f70451bb462426c1b8adec1b7ec6",
    "dataset_initial_commit": "c0964348c6727b7b33839fc22d4b4195ec876b43",
    "dataset_latest_commit_date": "2026-11-09T08:05:50Z",
    "tasks": len(rows),
    "episodes": sum(row["episodes"] for row in rows),
    "frames": sum(row["frames"] for row in rows),
    "fps": 50,
    "duration_seconds": sum(row["duration_seconds"] for row in rows),
    "lfs_files": 1800,
    "lfs_logical_bytes": 1301623364,
    "lfs_video_bytes": 1027082270,
    "lfs_parquet_bytes": 274541094,
    "public_splits": ["train"],
    "representative_episode": {
        "upstream_path": "datasets/LMBoxLift/lerobot/data/chunk-000/episode_000000.parquet",
        "bytes": SAMPLE.stat().st_size,
        "sha256": sha256(SAMPLE),
        "rows": table.num_rows,
        "columns": table.num_columns,
        "episode_index": 0,
        "timestamp_seconds": [timestamps[0], timestamps[-1]],
    },
}
assert result["episodes"] == 900
assert result["frames"] == 399896
(ROOT / "derived" / "audit_summary.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(result, ensure_ascii=False, indent=2))
