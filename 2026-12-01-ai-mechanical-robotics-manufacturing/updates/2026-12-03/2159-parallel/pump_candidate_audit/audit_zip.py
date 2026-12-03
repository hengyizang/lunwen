#!/usr/bin/env python3
"""Stream-audit the fixed Mendeley ZIP without extracting the 803 MB payload."""

from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
import sys
import zipfile
from collections import deque
from pathlib import Path


ZIP_PATH = Path("/workspace/scratch/eb8d67226e26/pump_candidate_2159/aviation_pump_v1.zip")
OUT_DIR = Path("/workspace/scratch/eb8d67226e26/pump_audit_2159")


def classify(name: str) -> tuple[str, str]:
    low = name.lower()
    if "healthy" in low:
        state = "healthy"
    elif "regulation valve" in low:
        state = "regulation_valve_wear"
    elif "servo piston" in low:
        state = "servo_piston_wear"
    elif "swashplate bearing" in low:
        state = "swashplate_bearing_bush_wear"
    else:
        state = "unknown"
    stem = Path(name).stem
    run = stem.rsplit("-", 1)[-1] if "-" in stem else stem
    return state, run


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    inventory: list[dict[str, object]] = []
    subset_rows: list[list[str]] = []
    subset_header = ["source_entry", "state", "run", "position", "source_row_number", "raw_csv_line"]

    outer_hash = hashlib.sha256()
    with ZIP_PATH.open("rb") as fh:
        while chunk := fh.read(8 * 1024 * 1024):
            outer_hash.update(chunk)

    with zipfile.ZipFile(ZIP_PATH) as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"CRC error in {bad}")
        for info in zf.infolist():
            if info.is_dir() or not info.filename.lower().endswith(".csv"):
                continue
            state, run = classify(info.filename)
            sha = hashlib.sha256()
            first_lines: list[bytes] = []
            last_lines: deque[bytes] = deque(maxlen=5)
            line_count = 0
            max_cols = 0
            header: list[str] = []
            with zf.open(info) as raw:
                for line in raw:
                    sha.update(line)
                    line_count += 1
                    if line_count <= 6:
                        first_lines.append(line)
                    else:
                        last_lines.append(line)
                    try:
                        decoded = line.decode("utf-8-sig").rstrip("\r\n")
                    except UnicodeDecodeError:
                        decoded = line.decode("gb18030").rstrip("\r\n")
                    cols = next(csv.reader([decoded]))
                    max_cols = max(max_cols, len(cols))
                    if line_count == 1:
                        header = cols
            data_rows = max(0, line_count - 1)
            for idx, line in enumerate(first_lines[1:], start=2):
                text_line = line.decode("utf-8-sig", errors="replace").rstrip("\r\n")
                subset_rows.append([info.filename, state, run, "head", str(idx), text_line])
            tail_start = line_count - len(last_lines) + 1
            for idx, line in enumerate(last_lines, start=tail_start):
                text_line = line.decode("utf-8-sig", errors="replace").rstrip("\r\n")
                subset_rows.append([info.filename, state, run, "tail", str(idx), text_line])
            inventory.append(
                {
                    "entry": info.filename,
                    "state": state,
                    "run": run,
                    "compressed_bytes": info.compress_size,
                    "uncompressed_bytes": info.file_size,
                    "zip_crc32": f"{info.CRC:08x}",
                    "sha256_uncompressed_csv": sha.hexdigest(),
                    "physical_lines_including_header": line_count,
                    "data_rows": data_rows,
                    "columns_header": len(header),
                    "max_columns_observed": max_cols,
                    "header": header,
                }
            )

    manifest = {
        "source_zip": str(ZIP_PATH),
        "source_zip_bytes": ZIP_PATH.stat().st_size,
        "source_zip_sha256": outer_hash.hexdigest(),
        "zip_crc_test": "PASS",
        "csv_file_count": len(inventory),
        "total_uncompressed_csv_bytes": sum(int(r["uncompressed_bytes"]) for r in inventory),
        "total_physical_lines_including_headers": sum(int(r["physical_lines_including_header"]) for r in inventory),
        "total_data_rows": sum(int(r["data_rows"]) for r in inventory),
        "files": inventory,
    }
    (OUT_DIR / "inventory.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    with (OUT_DIR / "inventory.csv").open("w", encoding="utf-8", newline="") as fh:
        fields = [
            "entry", "state", "run", "compressed_bytes", "uncompressed_bytes", "zip_crc32",
            "sha256_uncompressed_csv", "physical_lines_including_header", "data_rows",
            "columns_header", "max_columns_observed", "header_json",
        ]
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for rec in inventory:
            row = {k: rec[k] for k in fields if k != "header_json"}
            row["header_json"] = json.dumps(rec["header"], ensure_ascii=False)
            writer.writerow(row)

    with gzip.open(OUT_DIR / "representative_subset.csv.gz", "wt", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(subset_header)
        writer.writerows(subset_rows)

    print(json.dumps({k: manifest[k] for k in manifest if k != "files"}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
