#!/usr/bin/env python3
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


datasets = rows(HERE / "datasets_added.csv")
papers = rows(HERE / "papers_added.csv")
core_datasets = rows(ROOT / "datasets.csv")
core_papers = rows(ROOT / "papers" / "papers.csv")

assert [r["dataset_id"] for r in datasets] == ["D136", "D137", "D138"]
assert [r["paper_id"] for r in papers] == ["P123", "P124", "P125", "P126", "P127"]
assert len(core_datasets) == 131, len(core_datasets)
assert len(core_papers) == 127, len(core_papers)
assert len({r["dataset_id"] for r in core_datasets}) == 131
assert len({r["paper_id"] for r in core_papers}) == 127

nav = HERE / "navocr"
old = json.loads((nav / "instances_test_30aa3a81e00072aca2c397ab1b4c676ec0ac3be6.json").read_text())
new = json.loads((nav / "instances_test_a69694eb26aa8cd5e1752329884b6cc308845652.json").read_text())
removed = json.loads((nav / "v1.0_removed_duplicate_boxes.json").read_text())
assert len(old["images"]) == len(new["images"]) == 1554
assert len(old["annotations"]) == 1695
assert len(new["annotations"]) == 1682
assert len(removed) == 13
assert len(rows(nav / "navocr_v1.0.1_annotations_clean.csv")) == 1682

expected = {
    "navocr/navocr_v1.0.1_annotations_clean.csv": "5b83b79595c95f7ed3bfe82303581bec004ecc863e79abbe1eb8031a6dec9e48",
    "navocr/instances_test_a69694eb26aa8cd5e1752329884b6cc308845652.json": "bf222b8a59ecb2a002a0771fc0084fe503dec44e5a2943ab96444269d9129690",
    "navocr/v1.0_removed_duplicate_boxes.json": "a3d1d4cbcb79c02671f46c529188de24e862ffacc83f26f5545d8db1ee37b606",
    "extreme_driving_irl/ExtremeDrivingIRL_Events_Inventory.pdf": "ef31ad008e6634cb170ff2a1a18c16748f78eb625634d95c439f343eaaad7f05",
    "extreme_driving_irl/ExtremeDrivingIRL_Features_Inventory.pdf": "192d0d1ce50cd4bcefc31c0cdc1ac1fbc5622c6ac6e50ca1662f672d7192728c",
    "extreme_driving_irl/ExtremeDrivingIRL_Opening_Processing.pdf": "63b8831b2b62cb57a4f4365373ee7414a16405ef0d7a562b53b2f4ffd387f710",
}
for rel, digest in expected.items():
    assert hashlib.sha256((HERE / rel).read_bytes()).hexdigest() == digest, rel

print("OK: 3 datasets, 5 papers, 131/127 core rows, NavOCR 1695→1682 (-13), representative checksums verified")
