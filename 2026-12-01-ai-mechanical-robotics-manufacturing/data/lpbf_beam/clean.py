"""Normalize all nine rendered source worksheets. Requires only Python 3."""
import csv
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

DIR = Path(__file__).resolve().parent
MISSING = {"", "--"}

def save(name, columns, rows):
    with (DIR / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        w.writerows(rows)

def main():
    sources = json.loads((DIR / "source_tables.json").read_text(encoding="utf-8"))
    tracks, grains, profiles = [], [], []
    discarded = Counter()
    for src in sources:
        name, sheet, rows = src["file"], src["sheet"], src["rows"]
        if name == "Denudation and tracks size.xlsx":
            # The first row of Denudation width holds the FT observation.
            measures = rows if sheet == "Denudation width" else rows[1:]
            for condition, value, third in measures:
                tracks.append([sheet, condition, value, third])
        elif name == "Grain size.xlsx":
            grains.extend(rows[1:])
        else:
            # The first column has no header or declared unit.
            for source_row, row in enumerate(rows[1:], 2):
                if all(v in MISSING for v in row):
                    discarded[f"{name} / {sheet}"] += 1
                    continue
                axis = row[0]
                if axis in MISSING or len(row) != len(rows[0]):
                    raise ValueError(f"Malformed axis or trace width in {name}, {sheet} row {source_row}")
                for condition, value in zip(rows[0][1:], row[1:]):
                    profiles.append([name.removesuffix(".xlsx").lower(), sheet, source_row, axis,
                                     condition, "" if value in MISSING else value])
    if (len(tracks), len(grains), len(profiles)) != (20, 5, 1995):
        raise ValueError("Unexpected result sizes")
    keys = [(r[0], r[1], Decimal(r[3]), r[4]) for r in profiles]
    if len(set(keys)) != len(keys):
        raise ValueError("Duplicate variable, sheet, axis and beam condition")
    if any(not Decimal(r[-1]).is_finite() for r in profiles if r[-1]):
        raise ValueError("Invalid numeric value")
    save("track_geometry.csv", ["measure", "beam_condition", "value", "companion_value"], tracks)
    save("grain_size.csv", ["beam_condition", "maximum", "average", "error_as_reported"], grains)
    save("process_profiles.csv", ["variable", "source_sheet", "source_row", "source_axis",
                                  "beam_condition", "value"], profiles)
    audit = {
        "input_files": 4, "input_sheets": len(sources), "geometry_rows": len(tracks),
        "grain_summary_rows": len(grains), "profile_rows": len(profiles),
        "profile_numeric_values": sum(r[-1] != "" for r in profiles),
        "profile_missing_values": sum(r[-1] == "" for r in profiles),
        "profile_duplicate_keys": len(keys) - len(set(keys)),
        "profile_source_axis_rows": len(set((r[0], r[1], r[2]) for r in profiles)),
        "removed_source_rows_with_no_axis_and_no_observations": dict(discarded),
        "input_sheets_without_units": True, "imputations": 0,
    }
    (DIR / "audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit))

if __name__ == "__main__":
    main()
