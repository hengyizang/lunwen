#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
from collections import Counter
from pathlib import Path


BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def check_sha(root: Path) -> None:
    for line in (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        path = root / relative
        assert path.is_file(), path
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, path


datasets = rows(PROJECT / "datasets.csv")
papers = rows(PROJECT / "papers" / "papers.csv")
added_datasets = rows(BATCH / "datasets_added.csv")
added_papers = rows(BATCH / "papers_added.csv")
assert len(datasets) == 113
assert len(papers) == 107
assert [r["dataset_id"] for r in added_datasets] == [f"D{i}" for i in range(116, 121)]
assert [r["paper_id"] for r in added_papers] == [f"P{i}" for i in range(103, 108)]
assert len({r["dataset_id"] for r in datasets}) == len(datasets)
assert len({r["paper_id"] for r in papers}) == len(papers)

dataset_by_id = {r["dataset_id"]: r for r in datasets}
paper_by_id = {r["paper_id"]: r for r in papers}
for row in datasets:
    assert row["official_url"] and row["version_or_revision"] and row["dataset_license"]
    assert row["ai_model_zh"] and row["tested_protocol_or_result_zh"]
    for paper_id in filter(None, row["paper_id"].split("|")):
        assert paper_id in paper_by_id, (row["dataset_id"], paper_id)
    if row["included_directory"]:
        assert (PROJECT / row["included_directory"]).is_dir(), row["included_directory"]
for row in papers:
    for dataset_id in filter(None, row["dataset_ids"].split("|")):
        assert dataset_id in dataset_by_id, (row["paper_id"], dataset_id)

assert Counter(r["domain_zh"] for r in datasets) == {"机械": 23, "机器人": 36, "机电一体化": 24, "智能制造": 30}
assert Counter(r["domain_zh"] for r in papers) == {"机械": 22, "机器人": 37, "机电一体化": 22, "智能制造": 26}

assert dataset_by_id["D111"]["version_or_revision"] == "v1；fixed record 20807885"
assert dataset_by_id["D111"]["first_release_date"] == "2026-11-16"
assert dataset_by_id["D111"]["version_release_date"] == "2026-11-16"
assert paper_by_id["P100"]["revision_date"] == "2026-08-13"
assert paper_by_id["P101"]["title"].endswith("Datasets, Software, and Simulation Environments")

assert dataset_by_id["D116"]["count"] == "2030016"
assert dataset_by_id["D117"]["count"] == "59646"
assert dataset_by_id["D118"]["count"] == "50"
assert "placement_success仅18/48和8/48" in dataset_by_id["D119"]["tested_protocol_or_result_zh"]
assert dataset_by_id["D120"]["count"] == "2512"
assert "0.1040/0.2809" in dataset_by_id["D120"]["tested_protocol_or_result_zh"]

for directory in [
    "war_imu_rtls", "vla_inference_budget", "dudu_bldc_15",
    "registration_to_manipulation", "hbaf_msm", "cross_rig_bearing", "core_corrections",
]:
    check_sha(BATCH / directory)

required = [
    BATCH / "war_imu_rtls/derived/audit_summary.json",
    BATCH / "vla_inference_budget/derived/primary_results.csv",
    BATCH / "dudu_bldc_15/raw/official/release_excerpt/data/analysis/motors_dudu_bldc_1_5.csv",
    BATCH / "registration_to_manipulation/derived/robot_trials.csv",
    BATCH / "hbaf_msm/cleaned/path_labels.csv",
    BATCH / "cross_rig_bearing/derived/audit_summary.json",
]
assert all(path.is_file() and path.stat().st_size > 0 for path in required)
oversize = [(p, p.stat().st_size) for p in BATCH.rglob("*") if p.is_file() and p.stat().st_size > 4_000_000]
assert not oversize, oversize

print({"status": "PASS", "datasets": len(datasets), "papers": len(papers)})

