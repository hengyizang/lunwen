#!/usr/bin/env python3
"""Audit the official D38 archive and emit compact, deterministic evidence files.

Usage:
  python audit_archive.py --archive /path/to/GNN_Assembly_Line_Delivery_Risk_Code_v1.0.zip --out derived
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path

import pandas as pd

EXPECTED_ARCHIVE_SHA256 = "ae9b4573093994d36ceafb7ff1fbee28bca6e14aae774242adb7c355c762727c"
ROOT = "GNN_Assembly_Line_Delivery_Risk_Code"
SPLITS = ("interpolation", "structural_ood", "size_ood")
SELECTED_METHODS = (
    "HeteroGNN ensemble",
    "Hybrid: HeteroGNN + conformal + learned deferral to simulation",
    "Quantile gradient boosting (contention + queueing features)",
    "Tabular MLP (same prior and loss)",
    "Simulation 8 reps",
    "Simulation 16 reps",
)
MEAN_COLUMNS = (
    "pinball90",
    "pinball50",
    "coverage90",
    "q90_rel_error",
    "cvar_rel_error",
    "tardy_brier",
    "tardiness_cvar_error",
    "quoted_flow_factor",
    "within_system_spearman_q90",
    "cost_seconds",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    archive_sha = sha256(args.archive)
    if archive_sha != EXPECTED_ARCHIVE_SHA256:
        raise SystemExit(f"archive SHA-256 mismatch: {archive_sha}")

    with tempfile.TemporaryDirectory() as temporary:
        temporary_path = Path(temporary)
        with zipfile.ZipFile(args.archive) as zf:
            bad = zf.testzip()
            if bad:
                raise SystemExit(f"ZIP CRC failure: {bad}")
            inventory = []
            for member in zf.infolist():
                if member.is_dir():
                    continue
                payload = zf.read(member.filename)
                inventory.append(
                    {
                        "path": member.filename,
                        "uncompressed_bytes": member.file_size,
                        "compressed_bytes": member.compress_size,
                        "crc32_hex": f"{member.CRC:08x}",
                        "sha256": hashlib.sha256(payload).hexdigest(),
                    }
                )
            pd.DataFrame(inventory).sort_values("path").to_csv(
                args.out / "archive_inventory.csv", index=False
            )
            for split in SPLITS:
                for name in (f"metrics_{split}.csv", f"manifest_{split}.json"):
                    zf.extract(f"{ROOT}/results_full/{name}", temporary_path)
            zf.extract(f"{ROOT}/results_full/summary_metrics.csv", temporary_path)

        result_dir = temporary_path / ROOT / "results_full"
        summary = pd.read_csv(result_dir / "summary_metrics.csv")
        check_rows = []
        subset_frames = []
        headline_frames = []
        split_counts = {}

        for split in SPLITS:
            metrics = pd.read_csv(result_dir / f"metrics_{split}.csv")
            manifest = json.loads((result_dir / f"manifest_{split}.json").read_text())
            published = summary[summary["split"] == split].copy()
            recomputed = metrics.groupby("method", as_index=False)[list(MEAN_COLUMNS)].mean()
            merged = published[["method", *MEAN_COLUMNS]].merge(
                recomputed, on="method", suffixes=("_published", "_recomputed"), validate="one_to_one"
            )
            max_difference = max(
                float((merged[f"{column}_published"] - merged[f"{column}_recomputed"]).abs().max())
                for column in MEAN_COLUMNS
            )
            check_rows.append(
                {
                    "split": split,
                    "methods": int(metrics["method"].nunique()),
                    "systems": int(metrics["sample"].nunique()),
                    "metric_rows": int(len(metrics)),
                    "maximum_absolute_summary_difference": max_difference,
                }
            )
            split_counts[split] = manifest["split"]

            first_base = int(metrics["base_id"].min())
            representative = metrics[
                (metrics["base_id"] == first_base) & metrics["method"].isin(SELECTED_METHODS)
            ].copy()
            representative.insert(0, "selection_rule", "minimum base_id; six prespecified methods")
            subset_frames.append(representative)
            headline_frames.append(published[published["method"].isin(SELECTED_METHODS)])

        pd.DataFrame(check_rows).to_csv(args.out / "summary_recompute_check.csv", index=False)
        pd.concat(subset_frames, ignore_index=True).sort_values(
            ["split", "base_id", "sample", "method"]
        ).to_csv(args.out / "representative_metrics_subset.csv", index=False)
        pd.concat(headline_frames, ignore_index=True).to_csv(
            args.out / "selected_headline_metrics.csv", index=False
        )

        report = {
            "dataset_doi": "10.17632/cfjzswfv8j.1",
            "dataset_version": 1,
            "published_date": "2026-11-17",
            "archive_sha256_expected": EXPECTED_ARCHIVE_SHA256,
            "archive_sha256_observed": archive_sha,
            "zip_crc_test": "pass",
            "archive_file_count": len(inventory),
            "split_counts_from_archived_manifests": split_counts,
            "summary_recompute": check_rows,
            "representative_subset": {
                "unit": "configuration-method metric row",
                "selection": "minimum base_id in each split, all family configurations, six prespecified methods",
                "rows": int(sum(len(frame) for frame in subset_frames)),
            },
        }
        (args.out / "audit_summary.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
