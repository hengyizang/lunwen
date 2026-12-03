#!/usr/bin/env python3
"""Validate batch/core consistency without network access."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


datasets = rows(PROJECT / "datasets.csv")
papers = rows(PROJECT / "papers" / "papers.csv")
added_datasets = rows(BATCH / "datasets_added.csv")
added_papers = rows(BATCH / "papers_added.csv")

assert len(datasets) == 108, len(datasets)
assert len(papers) == 102, len(papers)
assert len({row["dataset_id"] for row in datasets}) == 108
assert len({row["paper_id"] for row in papers}) == 102

dataset_by_id = {row["dataset_id"]: row for row in datasets}
paper_by_id = {row["paper_id"]: row for row in papers}
assert [row["dataset_id"] for row in added_datasets] == ["D111", "D112", "D113", "D114", "D115"]
assert [row["paper_id"] for row in added_papers] == ["P98", "P99", "P100", "P101", "P102"]
assert all(dataset_by_id[row["dataset_id"]] == row for row in added_datasets)
assert all(paper_by_id[row["paper_id"]] == row for row in added_papers)

for row in datasets:
    for paper_id in filter(None, row["paper_id"].split("|")):
        assert paper_id in paper_by_id, (row["dataset_id"], paper_id)
    if row["included_directory"]:
        assert (PROJECT / row["included_directory"]).is_dir(), row["included_directory"]
for row in papers:
    for dataset_id in filter(None, row["dataset_ids"].split("|")):
        assert dataset_id in dataset_by_id, (row["paper_id"], dataset_id)

assert dataset_by_id["D88"]["version_release_date"] == "2026-12-02"
assert dataset_by_id["D110"]["version_release_date"] == "2026-10-08"
assert dataset_by_id["D90"]["paper_id"] == "P82|P98"
assert paper_by_id["P98"]["dataset_ids"] == "D90"

domains = Counter(row["domain_zh"] for row in datasets)
assert domains == {"机械": 23, "机器人": 34, "机电一体化": 23, "智能制造": 28}, domains

oversize = [(path, path.stat().st_size) for path in BATCH.rglob("*") if path.is_file() and path.stat().st_size > 750_000]
assert not oversize, oversize

required = {
    "D111": BATCH / "natural_plastics" / "raw" / "Dataset.xlsx",
    "D112": BATCH / "vibration_rms_forecasting" / "derived" / "audit_summary.json",
    "D113": BATCH / "rapidata_robot_video" / "derived" / "first_rows_privacy_minimized.csv",
    "D114": BATCH / "sparc_lrc" / "raw" / "representative" / "day3_lanes123_first100.pcd",
    "D115": BATCH / "startup_bayesian" / "subset" / "representative_startup_currents_long.csv.gz",
}
assert all(path.is_file() and path.stat().st_size > 0 for path in required.values())

print({"status": "PASS", "datasets": len(datasets), "papers": len(papers), "domains": dict(domains)})
