#!/usr/bin/env python3
"""Recheck the official SeeingTouch episode index against all 12 split files."""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OFF = HERE / "official" / "release"


def main() -> None:
    with (OFF / "episodes.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    counts = Counter((r["task"], r["mode"], r["split"]) for r in rows)
    assert len(rows) == 600
    assert sum(int(r["frames"]) for r in rows) == 279_217
    assert Counter(r["split"] for r in rows) == {"train": 540, "val": 60}

    checks = []
    for path in sorted((OFF / "splits").glob("*.json")):
        obj = json.loads(path.read_text(encoding="utf-8"))
        key = (obj["task"], obj["mode"])
        indexed = {
            r["split"]: (r["block"], int(r["episode"]))
            for r in rows
            if (r["task"], r["mode"]) == key
        }
        # A dict comprehension would collapse a split; build sets explicitly.
        csv_train = {(r["block"], int(r["episode"])) for r in rows if (r["task"], r["mode"], r["split"]) == (*key, "train")}
        csv_val = {(r["block"], int(r["episode"])) for r in rows if (r["task"], r["mode"], r["split"]) == (*key, "val")}
        json_train = {(b, int(e)) for b, e in obj["train"]}
        json_val = {(b, int(e)) for b, e in obj["val"]}
        assert csv_train == json_train and csv_val == json_val
        assert not (csv_train & csv_val)
        assert len(csv_train) == 45 and len(csv_val) == 5
        checks.append({"task": key[0], "mode": key[1], "train": 45, "val": 5, "overlap": 0, "exact_match": True})

    out = {
        "fixed_revision": "c144051cc9bfcdae3efc4ba94714fa8451d2621e",
        "episodes": len(rows),
        "frames": sum(int(r["frames"]) for r in rows),
        "train": 540,
        "validation": 60,
        "tasks": sorted({r["task"] for r in rows}),
        "modes": sorted({r["mode"] for r in rows}),
        "split_checks": checks,
        "independence_note": "Each 10-episode collection block contributes nine train and one validation episode; same robot/task/scene/block context remains shared.",
    }
    (HERE / "audit" / "audit_summary.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print("PASS: 600 episodes, 279217 frames, 12 exact split matches, zero episode overlap")


if __name__ == "__main__":
    main()
