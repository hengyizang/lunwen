#!/usr/bin/env python3
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def load(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))

datasets = load(ROOT / "datasets.csv")
papers = load(ROOT / "papers" / "papers.csv")
added_d = load(HERE / "datasets_added.csv")
added_p = load(HERE / "papers_added.csv")
assert len(datasets) == 168, len(datasets)
assert len(papers) == 169, len(papers)
assert [row["dataset_id"] for row in added_d] == [f"D{i}" for i in range(169, 176)]
assert [row["paper_id"] for row in added_p] == [f"P{i}" for i in range(163, 170)]
for row in added_d:
    for field in ("official_url", "version_or_revision", "first_release_date", "count", "unit_zh", "dataset_license", "ai_model_zh", "tested_protocol_or_result_zh", "evidence_type_zh", "ai_evidence_url"):
        assert row[field].strip(), (row["dataset_id"], field)
    assert (ROOT / row["included_directory"]).is_dir(), row["included_directory"]
for row in added_p:
    for field in ("title", "publication_type", "primary_date", "identifier", "dataset_ids", "method_zh", "limitation_zh"):
        assert row[field].strip(), (row["paper_id"], field)
print("OK: 168 datasets, 169 research records, 7 additions")
