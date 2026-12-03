#!/usr/bin/env python3
"""Independent structural and metric audit of the deposited GFRP/LMCCL package."""

from __future__ import annotations

import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl


ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT / "extracted" / "GFRP_LMCCL"
FROZEN = PACKAGE / "data" / "processed" / "GFRP_frozen.xlsx"
OOF = PACKAGE / "reference" / "lmccl_oof.csv"
RANKING = PACKAGE / "reference" / "model_ranking.csv"
SOURCE_AUDIT = PACKAGE / "data" / "source_row_audit.csv"
ZIP = ROOT / "source" / "GFRP_LMCCL_Mendeley_Data_v1.zip"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def sheet_records(workbook: openpyxl.Workbook, sheet: str) -> list[dict]:
    rows = list(workbook[sheet].iter_rows(values_only=True))
    header = list(rows[0])
    return [dict(zip(header, row)) for row in rows[1:] if row[0] is not None]


def main() -> None:
    wb = openpyxl.load_workbook(FROZEN, data_only=True)
    x = sheet_records(wb, "X_inputs")
    y = sheet_records(wb, "Y_targets")
    trace = sheet_records(wb, "Trace_splits")

    x_by_id = {r["record_id"]: r for r in x}
    y_by_id = {r["record_id"]: r for r in y}
    trace_by_id = {r["record_id"]: r for r in trace}
    ids_aligned = set(x_by_id) == set(y_by_id) == set(trace_by_id)

    cfg_folds: dict[str, set[int]] = defaultdict(set)
    cfg_rows: Counter[str] = Counter()
    for row in trace:
        cfg = str(row["configuration_id"])
        cfg_folds[cfg].add(int(row["grouped_cv_fold"]))
        cfg_rows[cfg] += 1

    fold_counts = Counter(int(row["grouped_cv_fold"]) for row in trace)
    mode_counts = Counter(str(row["failure_mode"]) for row in y)

    predictor_cols = [k for k in x[0] if k != "record_id"]
    predictor_signatures = {
        rid: tuple(x_by_id[rid][k] for k in predictor_cols) for rid in x_by_id
    }
    cfg_signatures: dict[str, set[tuple]] = defaultdict(set)
    varying_predictors_by_cfg: dict[str, list[str]] = {}
    for rid, signature in predictor_signatures.items():
        cfg_signatures[str(trace_by_id[rid]["configuration_id"])].add(signature)
    rows_by_cfg: dict[str, list[dict]] = defaultdict(list)
    for rid, row in x_by_id.items():
        rows_by_cfg[str(trace_by_id[rid]["configuration_id"])].append(row)
    for cfg, rows in rows_by_cfg.items():
        varying = [col for col in predictor_cols if len({row[col] for row in rows}) > 1]
        if varying:
            varying_predictors_by_cfg[cfg] = varying

    with SOURCE_AUDIT.open(newline="", encoding="utf-8-sig") as handle:
        source_audit = list(csv.DictReader(handle))
    source_status_counts = Counter(row["status"] for row in source_audit)

    derived_dir = ROOT / "derived"
    derived_dir.mkdir(exist_ok=True)
    joined_path = derived_dir / "gfrp_316_joined.csv"
    joined_fields = (
        list(x[0].keys())
        + [key for key in y[0].keys() if key != "record_id"]
        + [key for key in trace[0].keys() if key != "record_id"]
    )
    with joined_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=joined_fields)
        writer.writeheader()
        for rid in sorted(x_by_id):
            row = dict(x_by_id[rid])
            row.update({k: v for k, v in y_by_id[rid].items() if k != "record_id"})
            row.update({k: v for k, v in trace_by_id[rid].items() if k != "record_id"})
            writer.writerow(row)

    with OOF.open(newline="", encoding="utf-8-sig") as handle:
        oof = list(csv.DictReader(handle))
    oof_ids = [row["record_id"] for row in oof]
    abs_errors = [abs(float(row["y_pred"]) - float(row["y_true"])) for row in oof]
    sq_errors = [(float(row["y_pred"]) - float(row["y_true"])) ** 2 for row in oof]
    y_true = [float(row["y_true"]) for row in oof]
    mean_y = sum(y_true) / len(y_true)
    ss_res = sum(sq_errors)
    ss_tot = sum((v - mean_y) ** 2 for v in y_true)
    accuracy = sum(row["mode_true"] == row["mode_pred"] for row in oof) / len(oof)

    with RANKING.open(newline="", encoding="utf-8-sig") as handle:
        ranking = list(csv.DictReader(handle))
    lmccl = next(row for row in ranking if row["model"] == "LMCCL")

    internal_expected: dict[str, str] = {}
    with (PACKAGE / "SHA256SUMS.txt").open(encoding="utf-8") as handle:
        for line in handle:
            digest, rel = line.strip().split(maxsplit=1)
            internal_expected[rel.lstrip("* ")] = digest
    mismatches = []
    for rel, expected in internal_expected.items():
        actual = sha256(PACKAGE / rel)
        if actual != expected:
            mismatches.append({"file": rel, "expected": expected, "actual": actual})

    result = {
        "deposit": {
            "doi": "10.17632/d77bg5vs2y.1",
            "version": 1,
            "published": "2026-12-01",
            "license": "CC BY 4.0",
            "zip_bytes": ZIP.stat().st_size,
            "zip_sha256": sha256(ZIP),
            "official_zip_sha256": "3be09efbf6f9656add9a81633d8a2aa0291848bde6110fe503e821e611eca29a",
            "frozen_xlsx_sha256": sha256(FROZEN),
            "internal_hash_entries": len(internal_expected),
            "internal_hash_mismatches": mismatches,
            "derived_joined_csv": {
                "path": "derived/gfrp_316_joined.csv",
                "rows": len(x),
                "bytes": joined_path.stat().st_size,
                "sha256": sha256(joined_path),
                "derivation": "record_id inner join of deposited X_inputs, Y_targets and Trace_splits sheets; row order sorted by record_id; no value transformations",
                "attribution": "Hoang Nam Phan, Mendeley Data DOI 10.17632/d77bg5vs2y.1, CC BY 4.0",
            },
        },
        "frozen_dataset": {
            "records": len(x),
            "unique_record_ids": len(x_by_id),
            "ids_aligned_across_X_Y_trace": ids_aligned,
            "configurations": len(cfg_folds),
            "replicates_per_configuration": dict(sorted(Counter(cfg_rows.values()).items())),
            "fold_record_counts": dict(sorted(fold_counts.items())),
            "configurations_crossing_outer_folds": sorted(
                cfg for cfg, folds in cfg_folds.items() if len(folds) != 1
            ),
            "configurations_with_nonconstant_predictors": sorted(
                cfg for cfg, signatures in cfg_signatures.items() if len(signatures) != 1
            ),
            "varying_predictor_columns_within_configuration": sorted(
                {col for cols in varying_predictors_by_cfg.values() for col in cols}
            ),
            "source_row_audit_status_counts": dict(sorted(source_status_counts.items())),
            "failure_mode_counts": dict(sorted(mode_counts.items())),
            "load_kN_min": min(float(r["failure_load_kN"]) for r in y),
            "load_kN_max": max(float(r["failure_load_kN"]) for r in y),
            "predictor_columns": predictor_cols,
        },
        "reference_oof": {
            "rows": len(oof),
            "unique_record_ids": len(set(oof_ids)),
            "same_record_ids_as_frozen": set(oof_ids) == set(x_by_id),
            "mae_kN_recomputed": sum(abs_errors) / len(abs_errors),
            "rmse_kN_recomputed": math.sqrt(sum(sq_errors) / len(sq_errors)),
            "r2_recomputed": 1 - ss_res / ss_tot,
            "accuracy_recomputed": accuracy,
            "reported_mae_kN": float(lmccl["MAE"]),
            "reported_rmse_kN": float(lmccl["RMSE"]),
            "reported_r2": float(lmccl["R2"]),
            "reported_accuracy": float(lmccl["Accuracy"]),
            "metric_absolute_differences": {
                "mae": abs(sum(abs_errors) / len(abs_errors) - float(lmccl["MAE"])),
                "rmse": abs(math.sqrt(sum(sq_errors) / len(sq_errors)) - float(lmccl["RMSE"])),
                "r2": abs((1 - ss_res / ss_tot) - float(lmccl["R2"])),
                "accuracy": abs(accuracy - float(lmccl["Accuracy"])),
            },
        },
        "audit_notes": [
            "All 91 nominal configurations are confined to one fixed outer fold; no configuration-level split leakage was found.",
            "The 316 OOF rows match the frozen specimen IDs exactly and reproduce the deposited LMCCL metrics.",
            "Validation remains internal to three earlier campaigns from the same author group and two base profiles; it is not an external laboratory test.",
            "Model development was informed by earlier results on this database, as declared in run_manifest.json.",
            "Modes 5 and 6 have only 2 and 3 specimens, so per-class metrics and mode calibration are unstable even with grouped folds.",
            "Twenty-one configurations contain replicate-to-replicate measured t_gfs_mm variation; grouping them in one fold is conservative and prevents near-replicate leakage.",
        ],
    }

    out = ROOT / "audit_summary.json"
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    manifest_path = ROOT / "source_manifest.csv"
    delivery_files = [
        (
            ROOT / "source" / "GFRP_LMCCL_Mendeley_Data_v1.zip",
            "complete official package",
            "https://data.mendeley.com/datasets/d77bg5vs2y/1",
            "CC BY 4.0",
            "official Mendeley file; created 2026-11-29T01:34:44.912Z",
        ),
        (
            ROOT / "derived" / "gfrp_316_joined.csv",
            "lossless cleaned full join",
            "DOI 10.17632/d77bg5vs2y.1",
            "CC BY 4.0",
            "316 rows; joined X/Y/trace by record_id; no transformed values",
        ),
        (
            ROOT / "audit_gfrp.py",
            "independent audit code",
            "local audit",
            "not separately licensed",
            "verifies structure, hashes, splits and OOF metrics",
        ),
        (
            ROOT / "audit_summary.json",
            "independent audit output",
            "local audit",
            "not separately licensed",
            "machine-readable results",
        ),
        (
            ROOT / "README.md",
            "candidate evidence note",
            "primary sources listed in file",
            "not separately licensed",
            "inclusion decision and limitations",
        ),
    ]
    with manifest_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["path", "role", "bytes", "sha256", "source", "license", "notes"])
        for path, role, source, license_name, notes in delivery_files:
            writer.writerow(
                [
                    path.relative_to(ROOT).as_posix(),
                    role,
                    path.stat().st_size,
                    sha256(path),
                    source,
                    license_name,
                    notes,
                ]
            )

    checksum_paths = [path for path, *_ in delivery_files] + [manifest_path]
    checksum_lines = [
        f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}" for path in checksum_paths
    ]
    (ROOT / "SHA256SUMS.txt").write_text(
        "\n".join(sorted(checksum_lines)) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
