#!/usr/bin/env python3
"""Audit the Bi3 ZIP inventory and the range-extracted representative files."""

from __future__ import annotations

import binascii
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "derived" / "zip_inventory.csv"
REPRESENTATIVE = ROOT / "raw" / "representative"

EXPECTED = {
    "um16_survey.csv": {"bytes": 1589, "crc32": "62625afb"},
    "um16_cv_metadata.yaml": {"bytes": 1417, "crc32": "841e0312"},
}


def digest(path: Path) -> dict[str, object]:
    data = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    return {
        "bytes": len(data),
        "crc32": f"{binascii.crc32(data) & 0xFFFFFFFF:08x}",
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def main() -> None:
    with INVENTORY.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    extensions = Counter(Path(row["path"]).suffix.lower() or "<none>" for row in rows)
    files = [row for row in rows if int(row["uncompressed_bytes"])]

    representative = {}
    for name, expected in EXPECTED.items():
        actual = digest(REPRESENTATIVE / name)
        actual["expected_bytes"] = expected["bytes"]
        actual["expected_crc32"] = expected["crc32"]
        actual["verified"] = (
            actual["bytes"] == expected["bytes"]
            and actual["crc32"] == expected["crc32"]
        )
        representative[name] = actual

    cv_parts = sorted(REPRESENTATIVE.glob("um16_cv.json.gz.part-*"))
    compressed_cv = b"".join(path.read_bytes() for path in cv_parts)
    cv_data = gzip.decompress(compressed_cv)
    cv_actual = {
        "bytes": len(cv_data),
        "crc32": f"{binascii.crc32(cv_data) & 0xFFFFFFFF:08x}",
        "sha256": hashlib.sha256(cv_data).hexdigest(),
        "part_count": len(cv_parts),
        "compressed_bytes": len(compressed_cv),
        "expected_bytes": 18034754,
        "expected_crc32": "ed6be3b5",
    }
    cv_actual["verified"] = cv_actual["bytes"] == 18034754 and cv_actual["crc32"] == "ed6be3b5"
    representative["um16_cv.json.gz.parts"] = cv_actual
    trajectory = json.loads(cv_data)
    with (REPRESENTATIVE / "um16_survey.csv").open(newline="", encoding="utf-8") as handle:
        survey = list(csv.DictReader(handle))

    result = {
        "zip_inventory": {
            "entries_including_directories": len(rows),
            "nonempty_files": len(files),
            "sum_stored_payload_bytes": sum(int(row["compressed_bytes"]) for row in rows),
            "extensions": dict(sorted(extensions.items())),
            "json_trials": extensions[".json"],
            "survey_csv_files": extensions[".csv"],
            "video_mp4_files": extensions[".mp4"],
            "ros1_bag_files": extensions[".bag"],
            "ros2_db3_files": extensions[".db3"],
        },
        "representative_files": representative,
        "um16_cv": {
            "records": len(trajectory),
            "time_start_seconds": trajectory[0]["time"],
            "time_end_seconds": trajectory[-1]["time"],
            "mean_record_interval_seconds": (
                trajectory[-1]["time"] - trajectory[0]["time"]
            ) / (len(trajectory) - 1),
            "record_keys": list(trajectory[0]),
        },
        "um16_survey": {
            "rows": len(survey),
            "participants": sorted({row["human_index"] for row in survey}),
            "algorithms": dict(Counter(row["algorithm"] for row in survey)),
        },
        "all_representatives_verified": all(
            item["verified"] for item in representative.values()
        ),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
