"""Extract a fixed RoboDyna episode. Requires Python 3 and duckdb (tested 2.0.1)."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import statistics

import duckdb

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "episode_00004000.parquet"
EXPECTED_HASH = "38b8b4ef3ad2808523103e85000c3d29aa34ea88bd4e5912b2d1e209dd99f305"
FIELDS = ("observation.state", "action")


def main():
    if sha256(SOURCE.read_bytes()).hexdigest() != EXPECTED_HASH:
        raise ValueError("Parquet checksum mismatch")
    with duckdb.connect() as conn:
        rows = conn.execute(
            'SELECT frame_index,timestamp,episode_index,task_index,"observation.state",action '
            'FROM read_parquet(?) ORDER BY frame_index', [str(SOURCE)]
        ).fetchall()
    assert [row[0] for row in rows] == list(range(95))
    assert all(row[2:4] == (4000, 4) and len(row[4]) == len(row[5]) == 14 for row in rows)

    with (BASE / "episode_4000_trajectory.csv").open("w", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        out.writerow(["frame_index", "timestamp_s", "episode_index", "task_index"] +
                     [f"{field}[{i}]" for field in FIELDS for i in range(14)])
        for row in rows:
            out.writerow([*row[:4], *row[4], *row[5]])

    with (BASE / "episode_4000_channel_stats.csv").open(encoding="utf-8") as f:
        reference = list(csv.DictReader(f))
    assert len(reference) == 28
    max_error = 0
    for item in reference:
        col = 4 + FIELDS.index(item["field"])
        axis = int(item["axis_zero_based"])
        values = [row[col][axis] for row in rows]
        assert len(values) == int(item["count_frames"])
        for stat, fn in (("min", min), ("max", max), ("mean", statistics.mean),
                         ("std", statistics.pstdev)):
            max_error = max(max_error, abs(fn(values) - float(item[stat])))
    assert max_error < 1e-12, max_error
    summary = {"rows": len(rows), "same_frame_action_equals_state": sum(r[4] == r[5] for r in rows),
               "equal_scalars": sum(x == y for r in rows for x, y in zip(r[4], r[5])),
               "total_scalars": len(rows) * 14, "max_abs_stat_error": max_error}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
