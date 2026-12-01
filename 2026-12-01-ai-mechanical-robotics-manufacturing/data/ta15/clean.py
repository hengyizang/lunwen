"""Recreate the TA15 CSV files from the publisher's pinned XLSX, or audit the supplied CSVs."""
import argparse
import csv
import hashlib
import json
from decimal import Decimal
from pathlib import Path

DIR = Path(__file__).resolve().parent
SHA256 = "f7b27fbbb621a0194c4b553b12d49692d733d8514f1a1a1feeb1ee019b79df53"
SETTINGS = ["laser_power_w", "scan_speed_mm_s", "s_mm", "h_mm", "temperature_k", "time_h"]
TARGETS = ["uts_mpa", "elongation_pct"]
SCHEMAS = {
    "Original": ("observed_literature.csv", TARGETS + SETTINGS + ["reference_title", "source_reference_as_listed", "normalized_doi"]),
    "Unabledata": ("unlabeled_parameter_space.csv", SETTINGS),
    "Recommended": ("recommended_lab.csv", TARGETS + SETTINGS + ["lab_label"]),
}
EXPECTED = {"Original": 92, "Unabledata": 4912, "Recommended": 4}
UPSTREAM_HEADERS = {
    "Original": ["UTS_MPa", "El_%", "P_W", "v_mm/s", "s_mm", "h_mm", "T_K", "t_h", "Reference", "DOI"],
    "Unabledata": ["P_W", "v_mm/s", "s_mm", "h_mm", "T_K", "t_h"],
    "Recommended": ["UTS_MPa", "El_%", "P_W", "v_mm/s", "s_mm", "h_mm", "T_K", "t_h", None],
}

def rebuild(workbook):
    from openpyxl import load_workbook

    if hashlib.sha256(workbook.read_bytes()).hexdigest() != SHA256:
        raise ValueError("The input differs from Mendeley Data V1")
    book = load_workbook(workbook, read_only=True, data_only=True)
    for sheet, (filename, cleaned_headers) in SCHEMAS.items():
        cells = list(book[sheet].values)
        cells = [row for row in cells if any(v is not None for v in row)]
        width = len(UPSTREAM_HEADERS[sheet])
        header = list(cells[0][:width])
        if header != UPSTREAM_HEADERS[sheet] or len(cells) - 1 != EXPECTED[sheet]:
            raise ValueError(f"Unexpected source schema or row count in {sheet}")
        with (DIR / filename).open("w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(cleaned_headers)
            for row in cells[1:]:
                records = [str(v).strip() if v is not None else "" for v in row[:width]]
                if len(records) != width or not all(records):
                    raise ValueError(f"Missing source value in {sheet}")
                if sheet == "Original":
                    url = records[-1]
                    doi = url.removeprefix("https://doi.org/").rstrip(".").lower() if url.startswith("https://doi.org/") else ""
                    records.append(doi)
                writer.writerow(records)
    book.close()

def audit():
    data = {}
    report = {}
    for sheet, (filename, columns) in SCHEMAS.items():
        with (DIR / filename).open(encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != columns:
                raise ValueError(f"Unexpected columns in {filename}")
            rows = list(reader)
        if len(rows) != EXPECTED[sheet] or any(None in r for r in rows):
            raise ValueError(f"Unexpected row count or malformed row in {filename}")
        missing_input_cells = sum(1 for r in rows for k, value in r.items() if k != "normalized_doi" and not value.strip())
        numeric_columns = SETTINGS if sheet == "Unabledata" else TARGETS + SETTINGS
        if any(not Decimal(r[c]).is_finite() for r in rows for c in numeric_columns):
            raise ValueError(f"Non-finite numeric cell in {filename}")
        keys = [tuple(Decimal(r[c]) for c in SETTINGS) for r in rows]
        data[sheet] = (rows, keys)
        report[sheet] = {
            "rows": len(rows),
            "full_row_duplicates": len(rows) - len({tuple(r.values()) for r in rows}),
            "missing_source_cells": missing_input_cells,
            "different_process_settings": len(set(keys)),
        }
    refs = data["Original"][0]
    report["Original"]["reference_strings"] = len({r["source_reference_as_listed"] for r in refs})
    report["Original"]["non_doi_reference_rows"] = sum(not r["normalized_doi"] for r in refs)
    report["Original"]["doi_trailing_punctuation_trimmed_rows"] = sum(r["source_reference_as_listed"].endswith(".") for r in refs)
    candidates = set(data["Unabledata"][1])
    report["Recommended"]["lab_labels_found_in_candidate_space"] = [r["lab_label"] for r,k in zip(*data["Recommended"]) if k in candidates]
    report["rows_deleted"] = 0
    report["upstream_url"] = "https://data.mendeley.com/datasets/wp2pw8btt4/1"
    report["xlsx_sha256_as_listed_by_publisher"] = SHA256
    report["initial_extraction"] = "All three worksheets in the Mendeley file_viewed rendering, including the final populated row of each."
    (DIR / "audit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", nargs="?", type=Path, help="Optional original V1 XLSX downloaded from Mendeley Data")
    args = parser.parse_args()
    if args.workbook:
        rebuild(args.workbook)
    audit()
