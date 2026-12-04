#!/usr/bin/env python3
"""Structural, source-integrity and experiment-unit validation for the 14:58 batch."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def csv_rows(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def digest(path: Path, algo: str = "sha256") -> str:
    h = hashlib.new(algo)
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def verify_manifest(directory: Path) -> None:
    for line in (directory / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        expected, rel = line.split("  ", 1)
        path = directory / rel.removeprefix("./")
        assert path.is_file(), path
        assert digest(path) == expected, path


def main() -> None:
    added_d = csv_rows(HERE / "datasets_added.csv")
    added_p = csv_rows(HERE / "papers_added.csv")
    assert [r["dataset_id"] for r in added_d] == [f"D{i}" for i in range(200, 206)]
    assert [r["paper_id"] for r in added_p] == ["P192", "P193", "P194"]
    master_d = csv_rows(ROOT / "datasets.csv")
    master_p = csv_rows(ROOT / "papers" / "papers.csv")
    assert len(master_d) == len({r["dataset_id"] for r in master_d}) == 198
    assert len(master_p) == len({r["paper_id"] for r in master_p}) == 194

    # BWB: official package metadata, four-stratum subset, representative complete runs.
    bwb = HERE / "bwb_equal_budget"
    rec = json.loads((bwb / "zenodo_record_24769863.json").read_text(encoding="utf-8"))
    files = {x["key"]: x for x in rec["files"]}
    assert files["data_and_code.zip"]["size"] == 97120585
    assert files["data_and_code.zip"]["checksum"] == "md5:e28909faa89ba660d67088ed1da147df"
    subset = csv_rows(bwb / "original_campaign_subset_200.csv")
    assert len(subset) == 200
    assert Counter((r["phase"], r["is_valid"].lower()) for r in subset) == {
        ("phase1_pool", "false"): 50, ("phase1_pool", "true"): 50,
        ("phase2_search", "false"): 50, ("phase2_search", "true"): 50,
    }
    runs = sorted((bwb / "representative_runs").glob("*.csv"))
    assert len(runs) == 8 and all(len(csv_rows(p)) == 287 for p in runs)
    summary = json.loads((bwb / "v4_summary.json").read_text(encoding="utf-8"))
    assert summary["arms"]["Turbo"]["n"] == 20
    assert round(summary["arms"]["Turbo"]["mean"], 1) == 396.8
    assert summary["arms"]["ALR"]["n"] == 20
    assert round(summary["pairs"]["TurbovALR"]["d"], 1) == 5.3

    # RPM-GPT: complete Zenodo bytes/MD5 and byte-identical cleaned-table rebuild.
    rpm = HERE / "rpm_gpt"
    z = json.loads((rpm / "zenodo_record_14182650.json").read_text(encoding="utf-8"))
    official = {x["key"]: x for x in z["files"]}
    xlsx = sorted(rpm.glob("*.xlsx"))
    assert len(xlsx) == 10 and sum(p.stat().st_size for p in xlsx) == 172862
    for p in xlsx:
        assert p.stat().st_size == official[p.name]["size"]
        assert "md5:" + digest(p, "md5") == official[p.name]["checksum"]
    clean = rpm / "rpm_gpt_granite_reliable_range.csv"
    assert len(csv_rows(clean)) == 314
    assert digest(clean) == "a1c736394638ead7fee844c2c1f244ac2c101725076f09a2879d353d1876c098"
    with tempfile.TemporaryDirectory() as td:
        rebuilt = Path(td) / "rebuilt.csv"
        subprocess.run(["python", str(rpm / "build_granite_subset.py"), str(rpm), str(rebuilt)], check=True)
        assert rebuilt.read_bytes() == clean.read_bytes()

    # TacFiLM: pinned full tree, byte inventory and split episode totals.
    tac = HERE / "tacfilm"
    inv = csv_rows(tac / "file_inventory.csv")
    assert len(inv) == 108 and sum(int(r["size"]) for r in inv) == 9795382842
    eps = Counter()
    for p in (tac / "dataset_info").glob("*.json"):
        info = json.loads(p.read_text(encoding="utf-8"))
        assert info["version"] == "1.0.0"
        for split in info["splits"]:
            eps[split["name"]] += sum(int(x) for x in split["shardLengths"])
    assert eps == {"train": 279, "val": 69}

    # L-PBF: do not mirror the 6.19 GB ZIP; preserve exact official file facts.
    lpbf = HERE / "lpbf_noctus"
    rec2 = json.loads((lpbf / "zenodo_record_24811619.json").read_text(encoding="utf-8"))
    f2 = {x["key"]: x for x in rec2["files"]}
    assert f2["Supplementary Code and Data.zip"]["size"] == 6193524730
    assert f2["Supplementary Code and Data.zip"]["checksum"] == "md5:49280da93b7b5825b3048bb18ab90432"
    assert digest(lpbf / "OFFICIAL_README.md", "md5") == "f1b4032800c8e782adc0f9ba6f233727"
    assert not list(HERE.rglob("*.zip"))

    for dirname in ("bwb_equal_budget", "rpm_gpt", "tacfilm", "lpbf_noctus"):
        verify_manifest(HERE / dirname)
    verify_manifest(HERE)
    print("PASS: 6 datasets, 3 papers; source hashes, subsets, splits and package metadata verified")


if __name__ == "__main__":
    main()
