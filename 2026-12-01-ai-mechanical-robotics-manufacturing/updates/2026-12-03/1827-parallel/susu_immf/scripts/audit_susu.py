#!/usr/bin/env python3
"""Create a reproducible manifest/audit from the fixed Zenodo record JSON."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "raw" / "zenodo_record_23046466.json"
DERIVED = ROOT / "derived"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    DERIVED.mkdir(parents=True, exist_ok=True)
    record = json.loads(RECORD.read_text(encoding="utf-8"))
    files = record["files"]

    assert record["id"] == 23046466
    assert record["metadata"]["doi"] == "10.5281/zenodo.23046466"
    assert record["conceptdoi"] == "10.5281/zenodo.23046465"
    assert record["metadata"]["publication_date"] == "2026-09-29"
    assert record["metadata"]["license"]["id"] == "cc-by-4.0"
    assert record["metadata"].get("version") is None
    assert len(files) == 21

    parsed = []
    pattern = re.compile(r"^(M[1-7])_(30|40|50)Hz\.7z$")
    for item in files:
        match = pattern.fullmatch(item["key"])
        assert match, item["key"]
        assert item["checksum"].startswith("md5:")
        parsed.append((match.group(1), int(match.group(2)), item))

    observed = {(motor, frequency) for motor, frequency, _ in parsed}
    expected = {(f"M{i}", f) for i in range(1, 8) for f in (30, 40, 50)}
    assert observed == expected

    manifest_path = DERIVED / "file_manifest.csv"
    with manifest_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "motor_condition",
                "supply_frequency_hz",
                "filename",
                "bytes",
                "md5",
                "official_content_url",
            ],
        )
        writer.writeheader()
        for motor, frequency, item in sorted(parsed):
            writer.writerow(
                {
                    "motor_condition": motor,
                    "supply_frequency_hz": frequency,
                    "filename": item["key"],
                    "bytes": item["size"],
                    "md5": item["checksum"].removeprefix("md5:"),
                    "official_content_url": item["links"]["self"],
                }
            )

    total_bytes = sum(item["size"] for item in files)
    # From the official description: M1-M4 have 9 continuous recordings each;
    # M5-M7 have 9 modes x 4 one-minute fragments each. Each interval has one
    # electrical/tachometer MAT and one vibration MAT file.
    paired_intervals = 4 * 9 + 3 * 9 * 4
    expected_mat_files = paired_intervals * 2

    audit = {
        "record_id": record["id"],
        "record_doi": record["metadata"]["doi"],
        "concept_doi": record["conceptdoi"],
        "publication_date": record["metadata"]["publication_date"],
        "created_utc": record["created"],
        "modified_utc": record["modified"],
        "explicit_version_field": record["metadata"].get("version"),
        "version_interpretation": "No explicit version string; fixed record DOI/ID is the immutable release identifier.",
        "license": record["metadata"]["license"]["id"],
        "archive_count": len(files),
        "total_bytes": total_bytes,
        "total_decimal_gb": total_bytes / 1_000_000_000,
        "total_gib": total_bytes / 1_073_741_824,
        "motor_condition_count": 7,
        "frequency_count": 3,
        "load_level_count": 3,
        "motor_frequency_archive_cells": 21,
        "motor_frequency_load_mode_cells": 63,
        "paired_recording_intervals": paired_intervals,
        "expected_mat_files_from_description": expected_mat_files,
        "source_json_sha256": sha256(RECORD),
        "manifest_sha256": sha256(manifest_path),
        "raw_archives_downloaded": 0,
        "raw_archives_download_reason": "Not mirrored: the official release is 74.124 GB across 21 archives; fixed official URLs and per-file MD5 values are retained.",
    }
    (DERIVED / "audit_summary.json").write_text(
        json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
