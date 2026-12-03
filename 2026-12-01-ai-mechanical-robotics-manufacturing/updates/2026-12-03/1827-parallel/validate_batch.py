#!/usr/bin/env python3
"""Validate 18:27 core-table integration and evidence-package presence."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[2]


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        result = list(reader)
    assert reader.fieldnames
    assert all(None not in row and all(value is not None for value in row.values()) for row in result)
    return result


def main() -> None:
    datasets = rows(ROOT / "datasets.csv")
    papers = rows(ROOT / "papers" / "papers.csv")
    added_datasets = rows(BATCH / "datasets_added.csv")
    added_papers = rows(BATCH / "papers_added.csv")
    corrections = rows(BATCH / "corrections.csv")

    assert len(datasets) == 103
    assert len(papers) == 97
    assert len({row["dataset_id"] for row in datasets}) == len(datasets)
    assert len({row["paper_id"] for row in papers}) == len(papers)
    assert [row["dataset_id"] for row in added_datasets] == ["D108", "D109", "D110"]
    assert [row["paper_id"] for row in added_papers] == ["P95", "P96", "P97"]
    assert len(corrections) == 9
    assert Counter(row["domain_zh"] for row in datasets) == {
        "机械": 22,
        "机器人": 32,
        "机电一体化": 22,
        "智能制造": 27,
    }

    core_datasets = {row["dataset_id"]: row for row in datasets}
    core_papers = {row["paper_id"]: row for row in papers}
    for row in added_datasets:
        assert core_datasets[row["dataset_id"]] == row
        assert (ROOT / row["included_directory"]).is_dir()
    for row in added_papers:
        assert core_papers[row["paper_id"]] == row

    for dirname in (
        "wavy_channel_v7",
        "armbench_stow_forest",
        "susu_immf",
        "d38_assembly_gnn_correction",
        "d66_roboinf_correction",
        "d88_bi3_correction",
    ):
        assert (BATCH / dirname / "README.md").is_file()
        assert (BATCH / dirname / "SHA256SUMS").is_file()

    print("PASS: 103 datasets, 97 papers, D108-D110/P95-P97, 9 corrections")


if __name__ == "__main__":
    main()
