#!/usr/bin/env python3
"""Audit and normalize the redistributable MSM subset in this candidate package.

This script is independently written for this delivery.  It does not copy code
from the paper's software repository, whose software license is unspecified.
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "source_subset"
CLEAN = ROOT / "cleaned"

SPLITS = {
    "train": {
        "dataset2", "dataset4", "dataset6", "dataset8", "dataset11",
        "dataset12", "dataset14", "dataset15", "dataset16", "dataset17",
        "dataset18",
    },
    "validation": {"dataset5", "dataset7", "dataset19"},
    "internal_test": {"dataset1", "dataset3", "dataset9", "dataset10", "dataset13"},
}

EXPECTED_MACHINE = {
    "imi_vmx30ui": {"paths": 927, "experiments": 19, "labels": {0: 704, 1: 133, 2: 90}},
    "imi_vm20i": {"paths": 1585, "experiments": 37, "labels": {0: 1173, 1: 325, 2: 87}},
}

EXPECTED_SPLIT = {
    "train": {"paths": 563, "experiments": 11, "positives": 127},
    "validation": {"paths": 192, "experiments": 3, "positives": 64},
    "internal_test": {"paths": 172, "experiments": 5, "positives": 32},
    "external": {"paths": 1585, "experiments": 37, "positives": 412},
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def split_for(machine: str, experiment: str) -> str:
    if machine == "imi_vm20i":
        return "external"
    matches = [name for name, experiments in SPLITS.items() if experiment in experiments]
    if len(matches) != 1:
        raise AssertionError(f"split assignment is not unique: {machine}/{experiment}: {matches}")
    return matches[0]


def read_labels() -> list[dict[str, str | int]]:
    rows: list[dict[str, str | int]] = []
    for machine in ("imi_vmx30ui", "imi_vm20i"):
        label_files = sorted(
            (RAW / machine).glob("dataset*/label.csv"),
            key=lambda p: int(p.parent.name.removeprefix("dataset")),
        )
        for label_file in label_files:
            experiment = label_file.parent.name
            split = split_for(machine, experiment)
            with label_file.open(newline="", encoding="utf-8-sig") as handle:
                for ordinal, row in enumerate(csv.DictReader(handle), start=1):
                    label = int(float(row["label"]))
                    if label not in {0, 1, 2}:
                        raise AssertionError(f"unexpected label {label}: {label_file}")
                    rows.append(
                        {
                            "cutting_path_id": f"{machine}/{experiment}/path_{ordinal:03d}",
                            "machine_id": machine,
                            "experiment_id": experiment,
                            "split": split,
                            "path_ordinal": ordinal,
                            "start_s": row["start"],
                            "end_s": row["end"],
                            "state_label": label,
                            "intervention_required": int(label in {1, 2}),
                            "direction": row["direction"],
                            "spindle_speed_n_rpm": row["N"],
                            "axial_depth_ap_mm": row["ap"],
                            "radial_width_ae_mm": row["ae"],
                            "feed_f_mm_min": row["F"],
                            "flutes_z": row["Z"],
                            "tool_diameter_d_mm": row["D"],
                            "tool": row["Tool"],
                            "workpiece": row["Workpiece"],
                            "source_label_file": label_file.relative_to(ROOT).as_posix(),
                        }
                    )
    return rows


def write_cleaned_labels(rows: list[dict[str, str | int]]) -> None:
    CLEAN.mkdir(exist_ok=True)
    out = CLEAN / "path_labels.csv"
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def sensor_file_audit(path: Path) -> dict[str, object]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        rows = 0
        first_time = None
        last_time = None
        for row in reader:
            if not row:
                continue
            rows += 1
            if first_time is None:
                first_time = float(row[0])
            last_time = float(row[0])
    return {
        "path": path.relative_to(ROOT).as_posix(),
        "bytes": path.stat().st_size,
        "rows": rows,
        "columns": len(header),
        "first_time_s": first_time,
        "last_time_s": last_time,
        "sha256": sha256(path),
    }


def summarize(rows: list[dict[str, str | int]]) -> dict[str, object]:
    machine_rows: dict[str, list[dict[str, str | int]]] = defaultdict(list)
    split_rows: dict[str, list[dict[str, str | int]]] = defaultdict(list)
    for row in rows:
        machine_rows[str(row["machine_id"])].append(row)
        split_rows[str(row["split"])].append(row)

    machines: dict[str, object] = {}
    for machine, selected in sorted(machine_rows.items()):
        counts = Counter(int(row["state_label"]) for row in selected)
        experiments = {str(row["experiment_id"]) for row in selected}
        actual = {
            "paths": len(selected),
            "experiments": len(experiments),
            "labels": {str(k): counts[k] for k in (0, 1, 2)},
            "positives": sum(int(row["intervention_required"]) for row in selected),
        }
        expected = EXPECTED_MACHINE[machine]
        assert actual["paths"] == expected["paths"]
        assert actual["experiments"] == expected["experiments"]
        assert {int(k): v for k, v in actual["labels"].items()} == expected["labels"]
        machines[machine] = actual

    splits: dict[str, object] = {}
    experiment_membership: dict[tuple[str, str], set[str]] = defaultdict(set)
    for split, selected in sorted(split_rows.items()):
        experiments = {(str(row["machine_id"]), str(row["experiment_id"])) for row in selected}
        actual = {
            "paths": len(selected),
            "experiments": len(experiments),
            "positives": sum(int(row["intervention_required"]) for row in selected),
            "positive_bearing_experiments": sum(
                any(
                    int(row["intervention_required"])
                    for row in selected
                    if (str(row["machine_id"]), str(row["experiment_id"])) == experiment
                )
                for experiment in experiments
            ),
        }
        for experiment in experiments:
            experiment_membership[experiment].add(split)
        assert {key: actual[key] for key in ("paths", "experiments", "positives")} == EXPECTED_SPLIT[split]
        splits[split] = actual
    assert max(len(value) for value in experiment_membership.values()) == 1

    sensors = [sensor_file_audit(path) for path in sorted(RAW.glob("**/*_mtc.csv"))]
    return {
        "audit_schema": "hbaf-msm-candidate-audit-v1",
        "dataset": {
            "title": "Metal milling anomaly dataset / Multi-Sensor and MTConnect (MSM)",
            "doi": "10.34740/kaggle/ds/8392825",
            "kaggle_dataset_id": 8392825,
            "v1_first_release_exact_date": None,
            "v1_date_note": "Current official API does not expose an exact v1 release date; DOI metadata states 2025 only.",
            "kaggle_current_version": 2,
            "kaggle_last_updated_utc": "2026-03-13T20:01:40.34Z",
            "kaggle_v2_zip_bytes": 14203163495,
            "kaggle_total_bytes": 40412136430,
            "license": "CC BY 4.0",
            "version_note": "Equipment-name typo imi_vm30i corrected to imi_vmx30ui; no raw sensor changes.",
        },
        "paper": {
            "doi": "10.3390/a19110915",
            "online_publication_date": "2026-10-24",
            "data_relation": "No new primary data; AI experiments analyze the older MSM dataset.",
        },
        "rows_total": len(rows),
        "machine_summary": machines,
        "split_summary": splits,
        "experiment_disjoint_verified": True,
        "representative_mtc_files": sensors,
        "source_subset_file_count": sum(1 for p in RAW.rglob("*") if p.is_file()),
    }


def write_manifest() -> None:
    rows = []
    for path in sorted(RAW.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if path.name == "label.csv":
            role = "complete label inventory for one experiment"
        elif path.name.endswith("_mtc.csv"):
            role = "representative unmodified MTConnect stream"
        elif path.suffix == ".xml":
            role = "MTConnect device information model"
        else:
            role = "unmodified source metadata workbook"
        rows.append(
            {
                "path": rel,
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
                "role": role,
                "license": "CC BY 4.0 (source dataset)",
            }
        )
    with (ROOT / "SOURCE_FILE_MANIFEST.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_checksums() -> None:
    excluded = {"SHA256SUMS"}
    paths = [p for p in ROOT.rglob("*") if p.is_file() and p.name not in excluded]
    with (ROOT / "SHA256SUMS").open("w", encoding="utf-8") as handle:
        for path in sorted(paths):
            handle.write(f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}\n")


def main() -> None:
    rows = read_labels()
    write_cleaned_labels(rows)
    report = summarize(rows)
    with (ROOT / "audit_report.json").open("w", encoding="utf-8") as handle:
        json.dump(report, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")
    write_manifest()
    write_checksums()
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
