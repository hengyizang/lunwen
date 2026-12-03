#!/usr/bin/env python3
"""Validate the 23:42 Shanghai batch and its merged core indexes."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[2]


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def sha256(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def sha256_parts(pattern: str) -> str:
    value = hashlib.sha256()
    matched = sorted(ROOT.glob(pattern))
    assert matched, pattern
    for path in matched:
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                value.update(chunk)
    return value.hexdigest()


def join_parts(pattern: str, target: Path) -> None:
    matched = sorted(ROOT.glob(pattern))
    assert matched, pattern
    with target.open("wb") as output:
        for path in matched:
            with path.open("rb") as handle:
                for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                    output.write(chunk)


datasets = rows(PROJECT / "datasets.csv")
papers = rows(PROJECT / "papers" / "papers.csv")
assert len(datasets) == 128, len(datasets)
assert len(papers) == 122, len(papers)
assert len({row["dataset_id"] for row in datasets}) == len(datasets)
assert len({row["paper_id"] for row in papers}) == len(papers)
assert Counter(row["domain_zh"] for row in datasets) == {
    "机械": 26, "机器人": 41, "机电一体化": 29, "智能制造": 32,
}
dataset_ids = {row["dataset_id"] for row in datasets}
assert {"D132", "D133", "D134", "D135"} <= dataset_ids
assert {"P118", "P119", "P120", "P121", "P122"} <= {row["paper_id"] for row in papers}
for row in papers:
    normalized_ids = row["dataset_ids"].replace(";", ",").replace("|", ",")
    for dataset_id in filter(None, (item.strip() for item in normalized_ids.split(","))):
        assert dataset_id in dataset_ids, (row["paper_id"], dataset_id)
paper_ids = {row["paper_id"] for row in papers}
for row in datasets:
    for paper_id in filter(None, (item.strip() for item in row["paper_id"].replace(";", "|").split("|"))):
        assert paper_id in paper_ids, (row["dataset_id"], paper_id)
    if row["included_directory"]:
        assert (PROJECT / row["included_directory"].split("；")[0]).is_dir(), row["dataset_id"]
assert len([row["doi"].lower() for row in datasets if row["doi"]]) == len({row["doi"].lower() for row in datasets if row["doi"]})
assert len([row["identifier"].lower() for row in papers if row["identifier"]]) == len({row["identifier"].lower() for row in papers if row["identifier"]})

d29 = next(row for row in datasets if row["dataset_id"] == "D29")
p23 = next(row for row in papers if row["paper_id"] == "P23")
assert "545/590" in d29["scope_note_zh"]
assert "545/590" in p23["limitation_zh"]
assert len(rows(ROOT / "datasets_added.csv")) == 4
assert len(rows(ROOT / "papers_added.csv")) == 5
assert rows(ROOT / "corrections.csv")
for row in rows(ROOT / "datasets_added.csv"):
    for field in (
        "official_url", "version_or_revision", "first_release_date", "version_release_date",
        "count", "unit_zh", "dataset_license", "scope_note_zh", "ai_model_zh",
        "tested_protocol_or_result_zh", "evidence_type_zh", "ai_evidence_url",
    ):
        assert row[field].strip(), (row["dataset_id"], field)

expected = {
    "neso18k/neso18k_first_trajectory_raw.parquet": "415670fd4cef110699176bd7b5f26e669163da4f80be6cba2fcf243d3c790623",
    "langfabric_correction/LangFabric_representative_subset.zip": "f259a78fe8ed78681ad6e4bb47d940fced5fe0505ab178212be022d15c5af4c3",
}
for relative, digest in expected.items():
    assert sha256(ROOT / relative) == digest, relative
assert sha256_parts("apro/raw/R1-1.parquet.part*") == "9e467a748ea79f3943c74e81ca3f4df9513aa5cce943474840f3db1e3e6f2184"
assert sha256_parts("phone_tof/mva_numeric_reproduction.zip.part*") == "3c22199eb5a8ac78c8a3b2d204957e9fc7c667e4748ce3f901cfdf52dfff66e0"

for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    digest, relative = line.split("  ", 1)
    assert sha256(ROOT / relative) == digest, relative

inventory = json.loads((ROOT / "apro" / "derived" / "inventory.json").read_text(encoding="utf-8"))
assert inventory["rows"] == 50 and inventory["unique_ids"] == 50
neso = json.loads((ROOT / "neso18k" / "audit_summary.json").read_text(encoding="utf-8"))
assert neso["representative_raw_subset"]["roundtrip_equal_to_source_row"] is True
assert neso["source"]["rows"] == 96

with tempfile.TemporaryDirectory() as temporary:
    numeric_zip = Path(temporary) / "mva_numeric_reproduction.zip"
    join_parts("phone_tof/mva_numeric_reproduction.zip.part*", numeric_zip)
    with zipfile.ZipFile(numeric_zip) as archive:
        archive.extractall(temporary)
    verifier = next(Path(temporary).rglob("verify_tables.py"))
    result = subprocess.run(
        [sys.executable, "-I", str(verifier)],
        check=True, text=True, capture_output=True,
    )
    assert "PASS: 2732 checks" in result.stdout

print("PASS: 128 datasets, 122 papers, 4 additions, 5 papers, D29/P23 correction")
print("PASS: APRO, Neso-18K and LangFabric representative artifacts match SHA-256")
print("PASS: Phone+ToF numerical package passed 2732 checks")
