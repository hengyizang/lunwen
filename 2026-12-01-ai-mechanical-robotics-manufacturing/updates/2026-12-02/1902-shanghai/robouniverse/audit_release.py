#!/usr/bin/env python3
"""Audit the fixed RoboUniverse-10K catalog and frozen held-out split."""

from __future__ import annotations

import csv
import hashlib
import json
import statistics
import zipfile
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    with (ROOT / "catalog.csv").open(newline="", encoding="utf-8") as f:
        catalog = list(csv.DictReader(f))
    with (ROOT / "heldout500.csv").open(newline="", encoding="utf-8") as f:
        heldout = list(csv.DictReader(f))

    cases = [r["case"] for r in catalog]
    archives = [r["archive"] for r in catalog]
    hashes = [r["sha256"] for r in catalog]
    bytes_ = [int(r["bytes"]) for r in catalog]
    by_case = {r["case"]: r for r in catalog}
    heldout_cases = [r["case"] for r in heldout]

    summary = {
        "fixed_revision": "0775b4832b70997eb9b138072566cff5d13b254a",
        "catalog_rows": len(catalog),
        "robot_counts": dict(sorted(Counter(r["robot"] for r in catalog).items())),
        "catalog_total_bytes": sum(bytes_),
        "catalog_total_gib": sum(bytes_) / 2**30,
        "archive_bytes_min": min(bytes_),
        "archive_bytes_median": statistics.median(bytes_),
        "archive_bytes_max": max(bytes_),
        "duplicate_case_ids": len(cases) - len(set(cases)),
        "duplicate_archive_paths": len(archives) - len(set(archives)),
        "duplicate_sha256_values": len(hashes) - len(set(hashes)),
        "invalid_sha256_rows": sum(len(x) != 64 or any(c not in "0123456789abcdef" for c in x) for x in hashes),
        "heldout_rows": len(heldout),
        "heldout_robot_counts": dict(sorted(Counter(r["robot"] for r in heldout).items())),
        "heldout_category_counts": dict(sorted(Counter(r["compact_category"] for r in heldout).items())),
        "duplicate_heldout_cases": len(heldout_cases) - len(set(heldout_cases)),
        "heldout_missing_from_catalog": sorted(set(heldout_cases) - set(cases)),
        "heldout_robot_mismatches": sum(
            1 for r in heldout if r["case"] in by_case and r["robot"] != by_case[r["case"]]["robot"]
        ),
        "catalog_sha256": sha256(ROOT / "catalog.csv"),
        "heldout_sha256": sha256(ROOT / "heldout500.csv"),
    }
    (ROOT / "release_audit.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # Deterministic, redistribution-safe metadata subset: size quantiles by embodiment.
    out = []
    heldout_set = set(heldout_cases)
    for robot in sorted(set(r["robot"] for r in catalog)):
        rows = sorted((r for r in catalog if r["robot"] == robot), key=lambda r: (int(r["bytes"]), r["case"]))
        for label, pos in [("min", 0), ("q25", len(rows)//4), ("median", len(rows)//2), ("q75", 3*len(rows)//4), ("max", len(rows)-1)]:
            r = rows[pos].copy()
            r["size_position"] = label
            r["is_heldout500"] = str(r["case"] in heldout_set).lower()
            out.append(r)
    with (ROOT / "catalog_representative_10.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["case", "robot", "archive", "sha256", "bytes", "size_position", "is_heldout500"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(out)

    with (ROOT / "heldout_category_summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["robot", "compact_category", "task_count"])
        counts = Counter((r["robot"], r["compact_category"]) for r in heldout)
        for (robot, category), count in sorted(counts.items()):
            w.writerow([robot, category, count])

    sample_archives = [
        ("agx8000__ep_41685791e35cf3a88779", "agx8000__ep_41685791e35cf3a88779.zip"),
        ("004170_door_hinge_or_open_close", "004170_door_hinge_or_open_close.zip"),
    ]
    with (ROOT / "sample_package_audit.csv").open("w", newline="", encoding="utf-8") as f:
        fields = [
            "case", "robot", "archive", "catalog_bytes", "downloaded_bytes",
            "catalog_sha256", "downloaded_sha256", "checksum_match", "zip_entries",
            "has_instruction", "has_solution", "has_verifier", "has_tests",
        ]
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for case, local_name in sample_archives:
            source = by_case[case]
            path = ROOT / local_name
            with zipfile.ZipFile(path) as zf:
                names = set(zf.namelist())
            got_hash = sha256(path)
            w.writerow({
                "case": case,
                "robot": source["robot"],
                "archive": source["archive"],
                "catalog_bytes": source["bytes"],
                "downloaded_bytes": path.stat().st_size,
                "catalog_sha256": source["sha256"],
                "downloaded_sha256": got_hash,
                "checksum_match": str(got_hash == source["sha256"]).lower(),
                "zip_entries": len(names),
                "has_instruction": str("instruction.md" in names).lower(),
                "has_solution": str("solution/oracle.py" in names).lower(),
                "has_verifier": str(any(n.endswith("verify.py") for n in names)).lower(),
                "has_tests": str(any(n.startswith("tests/") for n in names)).lower(),
            })


if __name__ == "__main__":
    main()
