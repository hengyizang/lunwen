#!/usr/bin/env python3
"""Validate the 19:14 Shanghai RoboColosseum delivery."""

from pathlib import Path
import csv
import hashlib
import json

import pandas as pd


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[2]
DATA = ROOT / "robocolosseum25k"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


profile = json.loads((DATA / "profile.json").read_text(encoding="utf-8"))
raw = DATA / "so101_open_track_scores.parquet"
sample = pd.read_csv(DATA / "so101_representative_scores_120.csv")
assert raw.stat().st_size == 632672
assert sha256(raw) == "24bccfa5fb45f449111bdd7f423f04e063d4c99666613560234f9229dd26d307"
assert profile["source_revision"] == "92ce78c1e34068547a8a7759736671081373316b"
assert profile["rows"] == 2554 and profile["columns"] == 32
assert profile["frame_rows"] == 1868522
assert profile["comparison_ids"] == 1330 and profile["complete_pairs"] == 1224
assert len(sample) == 120 and sample["policy"].nunique() == 12
assert set(sample["policy"].value_counts()) == {10}
assert "instruction" not in sample and "evaluator_note" not in sample

with (PROJECT / "datasets.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
assert rows[-1]["dataset_id"] == "D216"
assert rows[-1]["count"] == "26472"

with (PROJECT / "papers" / "papers.csv").open(encoding="utf-8", newline="") as f:
    papers = list(csv.DictReader(f))
assert papers[-1]["paper_id"] == "P204"
assert papers[-1]["dataset_ids"] == "D216"

print("OK: D216/P204, pinned raw scores, representative sample and core indexes validated")
