from __future__ import annotations

import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


datasets = rows(ROOT / "datasets.csv")
papers = rows(ROOT / "papers/papers.csv")
assert len(datasets) == 138
assert len(papers) == 138
assert len({r["dataset_id"] for r in datasets}) == 138
assert len({r["paper_id"] for r in papers}) == 138

by_d = {r["dataset_id"]: r for r in datasets}
by_p = {r["paper_id"]: r for r in papers}
assert by_d["D12"]["count"] == "3718"
assert "62e35f8f4904" in by_d["D139"]["version_or_revision"]
assert by_d["D145"]["paper_id"] == "P138"
assert by_p["P137"]["identifier"] == "2607.24481"
assert by_p["P138"]["identifier"] == "10.1109/ACCESS.2026.3749177"

for line in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    expected, rel = line.split("  ", 1)
    got = hashlib.sha256((HERE / rel).read_bytes()).hexdigest()
    assert got == expected, (rel, expected, got)

print("0428 batch validation passed: 138 datasets, 138 papers, all listed hashes match")
