#!/usr/bin/env python3
"""Audit the official LUSITANOv2 YOLO labels and temporal split mixing."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


SPLITS = ("train", "val", "test")
THRESHOLDS = (0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 60.0)


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("labels_root", type=Path, help="Directory containing train/val/test label folders")
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    records: list[dict] = []
    anomalies: list[dict] = []
    split_counts: dict[str, Counter] = {split: Counter() for split in SPLITS}
    affected_files: dict[str, set[str]] = {split: set() for split in SPLITS}
    affected_file_rows: dict[tuple[str, str], int] = {}
    split_dates: dict[str, set] = {split: set() for split in SPLITS}

    for split in SPLITS:
        for path in sorted((args.labels_root / split).glob("*.txt")):
            timestamp = datetime.strptime(path.stem, "%Y%m%d_%H%M%S_%f")
            split_dates[split].add(timestamp.date())
            parsed_rows = []
            for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
                if not line.strip():
                    continue
                parts = line.split()
                class_id = int(parts[0])
                x_center, y_center, width, height = map(float, parts[1:])
                is_zero_area = width <= 0 or height <= 0
                parsed_rows.append((line_number, class_id, x_center, y_center, width, height, line))
                split_counts[split]["objects"] += 1
                split_counts[split][f"class_{class_id}"] += 1
                if is_zero_area:
                    split_counts[split]["zero_area"] += 1
                if class_id != 0:
                    split_counts[split]["nonzero_class"] += 1
                    affected_files[split].add(path.name)
                if is_zero_area or class_id != 0:
                    anomalies.append(
                        {
                            "split": split,
                            "file": path.name,
                            "timestamp": timestamp.isoformat(timespec="milliseconds"),
                            "line_number": line_number,
                            "original_class_id": class_id,
                            "x_center": x_center,
                            "y_center": y_center,
                            "width": width,
                            "height": height,
                            "zero_area": int(is_zero_area),
                            "recommended_action": "drop" if is_zero_area else "remap_class_to_0",
                        }
                    )
            split_counts[split]["label_files"] += 1
            affected_file_rows[(split, path.name)] = len(parsed_rows)
            records.append(
                {
                    "dt": timestamp,
                    "split": split,
                    "file": path.name,
                    "object_count": len(parsed_rows),
                    "rows": parsed_rows,
                }
            )

    records.sort(key=lambda row: (row["dt"], row["split"], row["file"]))

    split_summary = []
    for split in SPLITS:
        c = split_counts[split]
        split_summary.append(
            {
                "split": split,
                "label_files": c["label_files"],
                "object_rows": c["objects"],
                "class_0_rows": c["class_0"],
                "class_1_rows": c["class_1"],
                "class_2_rows": c["class_2"],
                "files_with_nonzero_class": len(affected_files[split]),
                "all_rows_in_nonzero_class_files": sum(affected_file_rows[(split, f)] for f in affected_files[split]),
                "zero_area_rows": c["zero_area"],
                "valid_rows_after_cleaning": c["objects"] - c["zero_area"],
                "acquisition_dates": len(split_dates[split]),
            }
        )
    total = Counter()
    for c in split_counts.values():
        total.update(c)
    split_summary.append(
        {
            "split": "TOTAL",
            "label_files": total["label_files"],
            "object_rows": total["objects"],
            "class_0_rows": total["class_0"],
            "class_1_rows": total["class_1"],
            "class_2_rows": total["class_2"],
            "files_with_nonzero_class": sum(len(v) for v in affected_files.values()),
            "all_rows_in_nonzero_class_files": sum(
                affected_file_rows[(split, f)] for split in SPLITS for f in affected_files[split]
            ),
            "zero_area_rows": total["zero_area"],
            "valid_rows_after_cleaning": total["objects"] - total["zero_area"],
            "acquisition_dates": len({row["dt"].date() for row in records}),
        }
    )
    write_csv(args.output_dir / "label_split_audit.csv", list(split_summary[0]), split_summary)
    write_csv(
        args.output_dir / "label_anomalies.csv",
        list(anomalies[0]),
        sorted(anomalies, key=lambda row: (row["timestamp"], row["split"], row["file"], row["line_number"])),
    )

    adjacent = []
    for left, right in zip(records, records[1:]):
        gap = (right["dt"] - left["dt"]).total_seconds()
        if left["split"] != right["split"]:
            adjacent.append(
                {
                    "gap_seconds": f"{gap:.3f}",
                    "left_split": left["split"],
                    "left_file": left["file"],
                    "right_split": right["split"],
                    "right_file": right["file"],
                }
            )
    adjacent.sort(key=lambda row: (float(row["gap_seconds"]), row["left_file"], row["right_file"]))
    write_csv(args.output_dir / "closest_cross_split_pairs.csv", list(adjacent[0]), adjacent[:250])

    temporal_summary = []
    pairs = list(zip(records, records[1:]))
    for threshold in THRESHOLDS:
        within = [pair for pair in pairs if (pair[1]["dt"] - pair[0]["dt"]).total_seconds() <= threshold]
        temporal_summary.append(
            {
                "measure": "adjacent_pair_threshold",
                "threshold_seconds": threshold,
                "total_adjacent_pairs": len(within),
                "cross_split_adjacent_pairs": sum(a["split"] != b["split"] for a, b in within),
                "mixed_bursts": "",
                "records_in_mixed_bursts": "",
                "notes": "Adjacent among defect-image label timestamps only",
            }
        )

    bursts = []
    current = [records[0]]
    for record in records[1:]:
        if (record["dt"] - current[-1]["dt"]).total_seconds() <= 1.0:
            current.append(record)
        else:
            bursts.append(current)
            current = [record]
    bursts.append(current)
    mixed = [burst for burst in bursts if len({row["split"] for row in burst}) > 1]
    temporal_summary.append(
        {
            "measure": "burst_gap_le_1s",
            "threshold_seconds": 1.0,
            "total_adjacent_pairs": "",
            "cross_split_adjacent_pairs": "",
            "mixed_bursts": len(mixed),
            "records_in_mixed_bursts": sum(len(burst) for burst in mixed),
            "notes": f"{len(bursts)} bursts total; maximum mixed burst {max(map(len, mixed))}",
        }
    )
    date_splits = defaultdict(set)
    for record in records:
        date_splits[record["dt"].date()].add(record["split"])
    temporal_summary.append(
        {
            "measure": "acquisition_date_overlap",
            "threshold_seconds": "",
            "total_adjacent_pairs": len(date_splits),
            "cross_split_adjacent_pairs": sum(len(splits) > 1 for splits in date_splits.values()),
            "mixed_bursts": sum(len(splits) == 3 for splits in date_splits.values()),
            "records_in_mixed_bursts": "",
            "notes": "Columns are total dates / dates in >1 split / dates in all 3 splits",
        }
    )
    write_csv(args.output_dir / "temporal_split_audit.csv", list(temporal_summary[0]), temporal_summary)

    representative_files = set()
    for row in adjacent[:10]:
        representative_files.add((row["left_split"], row["left_file"]))
        representative_files.add((row["right_split"], row["right_file"]))
    representative = []
    by_key = {(row["split"], row["file"]): row for row in records}
    for split, filename in sorted(representative_files):
        record = by_key[(split, filename)]
        for line_number, class_id, x, y, width, height, raw in record["rows"]:
            zero = width <= 0 or height <= 0
            representative.append(
                {
                    "split": split,
                    "source_file": filename,
                    "timestamp": record["dt"].isoformat(timespec="milliseconds"),
                    "line_number": line_number,
                    "original_yolo_row": raw,
                    "clean_class_id": "" if zero else 0,
                    "clean_x_center": "" if zero else x,
                    "clean_y_center": "" if zero else y,
                    "clean_width": "" if zero else width,
                    "clean_height": "" if zero else height,
                    "action": "drop_zero_area" if zero else ("remap_class_to_0" if class_id != 0 else "keep"),
                }
            )
    write_csv(args.output_dir / "representative_clean_labels.csv", list(representative[0]), representative)


if __name__ == "__main__":
    main()
