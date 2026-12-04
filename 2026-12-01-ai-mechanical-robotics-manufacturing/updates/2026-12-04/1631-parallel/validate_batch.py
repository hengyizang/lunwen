from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


datasets = rows(ROOT / "datasets.csv")
papers = rows(ROOT / "papers" / "papers.csv")
assert len(datasets) == 205, len(datasets)
assert len(papers) == 202, len(papers)
assert {row["dataset_id"] for row in datasets} >= {"D211", "D212"}
assert {row["paper_id"] for row in papers} >= {"P201", "P202"}

manifest = json.loads((BATCH / "compact_tactile" / "mendeley_files_v1.json").read_text())
files = {item["filename"]: item for item in manifest}
assert files["multimodal-tactile-texture-dataset.zip"]["size"] == 3_831_798_836
assert files["multimodal-tactile-texture-dataset.zip"]["content_details"]["sha256_hash"] == "56468a6bc7191b46e12f09fece605d117bf29e8c678ae458b885e01a41917572"

notebook = BATCH / "compact_tactile" / "reading-pickle-file.ipynb"
assert hashlib.sha256(notebook.read_bytes()).hexdigest() == "aaa43ffab84767e3b0589be84c64e9135a90fc9f60c044293c354a2518992176"

fresh = rows(BATCH / "shipboard_short_circuit" / "fresh_metadata.csv")
assert len(fresh) == 2_200
assert len({row["record_id"] for row in fresh}) == 2_200
with np.load(BATCH / "shipboard_short_circuit" / "fresh_00000.npz") as raw:
    assert raw["Ia"].shape == raw["Ib"].shape == raw["Ic"].shape == (2_000,)

bench = json.loads((BATCH / "robotrack" / "bench_api.json").read_text())
train = json.loads((BATCH / "robotrack" / "train_api.json").read_text())
assert bench["sha"] == "bc0dc38cafc0737505c42592401efa342c3f4fa5"
assert bench["usedStorage"] == 921_148_948 and len(bench["siblings"]) == 841
assert train["sha"] == "b2d8d2417b70c4ed87e76c8d7e682e491548dbb7"
assert train["usedStorage"] == 18_776_526_195 and len(train["siblings"]) == 6_605
assert len(rows(BATCH / "robotrack" / "egoexo4d_clips.csv")) == 42

print("PASS: 205 datasets, 202 papers, two additions and RoboTrack fixed-revision correction verified")
