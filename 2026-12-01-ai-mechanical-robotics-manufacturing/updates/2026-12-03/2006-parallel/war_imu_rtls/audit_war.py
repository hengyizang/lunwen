#!/usr/bin/env python3
"""Audit the fixed Zenodo WAR archive and build small CC BY 4.0 subsets.

Run from this directory after placing WAR_Dataset.zip and zenodo_record.json
under raw/. The script never modifies the original files.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import zipfile
from collections import Counter
from pathlib import Path

import openpyxl
import pandas as pd


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
OUT = ROOT / "derived"
SUBSET = ROOT / "representative_subset"
ZIP_PATH = RAW / "WAR_Dataset.zip"
RECORD_PATH = RAW / "zenodo_record.json"
FINE = "Data Repository/Assembly Fine WAR/"
GROSS = "Data Repository/RMS Gross WAR/"


def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def evenly_spaced(frame: pd.DataFrame, n: int) -> pd.DataFrame:
    if len(frame) <= n:
        return frame.copy()
    indices = [round(i * (len(frame) - 1) / (n - 1)) for i in range(n)]
    return frame.iloc[indices].copy()


def read_csv(zf: zipfile.ZipFile, name: str) -> pd.DataFrame:
    with zf.open(name) as fh:
        return pd.read_csv(fh)


def read_workbook(zf: zipfile.ZipFile, name: str) -> openpyxl.Workbook:
    return openpyxl.load_workbook(io.BytesIO(zf.read(name)), data_only=False)


def workbook_nonempty_cells(wb: openpyxl.Workbook) -> dict[str, int]:
    result = {}
    for ws in wb.worksheets:
        result[ws.title] = sum(
            cell.value is not None for row in ws.iter_rows() for cell in row
        )
    return result


def main() -> None:
    OUT.mkdir(exist_ok=True)
    SUBSET.mkdir(exist_ok=True)

    record = json.loads(RECORD_PATH.read_text(encoding="utf-8"))
    expected_md5 = record["files"][0]["checksum"].split(":", 1)[1]
    actual_md5 = digest(ZIP_PATH, "md5")
    if actual_md5 != expected_md5:
        raise SystemExit(f"archive MD5 mismatch: {actual_md5} != {expected_md5}")

    inventory = []
    with zipfile.ZipFile(ZIP_PATH) as zf:
        bad = zf.testzip()
        if bad is not None:
            raise SystemExit(f"CRC failure: {bad}")
        for info in zf.infolist():
            inventory.append(
                {
                    "path": info.filename,
                    "uncompressed_bytes": info.file_size,
                    "compressed_bytes": info.compress_size,
                    "crc32_hex": f"{info.CRC:08x}",
                }
            )

        gross_x = read_csv(zf, GROSS + "input_gross.csv")
        gross_y = read_csv(zf, GROSS + "label.csv")
        if len(gross_x) != len(gross_y):
            raise SystemExit("gross feature/label row mismatch")
        gross = gross_x.copy()
        gross.insert(0, "source_row_0based", range(len(gross)))
        gross["label"] = gross_y.iloc[:, 0].to_numpy()
        gross_subset = pd.concat(
            [evenly_spaced(group, 20) for _, group in gross.groupby("label")],
            ignore_index=True,
        )
        gross_subset.to_csv(
            SUBSET / "gross_20_per_class.csv.gz", index=False, compression="gzip"
        )

        fine_full = read_csv(zf, FINE + "full_recordings.csv")
        fine_public_columns = list(fine_full.columns)
        fine_full.insert(0, "source_row_0based", range(len(fine_full)))
        fine_subset = pd.concat(
            [evenly_spaced(group, 20) for _, group in fine_full.groupby("Label")],
            ignore_index=True,
        )
        fine_subset.to_csv(
            SUBSET / "fine_full_20_per_class.csv.gz", index=False, compression="gzip"
        )

        basic_names = sorted(
            n
            for n in zf.namelist()
            if n.startswith(FINE + "Basic Operations/") and n.endswith(".csv")
        )
        basic_rows = []
        basic_summary = []
        for name in basic_names:
            frame = read_csv(zf, name)
            original_label_column = frame.columns[-1]
            values = sorted(frame.iloc[:, -1].dropna().unique().tolist())
            sample = evenly_spaced(frame, 5)
            sample.insert(0, "source_row_0based", sample.index)
            sample.insert(0, "source_file", Path(name).name)
            sample.insert(2, "original_label_column", original_label_column)
            sample = sample.rename(columns={original_label_column: "Label"})
            basic_rows.append(sample)
            basic_summary.append(
                {
                    "file": Path(name).name,
                    "rows": len(frame),
                    "columns": len(frame.columns),
                    "label_column": original_label_column,
                    "label_values": "|".join(map(str, values)),
                    "all_acceleration_zero": bool(
                        (frame[["AccX", "AccY", "AccZ"]] == 0).all().all()
                    ),
                }
            )
        pd.concat(basic_rows, ignore_index=True).to_csv(
            SUBSET / "fine_basic_5_per_file.csv.gz", index=False, compression="gzip"
        )
        pd.DataFrame(basic_summary).to_csv(OUT / "fine_basic_inventory.csv", index=False)

        gross_wb = read_workbook(zf, GROSS + "GrossSplit.xlsx")
        split_nonempty = workbook_nonempty_cells(gross_wb)
        dim = pd.read_excel(
            io.BytesIO(zf.read(GROSS + "GrossSplit.xlsx")), sheet_name="Dimension", header=None
        )
        dim.to_csv(OUT / "gross_dimension_sheet.csv", index=False, header=False)

        range_frame = pd.read_excel(io.BytesIO(zf.read(FINE + "range.xlsx")))
        range_frame.to_csv(OUT / "fine_complete_assembly_ranges.csv", index=False)

    pd.DataFrame(inventory).to_csv(OUT / "archive_inventory.csv", index=False)

    basic_total = sum(item["rows"] for item in basic_summary)
    range_counts = (
        range_frame.groupby(["RecordingDay", "OperatorID"])
        .size()
        .rename("complete_assemblies")
        .reset_index()
    )
    range_counts.to_csv(OUT / "fine_assembly_counts_by_day_operator.csv", index=False)

    audit = {
        "record_id": record["id"],
        "publication_date": record["metadata"]["publication_date"],
        "record_created": record["created"],
        "record_updated": record["updated"],
        "license": record["metadata"]["license"]["id"],
        "archive_bytes": ZIP_PATH.stat().st_size,
        "archive_md5": actual_md5,
        "archive_sha256": digest(ZIP_PATH, "sha256"),
        "archive_file_count": len(inventory),
        "archive_uncompressed_bytes": sum(i["uncompressed_bytes"] for i in inventory),
        "gross_rows": len(gross_x),
        "gross_feature_columns": len(gross_x.columns),
        "gross_label_counts": dict(Counter(map(int, gross_y.iloc[:, 0]))),
        "gross_split_sheet_nonempty_cells": split_nonempty.get("Split", -1),
        "fine_full_rows": len(fine_full),
        "fine_full_columns": len(fine_full.columns),
        "fine_full_label_counts": dict(Counter(map(int, fine_full["Label"]))),
        "fine_basic_files": len(basic_summary),
        "fine_basic_rows": basic_total,
        "fine_total_rows": len(fine_full) + basic_total,
        "fine_complete_assembly_ranges": len(range_frame),
        "fine_assembly_counts_by_day_operator": range_counts.to_dict("records"),
        "fine_public_columns": fine_public_columns,
        "published_archive_has_explicit_second_imu_columns": False,
        "published_archive_has_explicit_rfid_columns": False,
        "phil_recording5_label_header": next(
            i["label_column"] for i in basic_summary if i["file"] == "phil_recording5.csv"
        ),
    }
    (OUT / "audit_summary.json").write_text(
        json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
