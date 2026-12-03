#!/usr/bin/env python3
"""Audit the public ForEnt Zenodo version chain and legacy release metadata."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def load(name: str) -> dict:
    return json.loads((ROOT / "raw" / name).read_text(encoding="utf-8"))


def main() -> None:
    latest = load("zenodo_record_24692078.json")
    versions = load("zenodo_versions.json")["hits"]["hits"]
    legacy = load("zenodo_legacy_18824718.json")

    rows = []
    for record in sorted(versions, key=lambda item: item["created"]):
        for file in sorted(record["files"], key=lambda item: item["key"]):
            rows.append(
                {
                    "record_id": record["id"],
                    "created_utc": record["created"],
                    "publication_date": record["metadata"]["publication_date"],
                    "filename": file["key"],
                    "bytes": file["size"],
                    "platform_checksum": file["checksum"],
                }
            )

    with (ROOT / "derived" / "version_files.csv").open(
        "w", encoding="utf-8", newline=""
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    ordered = sorted(versions, key=lambda item: item["created"])
    totals = {
        str(record["id"]): {
            "created_utc": record["created"],
            "publication_date": record["metadata"]["publication_date"],
            "files": len(record["files"]),
            "bytes": sum(item["size"] for item in record["files"]),
        }
        for record in ordered
    }
    previous = ordered[-2]
    previous_files = {item["key"]: item for item in previous["files"]}
    latest_files = {item["key"]: item for item in latest["files"]}
    changed = sorted(
        key
        for key in latest_files.keys() & previous_files.keys()
        if latest_files[key]["checksum"] != previous_files[key]["checksum"]
    )
    unchanged = sorted(
        key
        for key in latest_files.keys() & previous_files.keys()
        if latest_files[key]["checksum"] == previous_files[key]["checksum"]
    )

    summary = {
        "current_record": {
            "record_id": latest["id"],
            "doi": latest["metadata"]["doi"],
            "created_utc": latest["created"],
            "modified_utc": latest["modified"],
            "declared_publication_date": latest["metadata"]["publication_date"],
            "concept_record": latest["conceptrecid"],
            "license": latest["metadata"]["license"]["id"],
            "files": len(latest["files"]),
            "bytes": sum(item["size"] for item in latest["files"]),
        },
        "version_chain_records_chronological": totals,
        "latest_vs_previous": {
            "previous_record_id": previous["id"],
            "changed_files": changed,
            "unchanged_files": unchanged,
            "bytes_delta": sum(item["size"] for item in latest["files"])
            - sum(item["size"] for item in previous["files"]),
        },
        "legacy_paper_dataset": {
            "record_id": legacy["id"],
            "doi": legacy["metadata"]["doi"],
            "created_utc": legacy["created"],
            "files": len(legacy["files"]),
            "bytes": sum(item["size"] for item in legacy["files"]),
            "declared_scope": "11 sequences, about 1.7 km, 69 entrapments",
            "same_zenodo_version_chain_as_current": False,
        },
        "current_declared_scope": {
            "sites": 8,
            "sequences": 16,
            "estimated_distance_km": 2.5,
            "entrapments": "over 140",
            "annotation": "two individual annotators plus consensus intervals",
        },
        "interpretation": (
            "The current 93.061 GB release is a separate expanded Zenodo concept from "
            "the 31.530 GB legacy artifact cited by the June paper. The latest record "
            "is the third record in its own chain, but no explicit semantic version is "
            "declared. Eight site archives and README changed relative to the preceding "
            "record; common.zip and videos.zip are unchanged. Published AI results on "
            "the 11-sequence legacy data must not be transferred to the 16-sequence release."
        ),
    }
    (ROOT / "derived" / "audit_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
