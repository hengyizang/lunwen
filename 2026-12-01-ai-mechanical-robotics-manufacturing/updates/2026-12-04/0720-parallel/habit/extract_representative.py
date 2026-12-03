#!/usr/bin/env python3
"""Extract 50 evenly spaced, policy-relevant rows from the fixed HABIT Parquet episode."""
import csv
import json
from pathlib import Path

import pyarrow.parquet as pq

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "sample_episode_000012.parquet"
OUT = HERE / "representative_episode_000012_50.csv"
COLS = [
    "episode_index", "frame_index", "timestamp", "task_index",
    "low_level_task_index", "human_role_subtask_index",
    "observation.state", "action",
]

t = pq.read_table(SOURCE, columns=COLS)
indices = [round(i * (t.num_rows - 1) / 49) for i in range(50)]
with OUT.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(COLS)
    for i in indices:
        row = []
        for col in COLS:
            v = t[col][i].as_py()
            row.append(json.dumps(v, ensure_ascii=False, separators=(",", ":")) if isinstance(v, list) else v)
        w.writerow(row)
print(f"wrote {len(indices)} rows from {t.num_rows}; first={indices[0]} last={indices[-1]}")
