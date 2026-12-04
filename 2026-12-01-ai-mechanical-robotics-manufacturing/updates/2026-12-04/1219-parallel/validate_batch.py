#!/usr/bin/env python3
"""Structural validation for the 2026-12-04 12:19 batch."""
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
    assert [r["dataset_id"] for r in added_d] == [f"D{i}" for i in range(189, 195)]
    assert [r["paper_id"] for r in added_p] == [f"P{i}" for i in range(183, 188)]
    master_d = rows(ROOT / "datasets.csv")
    master_p = rows(ROOT / "papers" / "papers.csv")
    assert len(master_d) == len({r["dataset_id"] for r in master_d}) == 187
    assert len(master_p) == len({r["paper_id"] for r in master_p}) == 187
    assert {r["dataset_id"] for r in added_d} <= {r["dataset_id"] for r in master_d}
    assert {r["paper_id"] for r in added_p} <= {r["paper_id"] for r in master_p}
    for dirname in ("mcc5_ottawa_v3", "bldc_lsec", "shapegen3dcp_v11", "redphys", "cryo_fib_hackathon", "wetop_bench"):
        verify_manifest(HERE / dirname)
    # No unlicensed ShapeGen contour/workbook or mixed-license RedPhys images are redistributed.
    assert not list((HERE / "shapegen3dcp_v11").rglob("*_num.txt"))
    assert not list((HERE / "shapegen3dcp_v11").rglob("*.xlsx"))
    assert not list((HERE / "redphys").rglob("*.png"))
    assert not list((HERE / "redphys").rglob("*.jpg"))
    assert not list((HERE / "redphys").rglob("*.jsonl"))
    print("PASS: 6 datasets, 5 research records, all package manifests verified")


if __name__ == "__main__":
    main()
