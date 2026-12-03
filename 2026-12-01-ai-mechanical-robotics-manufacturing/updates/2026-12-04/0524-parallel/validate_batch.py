#!/usr/bin/env python3
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent

datasets = list(csv.DictReader((ROOT / "datasets.csv").open(encoding="utf-8")))
papers = list(csv.DictReader((ROOT / "papers/papers.csv").open(encoding="utf-8")))
assert len(datasets) == 148 and len({r["dataset_id"] for r in datasets}) == 148
assert len(papers) == 149 and len({r["paper_id"] for r in papers}) == 149
assert [r["dataset_id"] for r in csv.DictReader((BATCH / "datasets_added.csv").open())] == ["D152", "D153", "D154", "D155"]
assert [r["paper_id"] for r in csv.DictReader((BATCH / "papers_added.csv").open())] == ["P146", "P147", "P148", "P149"]

by_d = {r["dataset_id"]: r for r in datasets}
for did in ("D152", "D153", "D154", "D155"):
    row = by_d[did]
    assert row["ai_model_zh"] and row["tested_protocol_or_result_zh"] and row["dataset_license"]
    assert (ROOT / row["included_directory"]).is_dir()

olbc = list(csv.DictReader((BATCH / "olbc/records_manifest.csv").open()))
assert len(olbc) == 18 and sum(int(r["bytes"]) for r in olbc) == 384713964328
assert sum(int(r["file_count"]) for r in olbc) == 36

crash = list(csv.DictReader((BATCH / "crash_box/cleaned_dataset.csv").open()))
assert len(crash) == 7296
ids = {}
for r in crash:
    ids.setdefault(r["simulation_ID"], []).append(float(r["timestamp"]))
assert len(ids) == 96 and all(len(v) == 76 for v in ids.values())
assert all(sorted(v) == list(range(0, 151, 2)) for v in ids.values())
rep = list(csv.DictReader((BATCH / "crash_box/representative_6shapes.csv").open()))
assert len(rep) == 456 and len({r["simulation_ID"] for r in rep}) == 6

meta = list(csv.DictReader((BATCH / "sts2r/STS2R_metadata.csv").open()))
assert len(meta) == 1067 and sum(int(r["point_count"]) for r in meta) == 214781495
subset = BATCH / "sts2r/real_test_prototype_A_100_even4096.txt"
assert len(subset.read_text().splitlines()) == 4096
assert hashlib.sha256(subset.read_bytes()).hexdigest() == "55023727e766e8ff6f0be4711a0a8b77a75071510d69c6a8e31dc391c45a80b1"

isp = list(csv.DictReader((BATCH / "isp_ad/files_manifest.csv").open()))
assert len(isp) == 8 and sum(int(r["bytes"]) for r in isp) == 18634823055

snap = {r["dataset"]: r for r in csv.DictReader((BATCH / "corrections/fixed_snapshot.csv").open())}
assert snap["SimSure-100K"]["revision"] == "a7249542ea2023905988ee7626f25f9b62b75496"
assert snap["EgoSteer-Egocentric"]["revision"] == "2eb86b5844cba37b012a8aae34b9cdc48ad3dea8"
assert len(list(csv.DictReader((BATCH / "corrections/simsure_added_visual_ids.csv").open()))) == 75
assert len(list(csv.DictReader((BATCH / "corrections/egosteer_added_videos.csv").open()))) == 264

print("OK: 148 datasets, 149 papers; four additions and two fixed-revision corrections validated")
