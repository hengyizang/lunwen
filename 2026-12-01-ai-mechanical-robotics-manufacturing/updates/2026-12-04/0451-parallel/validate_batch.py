#!/usr/bin/env python3
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent

datasets = list(csv.DictReader((ROOT / "datasets.csv").open(encoding="utf-8")))
papers = list(csv.DictReader((ROOT / "papers/papers.csv").open(encoding="utf-8")))
assert len(datasets) == 144 and len({r["dataset_id"] for r in datasets}) == 144
assert len(papers) == 145 and len({r["paper_id"] for r in papers}) == 145
assert [r["dataset_id"] for r in list(csv.DictReader((BATCH / "datasets_added.csv").open(encoding="utf-8")))] == [f"D{i}" for i in range(146, 152)]
assert [r["paper_id"] for r in list(csv.DictReader((BATCH / "papers_added.csv").open(encoding="utf-8")))] == [f"P{i}" for i in range(139, 146)]

by_d = {r["dataset_id"]: r for r in datasets}
for did in ["D146", "D147", "D148", "D149", "D150", "D151"]:
    row = by_d[did]
    assert row["ai_model_zh"] and row["tested_protocol_or_result_zh"] and row["dataset_license"]
    assert (ROOT / row["included_directory"]).is_dir()

split = json.loads((BATCH / "tango/production_split.json").read_text())
assert {k: len(v) for k, v in split.items()} == {"train": 1400, "val": 200, "test": 400}
sets = [set(split[k]) for k in ("train", "val", "test")]
assert sum(map(len, sets)) == len(set().union(*sets)) == 2000

turning = list(csv.DictReader((BATCH / "turning/turning_representative_400_rows.csv").open(encoding="utf-8")))
assert len(turning) == 400
usd = list(csv.DictReader((BATCH / "usdcraft/usdcraft_manifest_representative.csv").open(encoding="utf-8")))
assert len(usd) == 14

ego = json.loads((BATCH / "corrections/egosteer_info_40ac426.json").read_text())
assert sum(v["total_episodes"] for v in ego.values()) == 3001216
assert sum(v["total_frames"] for v in ego.values()) == 974544367
tree = json.loads((BATCH / "corrections/egosteer_tree_counts_40ac426.json").read_text())
assert tree["revision"] == "40ac426d41b042d589ab64f24243496975459600"
assert tree["live_files"] == 11070 and tree["live_tree_bytes"] == 1806479484970
assert tree["egocentric_100k_data_parquet_files"] == 7810
assert tree["egocentric_100k_rgb_mp4_files"] == 1950

print("OK: 144 datasets, 145 papers; six new datasets, seven new papers; artifacts and fixed snapshots validated")
