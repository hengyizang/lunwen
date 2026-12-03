#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]


def rows(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


datasets = rows(PROJECT / "datasets.csv")
papers = rows(PROJECT / "papers" / "papers.csv")
assert len(datasets) == 118
assert len(papers) == 110
assert len({r["dataset_id"] for r in datasets}) == 118
assert len({r["paper_id"] for r in papers}) == 110
assert Counter(r["domain_zh"] for r in datasets) == {"机器人": 37, "智能制造": 31, "机电一体化": 26, "机械": 24}

by_d = {r["dataset_id"]: r for r in datasets}
by_p = {r["paper_id"]: r for r in papers}
assert set(by_d) >= {f"D{i}" for i in range(121, 126)}
assert set(by_p) >= {f"P{i}" for i in range(108, 111)}
assert by_p["P33"]["dataset_ids"] == "D121"
assert by_d["D119"]["doi"] == "10.5281/zenodo.24756507"
assert by_d["D119"]["version_release_date"] == "2026-12-02"
assert "38/48" in by_d["D119"]["tested_protocol_or_result_zh"]

for row in datasets:
    for pid in filter(None, re.split(r"[;|]", row["paper_id"])):
        assert pid in by_p, (row["dataset_id"], pid)
for row in papers:
    for did in filter(None, re.split(r"[;|]", row["dataset_ids"])):
        assert did in by_d, (row["paper_id"], did)
for did in [f"D{i}" for i in range(121, 126)]:
    path = PROJECT / by_d[did]["included_directory"]
    assert path.is_dir(), (did, path)

dois = [r["doi"].strip().lower() for r in datasets if r["doi"].strip()]
paper_dois = [r["identifier"].strip().lower() for r in papers if r["identifier"].startswith("10.")]
assert len(dois) == len(set(dois))
assert len(paper_dois) == len(set(paper_dois))

for manifest in sorted(BATCH.rglob("SHA256SUMS")):
    if manifest == BATCH / "SHA256SUMS":
        continue
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split(None, 1)
        target = manifest.parent / rel.strip()
        assert target.is_file(), (manifest, rel)
        assert hashlib.sha256(target.read_bytes()).hexdigest() == digest, (manifest, rel)

assert len(rows(BATCH / "datasets_added.csv")) == 5
assert len(rows(BATCH / "papers_added.csv")) == 3
assert len(rows(BATCH / "corrections.csv")) == 7
print("batch validation passed")
