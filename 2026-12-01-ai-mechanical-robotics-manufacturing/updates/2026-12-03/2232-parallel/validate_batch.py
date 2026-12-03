#!/usr/bin/env python3
from __future__ import annotations

import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path


batch = Path(__file__).resolve().parent
project = batch.parents[2]


def read_csv(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


datasets = read_csv(project / "datasets.csv")
papers = read_csv(project / "papers" / "papers.csv")
added_datasets = read_csv(batch / "datasets_added.csv")
added_papers = read_csv(batch / "papers_added.csv")

assert len(datasets) == 124
assert len(papers) == 117
assert len({row["dataset_id"] for row in datasets}) == len(datasets)
assert len({row["paper_id"] for row in papers}) == len(papers)
assert [row["dataset_id"] for row in added_datasets] == [f"D{i}" for i in range(126, 132)]
assert [row["paper_id"] for row in added_papers] == [f"P{i}" for i in range(111, 118)]

domains = Counter(row["domain_zh"] for row in datasets)
assert domains == {"机械": 26, "机器人": 38, "机电一体化": 28, "智能制造": 32}

dataset_ids = {row["dataset_id"] for row in datasets}
paper_ids = {row["paper_id"] for row in papers}
for row in datasets:
    for paper_id in filter(None, row["paper_id"].replace(";", "|").split("|")):
        assert paper_id in paper_ids
    if row["included_directory"]:
        assert (project / row["included_directory"]).is_dir(), row["dataset_id"]
for row in papers:
    for dataset_id in filter(None, row["dataset_ids"].replace(";", "|").split("|")):
        assert dataset_id in dataset_ids, (row["paper_id"], dataset_id)

dataset_dois = [row["doi"].lower() for row in datasets if row["doi"]]
paper_identifiers = [row["identifier"].lower() for row in papers if row["identifier"]]
assert len(dataset_dois) == len(set(dataset_dois))
assert len(paper_identifiers) == len(set(paper_identifiers))

for row in added_datasets:
    for field in (
        "official_url", "version_or_revision", "first_release_date", "version_release_date",
        "count", "unit_zh", "dataset_license", "scope_note_zh", "ai_model_zh",
        "tested_protocol_or_result_zh", "evidence_type_zh", "ai_evidence_url",
    ):
        assert row[field].strip(), (row["dataset_id"], field)

predist = json.loads((batch / "predist" / "audit_output" / "audit_summary.json").read_text())
assert predist["archive_bytes"] == 266_814_500
assert predist["archive_md5"] == "298b6425df12ee0d93c05bd67efa3b75"
assert predist["operational_files"] == 93
assert predist["operational_rows"] == 11_930_730
assert predist["subset_rows"] == 2016

with gzip.open(batch / "predist" / "audit_output" / "representative_subset.csv.gz", "rt", encoding="utf-8") as handle:
    assert sum(1 for _ in csv.DictReader(handle)) == 2016

smaw = json.loads((batch / "smaw" / "audit_summary.json").read_text())
assert smaw["official_file_count"] == 18_001
assert smaw["test_unique_acquisition_ids"] == 47
assert smaw["test_acquisition_ids_seen_outside_test"] == 46

phys = json.loads((batch / "physiomniduplex_bench" / "inventory_summary.json").read_text())
assert phys["file_count"] == 7837

for manifest in [batch / "SHA256SUMS", *[p for p in batch.glob("*/SHA256SUMS")]]:
    root = manifest.parent
    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, rel = line.split("  ", 1)
        path = root / rel
        assert path.is_file(), (manifest, rel)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, (manifest, rel)

readme = (project / "README.md").read_text(encoding="utf-8")
assert "核心清单含 124 个数据集，文献表含 117 条研究记录" in readme
assert "updates/2026-12-03/2232-parallel/" in readme
print("validation: PASS")
