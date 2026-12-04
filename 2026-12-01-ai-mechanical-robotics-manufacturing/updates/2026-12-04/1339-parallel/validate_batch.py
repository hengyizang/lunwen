#!/usr/bin/env python3
"""Structural and integrity validation for the 2026-12-04 13:39 batch."""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def rows(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def verify_manifest(directory: Path):
    for line in (directory / "SHA256SUMS").read_text().splitlines():
        digest, rel = line.split("  ", 1)
        path = directory / rel.removeprefix("./")
        assert path.is_file(), path
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, path


def main():
    added_d = rows(HERE / "datasets_added.csv")
    added_p = rows(HERE / "papers_added.csv")
    assert [r["dataset_id"] for r in added_d] == [f"D{i}" for i in range(195, 200)]
    assert [r["paper_id"] for r in added_p] == [f"P{i}" for i in range(188, 192)]
    master_d = rows(ROOT / "datasets.csv")
    master_p = rows(ROOT / "papers" / "papers.csv")
    assert len(master_d) == len({r["dataset_id"] for r in master_d}) == 192
    assert len(master_p) == len({r["paper_id"] for r in master_p}) == 191
    assert {r["dataset_id"] for r in added_d} <= {r["dataset_id"] for r in master_d}
    assert {r["paper_id"] for r in added_p} <= {r["paper_id"] for r in master_p}
    for dirname in ("humanoid_executability", "waam_ornl_agentic", "laplacediag_tep", "seeingtouch", "propeller_arm_surrogate"):
        verify_manifest(HERE / dirname)
    assert not list((HERE / "waam_ornl_agentic").rglob("*.zip"))
    assert not list((HERE / "laplacediag_tep").rglob("*.RData"))
    assert not list((HERE / "seeingtouch").rglob("*.mp4"))
    assert not list((HERE / "seeingtouch").rglob("*.parquet"))
    print("PASS: 5 datasets, 4 papers, all package manifests verified")


if __name__ == "__main__":
    main()
