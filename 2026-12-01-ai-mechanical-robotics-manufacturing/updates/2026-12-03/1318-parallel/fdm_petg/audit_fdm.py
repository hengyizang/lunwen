#!/usr/bin/env python3
"""Independent structure, grouping, and duplication audit for the FDM PETG data."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw" / "Raw-Data-Set.xlsx"
EXPECTED = [
    "Exp", "UTS", "OR", "SP", "IP", "NT", "LH", "LW", "WL", "SL",
    "ID", "VW", "VI", "VS", "FL",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    data = pd.read_excel(RAW, sheet_name="Sheet1")
    if list(data.columns) != EXPECTED:
        raise ValueError(f"unexpected columns: {list(data.columns)}")

    feature_cols = [c for c in data.columns if c not in {"Exp", "UTS"}]
    controllable_cols = [c for c in feature_cols if c != "FL"]
    group_sizes = data.groupby("Exp").size()
    settings_per_group = data.groupby("Exp")[feature_cols].nunique()
    orientations_per_group = data.groupby("Exp")["OR"].nunique()

    condition_rows = data.drop_duplicates("Exp").copy()
    duplicated_conditions = condition_rows.duplicated(feature_cols, keep=False)
    exact_duplicate_rows = int(data.duplicated().sum())

    cleaned = data.sort_values(["Exp", "UTS"], kind="stable").reset_index(drop=True)
    cleaned.insert(1, "replicate_within_exp", cleaned.groupby("Exp").cumcount() + 1)
    cleaned_path = ROOT / "cleaned_raw_data.csv"
    cleaned.to_csv(cleaned_path, index=False, float_format="%.10g")

    group_rows = []
    for exp, group in cleaned.groupby("Exp", sort=True):
        row = {"Exp": int(exp), **{c: group.iloc[0][c] for c in feature_cols}}
        uts = group["UTS"].tolist()
        row.update(
            {
                "UTS_1_MPa": uts[0],
                "UTS_2_MPa": uts[1],
                "UTS_3_MPa": uts[2],
                "UTS_mean_MPa": float(group["UTS"].mean()),
                "UTS_sd_MPa": float(group["UTS"].std(ddof=1)),
            }
        )
        group_rows.append(row)
    group_path = ROOT / "condition_manifest.csv"
    pd.DataFrame(group_rows).to_csv(group_path, index=False, float_format="%.10g")

    audit = {
        "source": {
            "file": str(RAW.relative_to(ROOT)),
            "bytes": RAW.stat().st_size,
            "sha256": sha256(RAW),
        },
        "table": {
            "rows": int(len(data)),
            "columns": int(data.shape[1]),
            "missing_cells": int(data.isna().sum().sum()),
            "exact_duplicate_rows": exact_duplicate_rows,
            "uts_min_MPa": float(data["UTS"].min()),
            "uts_max_MPa": float(data["UTS"].max()),
            "uts_mean_MPa": float(data["UTS"].mean()),
        },
        "conditions": {
            "unique_Exp": int(data["Exp"].nunique()),
            "replicate_count_distribution": {
                str(int(k)): int(v) for k, v in group_sizes.value_counts().sort_index().items()
            },
            "groups_with_multiple_settings": int((settings_per_group.max(axis=1) != 1).sum()),
            "groups_with_multiple_orientations": int((orientations_per_group != 1).sum()),
            "different_Exp_with_identical_complete_settings": int(duplicated_conditions.sum()),
            "orientation_rows": {
                str(k): int(v) for k, v in data["OR"].value_counts().sort_index().items()
            },
            "orientation_groups": {
                str(k): int(v) for k, v in data.groupby("OR")["Exp"].nunique().sort_index().items()
            },
        },
        "split_audit": {
            "correct_unit": "Exp printing condition/plate; all three rows must stay together",
            "row_random_split_would_leak_condition_mates": True,
            "public_scripts_use_outer_LeaveOneGroupOut_by_Exp": True,
            "public_scripts_use_inner_GroupKFold_by_Exp": True,
            "replicates_are_separate_builds": False,
            "note": (
                "The three specimens for one Exp were printed together on one plate. "
                "LOGO prevents condition-mate leakage, but cannot establish cross-printer, "
                "cross-material, cross-filament-batch, or independent-build generalisation."
            ),
        },
        "feature_audit": {
            "features_in_table_including_OR_and_FL": len(feature_cols),
            "controllable_features_including_OR": len(controllable_cols),
            "FL_is_slicer_derived_deterministic_feature": True,
            "FL_is_not_label_leakage": True,
            "FL_is_redundant_proxy_risk": True,
        },
        "coverage_limits": {
            "printer_platforms": 1,
            "polymers": 1,
            "manufacturer_filament_batches": 1,
            "training_specimens": 333,
            "prospective_validation_specimens_described_in_paper": 30,
            "prospective_validation_rows_in_xlsx": 0,
            "three_mf_examples_only": 3,
        },
        "derived": {
            "cleaned_csv": cleaned_path.name,
            "cleaned_csv_sha256": sha256(cleaned_path),
            "condition_manifest": group_path.name,
            "condition_manifest_sha256": sha256(group_path),
        },
    }
    (ROOT / "independent_audit.json").write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
