"""Verify and tidy the KU Leuven V2 FFF design-of-experiments table (standard library)."""
import csv
import hashlib
import io
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent
SOURCE = DIRECTORY / "source_design.csv"
EXPECTED_MD5 = "a18237b4ad7607c37c438e08eac68439"
SOURCE_URL = "https://rdr.kuleuven.be/api/access/datafile/303660"
COLUMNS = {
    "Sampel nr.": "print_id",
    ".stl file name": "cad_file",
    ".gcode file name": "gcode_reference",
    ".png file name": "picture_reference",
    "Length (mm)": "length_mm",
    "Fan Speed (%)": "fan_speed_pct",
    "Print Speed (mm/s)": "print_speed_mm_s",
    "Layer Height (mm)": "layer_height_mm",
}
RESULT_COLUMNS = {
    "Sample nr.": "print_id",
    "Length": "length_results_mm",
    "Print Speed": "print_speed_mm_s",
    "Fan Speed": "fan_speed_pct",
    "Layer Thickness": "layer_height_mm",
    "Room Temperature": "room_temperature",
    "Weight": "weight",
    "Thickness1": "thickness_1",
    "Thickness2": "thickness_2",
    "Thickness3": "thickness_3",
    "LengthA": "length_a",
    "LengthB": "length_b",
    "LengthC": "length_c",
    "Failure votes": "failure_votes",
    "Transition votes": "transition_votes",
    "Success votes": "success_votes",
    "Classification": "quality_label",
}

def main():
    source_bytes = SOURCE.read_bytes()
    # Permit the CSV to pass through a checkout using LF normalization.
    source_text = source_bytes.decode("utf-8").replace("\r\n", "\n")
    official_bytes = source_text.replace("\n", "\r\n").encode("utf-8")
    if hashlib.md5(official_bytes).hexdigest() != EXPECTED_MD5:
        raise ValueError(f"Source differs from KU Leuven record 303660. Download {SOURCE_URL}")
    reader = csv.DictReader(io.StringIO(source_text, newline=""))
    if reader.fieldnames != list(COLUMNS):
        raise ValueError("Unexpected source schema")
    rows = []
    for raw in reader:
        row = {key: raw[old].strip() for old, key in COLUMNS.items()}
        if None in raw or any(value == "" for value in row.values()):
            raise ValueError("Missing field or malformed CSV")
        for col in ["print_id", "fan_speed_pct", "print_speed_mm_s"]:
            row[col] = int(row[col])
        for col in ["length_mm", "layer_height_mm"]:
            row[col] = format(Decimal(row[col]), "f")
        rows.append(row)
    print_ids = [row["print_id"] for row in rows]
    if sorted(print_ids) != list(range(1, 257)):
        raise ValueError("Expected unique print IDs from 1 to 256")
    duplicates = len(rows) - len({tuple(row.values()) for row in rows})
    setting_columns = ["length_mm", "fan_speed_pct", "print_speed_mm_s", "layer_height_mm"]
    combinations = {tuple(row[col] for col in setting_columns) for row in rows}
    with (DIRECTORY / "source_results_cells.csv").open(encoding="utf-8", newline="") as src:
        results_reader = csv.DictReader(src)
        if results_reader.fieldnames != list(RESULT_COLUMNS):
            raise ValueError("Unexpected results schema")
        results = list(results_reader)
    result_by_id = {int(raw["Sample nr."]): raw for raw in results}
    if len(results) != 256 or set(result_by_id) != set(print_ids):
        raise ValueError("Expected a one-to-one match of all print IDs")
    labels = Counter()
    tied_ballots = 0
    discrepancies = []
    for row in rows:
        raw = result_by_id[row["print_id"]]
        if None in raw or any(not value.strip() for value in raw.values()):
            raise ValueError("Missing field or malformed results row")
        results_row = {new: raw[old].strip() for old, new in RESULT_COLUMNS.items()}
        # Keep both lengths. The other three settings agree for every print.
        for key in ["print_speed_mm_s", "fan_speed_pct", "layer_height_mm"]:
            if Decimal(str(row[key])) != Decimal(results_row[key]):
                raise ValueError(f"{key} mismatch for print {row['print_id']}")
        row["length_design_mm"] = row.pop("length_mm")
        row["length_results_mm"] = results_row["length_results_mm"]
        differs = Decimal(row["length_design_mm"]) != Decimal(row["length_results_mm"])
        row["length_conflict"] = int(differs)
        if differs:
            discrepancies.append(row["print_id"])
        for key in list(RESULT_COLUMNS.values())[5:]:
            row[key] = results_row[key]
            if key != "quality_label" and not Decimal(row[key]).is_finite():
                raise ValueError(f"Non-finite value in {key}")
        votes = [int(row[key]) for key in ["failure_votes", "transition_votes", "success_votes"]]
        if sum(votes) != 3 or min(votes) < 0:
            raise ValueError(f"Invalid votes for print {row['print_id']}")
        tied_ballots += int(votes == [1, 1, 1])
        labels[row["quality_label"]] += 1
    if dict(labels) != {"Failure": 73, "Success": 75, "Transition": 108}:
        raise ValueError("Class counts disagree with the journal data descriptor")
    with (DIRECTORY / "fff_prints.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda row: row["print_id"]))
    audit = {
        "upstream_file_url": SOURCE_URL,
        "official_file_md5": EXPECTED_MD5,
        "verified_upstream_byte_length": len(official_bytes),
        "unit_of_observation": "one print per row",
        "design_rows": len(rows),
        "results_rows": len(results),
        "output_rows": len(rows),
        "results_original_url": "https://rdr.kuleuven.be/api/access/datafile/397421",
        "results_xlsx_md5_as_listed_by_publisher": "ee10c7c1615be64ca9b51c8dfd0b35c7",
        "results_local_format": "transcription of rendered worksheet cell values into CSV",
        "normalized_fields": list(rows[0]),
        "distinct_print_ids": len(set(print_ids)),
        "distinct_design_parameter_combinations": len(combinations),
        "exact_duplicate_design_rows": duplicates,
        "exact_duplicate_results_rows": len(results) - len({tuple(r.values()) for r in results}),
        "matched_print_ids": len(result_by_id),
        "process_parameters_compared_across_sources": len(rows) * 4,
        "nominal_length_disagreement_print_ids": discrepancies,
        "three_way_ties": tied_ballots,
        "class_counts": dict(labels),
        "missing_cells": 0,
        "removed_rows": 0,
        "imputed_cells": 0,
        "quality_outcomes_in_this_table": True,
    }
    (DIRECTORY / "audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit))

if __name__ == "__main__":
    main()
