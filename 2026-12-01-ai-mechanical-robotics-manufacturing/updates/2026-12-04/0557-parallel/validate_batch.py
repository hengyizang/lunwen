#!/usr/bin/env python3
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent

datasets = list(csv.DictReader((ROOT / "datasets.csv").open(encoding="utf-8")))
papers = list(csv.DictReader((ROOT / "papers/papers.csv").open(encoding="utf-8")))
assert len(datasets) == 150 and len({r["dataset_id"] for r in datasets}) == 150
assert len(papers) == 151 and len({r["paper_id"] for r in papers}) == 151
assert [r["dataset_id"] for r in csv.DictReader((BATCH / "datasets_added.csv").open())] == ["D156", "D157"]
assert [r["paper_id"] for r in csv.DictReader((BATCH / "papers_added.csv").open())] == ["P150", "P151"]

by_d = {r["dataset_id"]: r for r in datasets}
for did, pid in (("D156", "P150"), ("D157", "P151")):
    row = by_d[did]
    assert row["paper_id"] == pid
    assert row["dataset_license"] and row["ai_model_zh"] and row["tested_protocol_or_result_zh"]
    assert (ROOT / row["included_directory"]).is_dir()

rct = BATCH / "rct/representative"
assert len(list((rct / "contact_frames").glob("*.webp"))) == 16
assert len(list(csv.DictReader((rct / "press_metadata.csv").open()))) == 16
for line in (rct / "SHA256SUMS").read_text().splitlines():
    digest, rel = line.split("  ", 1)
    assert hashlib.sha256((rct / rel).read_bytes()).hexdigest() == digest

ins = BATCH / "inspecsafe/representative"
expected = {
    "original/coal_conveyor-Level02-SuspendedRail-002312-001.jpg": "d85b6086f93c6ec5b353b656c8562adced56d49bfd31a035903c6b49d1684dc2",
    "original/coal_conveyor-Level02-SuspendedRail-002312-001.json": "bcfe67bd3b52536c9abc501f53111e92a8b853af0830d6162a8b67edaebe47c4",
    "original/coal_conveyor-Level02-SuspendedRail-002312-001.txt": "87d0ee3a60691ac793593268c64a20daff2beb942a85d66fbe92daa8becd2777",
    "cleaned/coal_conveyor-Level02-SuspendedRail-002312-001.annotation.no-embedded-image.json": "0e401cafe7681bd1013ab9e6423ceb81dcb7c2dcac50ad50c2ce6d2290585ac8",
}
for rel, digest in expected.items():
    assert hashlib.sha256((ins / rel).read_bytes()).hexdigest() == digest
cleaned = json.loads((ins / "cleaned/coal_conveyor-Level02-SuspendedRail-002312-001.annotation.no-embedded-image.json").read_text())
assert "imageData" not in cleaned and len(cleaned["shapes"]) == 9
zen = json.loads((BATCH / "inspecsafe/zenodo_19885643.json").read_text())
assert zen["metadata"]["version"] == "1.0.1"
assert sum(f["size"] for f in zen["files"]) == 24086182314

snap = {r["dataset"]: r for r in csv.DictReader((BATCH / "corrections/fixed_snapshot.csv").open())}
assert snap["SimSure-100K"]["revision"] == "30ec04ed3905ce49d55141075f07061885e59c5a"
assert snap["EgoSteer-Egocentric"]["revision"] == "38a7319f759f7f0b9da53514cfb1f08438835c19"
assert len(list(csv.DictReader((BATCH / "corrections/simsure_added_visual_ids.csv").open()))) == 113
assert len(list(csv.DictReader((BATCH / "corrections/egosteer_added_videos.csv").open()))) == 308

print("OK: 150 datasets, 151 papers; two additions and two fixed-revision corrections validated")
