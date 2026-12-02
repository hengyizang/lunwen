#!/usr/bin/env python3
"""Create the deterministic first-N-row NAD raw and cleaned samples."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source_csv", type=Path)
    parser.add_argument("--rows", type=int, default=100)
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    args = parser.parse_args()

    with args.source_csv.open(newline="", encoding="utf-8") as src:
        reader = csv.DictReader(src)
        fieldnames = list(reader.fieldnames or [])
        rows = []
        for source_row, row in enumerate(reader, start=1):
            if source_row > args.rows:
                break
            row["source_row"] = str(source_row)
            rows.append(row)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    stem = args.source_csv.stem
    raw_path = args.output_dir / f"{stem}_first{args.rows}_raw.csv"
    with raw_path.open("w", newline="", encoding="utf-8") as dst:
        writer = csv.DictWriter(dst, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows({name: row[name] for name in fieldnames} for row in rows)

    selected = (
        ["source_row", "timestamp"]
        + [f"pos{i}" for i in range(1, 8)]
        + [f"vel{i}" for i in range(1, 8)]
        + [f"tau{i}" for i in range(1, 8)]
        + [f"tau_ext{i}" for i in range(1, 8)]
        + [f"cmd_pos{i}" for i in range(1, 8)]
        + [f"motor_pos{i}" for i in range(1, 8)]
        + [f"motor_vel{i}" for i in range(1, 8)]
        + ["force_x", "force_y", "force_z"]
        + ["force_x_missing", "force_y_missing", "force_z_missing"]
        + ["torque_ext_x", "torque_ext_y", "torque_ext_z", "lifting"]
    )
    cleaned = []
    for row in rows:
        out = {name: row.get(name, "") for name in selected}
        for name in ("force_x", "force_y", "force_z"):
            missing = row[name] == "-999"
            out[f"{name}_missing"] = "1" if missing else "0"
            if missing:
                out[name] = ""
        cleaned.append(out)

    clean_path = args.output_dir / f"{stem}_first{args.rows}_clean.csv"
    with clean_path.open("w", newline="", encoding="utf-8") as dst:
        writer = csv.DictWriter(dst, fieldnames=selected)
        writer.writeheader()
        writer.writerows(cleaned)


if __name__ == "__main__":
    main()
