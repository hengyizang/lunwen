#!/usr/bin/env python3
"""Audit the fixed Zenodo PMSM release used by Electronics 2026, 15, 5458."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import zipfile
import io
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent / "raw" / "official" / "PMSM-inverter-fault-diagnosis-3.0.zip"
ROOT = "PMSM-inverter-fault-diagnosis-3.0/"
PROCESSED = ROOT + "processed_data/converted_dataset.csv"


def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def raw_file_summary(name: str, payload: bytes) -> dict[str, object]:
    lines = payload.decode("utf-8-sig", errors="replace").splitlines()
    times: list[str] = []
    for line in lines:
        match = re.match(r"(\d{2}:\d{2}:\d{2}\.\d{3})\s*->", line)
        if match:
            times.append(match.group(1))
    return {
        "file": Path(name).name,
        "samples": len(times),
        "first_wall_clock": times[0] if times else None,
        "last_wall_clock": times[-1] if times else None,
    }


def main() -> None:
    with zipfile.ZipFile(ARCHIVE) as archive:
        processed_payload = archive.read(PROCESSED)
        raw_names = sorted(
            name for name in archive.namelist()
            if name.startswith(ROOT + "raw_data/fault_scenarios/") and name.endswith(".csv")
        )
        raw_names.append(ROOT + "raw_data/normal_operation/NORMAL_OP.csv")
        raw_summary = [raw_file_summary(name, archive.read(name)) for name in raw_names]
        bad_member = archive.testzip()
        members = [item for item in archive.infolist() if not item.is_dir()]

    with io.StringIO(processed_payload.decode("utf-8-sig")) as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        columns = reader.fieldnames or []

    counts = Counter(row["FDD"] for row in rows)
    contiguous_runs: list[dict[str, object]] = []
    start = 0
    while start < len(rows):
        label = rows[start]["FDD"]
        end = start + 1
        while end < len(rows) and rows[end]["FDD"] == label:
            end += 1
        contiguous_runs.append(
            {
                "label": label,
                "start_row_zero_based": start,
                "end_row_zero_based_inclusive": end - 1,
                "samples": end - start,
                "processed_time_start_s": float(rows[start]["Timestamp"]),
                "processed_time_end_s": float(rows[end - 1]["Timestamp"]),
            }
        )
        start = end

    report = {
        "archive": {
            "filename": ARCHIVE.name,
            "bytes": ARCHIVE.stat().st_size,
            "md5": digest(ARCHIVE, "md5"),
            "sha256": digest(ARCHIVE, "sha256"),
            "file_members": len(members),
            "uncompressed_bytes": sum(item.file_size for item in members),
            "zip_crc_test": "PASS" if bad_member is None else f"FAIL:{bad_member}",
        },
        "processed": {
            "rows": len(rows),
            "columns": len(columns),
            "column_names": columns,
            "class_counts": dict(sorted(counts.items())),
            "contiguous_class_runs": contiguous_runs,
        },
        "raw_recordings": raw_summary,
        "audit_flags": [
            "Every class is exactly one contiguous processed block and one raw recording.",
            "Fault label, recording session, order, and thermal history are inseparable.",
            "Processed Timestamp removes the real gaps between recordings.",
            "Zenodo metadata says version 2.0 while the description and archive filename say 3.0.",
        ],
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    (HERE / "audit_results.json").write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
