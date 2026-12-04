#!/usr/bin/env python3
"""Validate IDs, experiment units, immutable snapshots and checksums."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


datasets = rows(ROOT / "datasets.csv")
papers = rows(ROOT / "papers" / "papers.csv")
assert len(datasets) == 161, len(datasets)
assert len(papers) == 162, len(papers)
assert len({x["dataset_id"] for x in datasets}) == len(datasets)
assert len({x["paper_id"] for x in papers}) == len(papers)
d = {x["dataset_id"]: x for x in datasets}
p = {x["paper_id"]: x for x in papers}
assert list(d)[-6:] == [f"D{i}" for i in range(163, 169)]
assert list(p)[-6:] == [f"P{i}" for i in range(157, 163)]
for did, pid in zip(range(163, 169), range(157, 163)):
    assert d[f"D{did}"]["paper_id"] == f"P{pid}"
    assert p[f"P{pid}"]["dataset_ids"] == f"D{did}"

assert d["D163"]["count"] == "160 / 320"
assert "30210 / 151050" == d["D164"]["count"]
assert d["D165"]["count"] == "1004584"
assert "1604 train/307 validation/294 reserved test" in d["D166"]["scope_note_zh"]
assert d["D167"]["count"] == "562"
assert d["D168"]["count"] == "1664 / 332800"
assert d["D161"]["count"] == "855 / 1115"
assert "6aeffbcbe5f8" in d["D141"]["version_or_revision"]
assert p["P155"]["revision_date"] == ""
assert p["P156"]["revision_date"] == ""
assert p["P160"]["publication_type"] == "research artifact"

geo = BATCH / "geopinonet" / "GeoPINONet_results_v2.zip"
assert geo.stat().st_size == 483346
assert hashlib.md5(geo.read_bytes()).hexdigest() == "148390d014d5f84b1c6c89cc7f1a83f2"
assert len(rows(BATCH / "geopinonet" / "archive_inventory.csv")) == 33

conform_receipt = json.loads((BATCH / "conform_mv" / "source_archive_receipt.json").read_text())
assert conform_receipt["upstream_bytes"] == 15866514
assert conform_receipt["upstream_md5"] == "b44d8adf3105dd5a4f83a529c6eeb399"
assert conform_receipt["cleaned_rows"] == 763
assert len(rows(BATCH / "conform_mv" / "audiojack_test_sample_scores_clean.csv")) == 763

smart = json.loads((BATCH / "smart_data" / "snapshot_summary.json").read_text())
assert smart["data_files"] == 504
assert smart["data_logical_bytes"] == 2028760263759
assert smart["model_logical_bytes"] == 9694391588

hyd = BATCH / "hydraulic_sensor_loss" / "reproducibility_bundle.zip"
assert hyd.stat().st_size == 4006135
assert hashlib.md5(hyd.read_bytes()).hexdigest() == "4c96ac3c7f7091864bc5749701add964"
assert len(rows(BATCH / "hydraulic_sensor_loss" / "archive_inventory.csv")) == 104

hand = json.loads((BATCH / "handumi" / "snapshot_summary.json").read_text())
assert hand["raw"]["logical_bytes"] == 8073048051
assert hand["piper"]["logical_bytes"] == 5017013393
assert hand["act"]["license_tags"] == ["license:apache-2.0"]
assert hand["pi05"]["license_tags"] == ["license:gemma"]

turbo = BATCH / "turbofan_fdi" / "turbofan_fdi_v1.1_ds03_test_one_engine_per_family.csv"
assert turbo.stat().st_size == 4226010
assert sha(turbo) == "e3e41933a6ae55614c32e996a5043bce160ed334d6827a731f5f1c7fbaeb1ac0"
assert len(rows(turbo)) == 5600

print("OK: 161 datasets, 162 research records, 6 additions, 4 corrections")
