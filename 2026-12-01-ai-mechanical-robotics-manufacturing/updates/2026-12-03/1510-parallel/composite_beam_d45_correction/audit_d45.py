#!/usr/bin/env python3
"""Independent audit of the official D45 composite-beam release.

This script intentionally avoids loading the deposited pickle models.  It
checks the published split geometry, reconstructs the analytical target, and
runs a fixed ExtraTrees smoke baseline under row-random and exact-layup-group
holdouts.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GroupShuffleSplit, train_test_split


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "raw" / "dataset_10000_LTB.csv"
OUT = ROOT / "derived"
OUT.mkdir(exist_ok=True)


def metrics(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]:
    return {
        "r2": float(r2_score(y_true, y_pred)),
        "mae_Pcr_kg": float(mean_absolute_error(y_true, y_pred)),
    }


def main() -> None:
    df = pd.read_csv(DATA)
    assert len(df) == 10_000
    assert df["sample_id"].nunique() == 10_000

    strata = df["regime"].astype(str) + "|" + df["material"].astype(str)
    all_idx = np.arange(len(df))
    train_idx, test_idx = train_test_split(
        all_idx, test_size=0.2, random_state=42, stratify=strata
    )

    layup_group = (
        df["material"].astype(str)
        + "|"
        + df[["theta1", "theta2", "theta3", "theta4"]]
        .astype(str)
        .agg("|".join, axis=1)
    )
    train_groups = set(layup_group.iloc[train_idx])
    test_groups = set(layup_group.iloc[test_idx])

    group_table = (
        pd.DataFrame(
            {
                "layup_group": layup_group,
                "published_split": np.where(
                    np.isin(all_idx, train_idx), "train", "test"
                ),
            }
        )
        .groupby(["layup_group", "published_split"])
        .size()
        .unstack(fill_value=0)
        .reset_index()
    )
    group_table["crosses_published_split"] = (
        (group_table.get("train", 0) > 0) & (group_table.get("test", 0) > 0)
    )
    group_table.to_csv(OUT / "published_split_layup_groups.csv", index=False)

    # The generator defines Pcr_N = 16.94*h/L^2*sqrt(DY*DT-DYT^2), then
    # divides by 9.81.  This is an exact target reconstruction, not a fitted
    # physical validation.
    formula_pred = (
        16.94
        * df["height_h"]
        / (df["length_L"] ** 2)
        * np.sqrt(np.maximum(0.0, df["DY"] * df["DT"] - df["DYT"] ** 2))
        / 9.81
    )

    pure_features = [
        "material_code",
        "theta1",
        "theta2",
        "theta3",
        "theta4",
        "length_L",
        "height_h",
        "thickness_t",
        "aspect_L_h",
        "slenderness_h_t",
        "slenderness_L_t",
        "E1",
        "E2",
        "nu12",
        "G12",
        "Vf",
    ]
    physics_features = pure_features + ["DY", "DT", "DYT"]
    smoke = {}

    grouped = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    group_train, group_test = next(grouped.split(df, groups=layup_group))
    for label, features in (
        ("pure", pure_features),
        ("physics", physics_features),
    ):
        random_model = ExtraTreesRegressor(
            n_estimators=200,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=1,
        ).fit(df.iloc[train_idx][features], df.iloc[train_idx]["Pcr_kg"])
        group_model = ExtraTreesRegressor(
            n_estimators=200,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=1,
        ).fit(df.iloc[group_train][features], df.iloc[group_train]["Pcr_kg"])
        smoke[label] = {
            "published_like_random_stratified": {
                "train_rows": int(len(train_idx)),
                "test_rows": int(len(test_idx)),
                **metrics(
                    df.iloc[test_idx]["Pcr_kg"],
                    random_model.predict(df.iloc[test_idx][features]),
                ),
            },
            "exact_layup_group_holdout": {
                "train_rows": int(len(group_train)),
                "test_rows": int(len(group_test)),
                "test_groups": int(layup_group.iloc[group_test].nunique()),
                **metrics(
                    df.iloc[group_test]["Pcr_kg"],
                    group_model.predict(df.iloc[group_test][features]),
                ),
            },
        }

    official_results = pd.read_csv(ROOT / "raw" / "train_and_tune_v2_results.csv")
    ablation = pd.read_csv(ROOT / "raw" / "ablation_leakage_results.csv")
    external = pd.read_csv(ROOT / "raw" / "experimental_ml_benchmark.csv")
    design = json.loads(
        (ROOT / "raw" / "design_equation_fit_results.json").read_text(encoding="utf-8")
    )

    summary = {
        "official_release": {
            "doi": "10.17632/27xts4ddtx.1",
            "version": 1,
            "live_page_publication_date": "2026-12-01",
            "file_timestamp_date": "2026-12-01",
            "license": "CC BY 4.0",
            "download_all_bytes": 24_025_954,
            "download_all_sha256": "90c54d29e2385b0e2a6fe5f05fa93a84d30e4b1074e0f6edad555bb725c4452d",
        },
        "dataset": {
            "rows": int(len(df)),
            "columns": int(len(df.columns)),
            "unique_sample_ids": int(df["sample_id"].nunique()),
            "materials": df["material"].value_counts().sort_index().to_dict(),
            "regimes": df["regime"].value_counts().sort_index().to_dict(),
            "exact_layup_material_groups": int(layup_group.nunique()),
        },
        "published_split_audit": {
            "train_rows": int(len(train_idx)),
            "test_rows": int(len(test_idx)),
            "strata": int(strata.nunique()),
            "layup_groups_crossing_train_test": int(len(train_groups & test_groups)),
            "test_rows_with_layup_group_seen_in_train": int(
                layup_group.iloc[test_idx].isin(train_groups).sum()
            ),
            "test_fraction_with_layup_group_seen_in_train": float(
                layup_group.iloc[test_idx].isin(train_groups).mean()
            ),
            "test_only_layup_groups": int(len(test_groups - train_groups)),
        },
        "target_circularity": {
            "formula": "Pcr_kg=(16.94*h/L^2)*sqrt(DY*DT-DYT^2)/9.81",
            "max_abs_reconstruction_error": float(
                np.max(np.abs(formula_pred - df["Pcr_kg"]))
            ),
            "formula_r2": float(r2_score(df["Pcr_kg"], formula_pred)),
            "unit_note": "Pcr_kg is N divided by 9.81, i.e. a kg-force-equivalent load label, not mass.",
        },
        "official_ai_results": {
            "best_test_row": official_results.sort_values("test_R2", ascending=False)
            .iloc[0]
            .to_dict(),
            "angles_only_best_test_r2": float(
                ablation.loc[ablation["variant"] == "angles_only", "test_R2"].max()
            ),
            "invariants_no_geom_best_test_r2": float(
                ablation.loc[
                    ablation["variant"] == "invariants_no_geom", "test_R2"
                ].max()
            ),
            "physical_benchmark_rows": int(len(external)),
            "xgb_physics_abs_pct_vs_southwell_mean": float(
                external["Diff_XGB_Phys_vs_Southwell_%"].abs().mean()
            ),
            "xgb_physics_abs_pct_vs_southwell_max": float(
                external["Diff_XGB_Phys_vs_Southwell_%"].abs().max()
            ),
            "design_equation_package_self_audit": {
                "published_claimed_synthetic_r2": design["published_formula"][
                    "claimed_vs_synthetic_10000"
                ]["R2"],
                "recomputed_synthetic_r2": design["metrics"][
                    "synthetic_10000_as_published_A1_b0p125"
                ]["R2"],
                "substantiating_derivation_code_found": design["published_formula"][
                    "substantiating_code_found_in_repo"
                ],
                "experimental_10_refit_A_and_b_LOOCV_r2": design["metrics"][
                    "experimental_10_refit_A_and_b_LOOCV_vs_Southwell"
                ]["R2"],
            },
        },
        "independent_smoke": smoke,
        "risk_notes": [
            "The current official split is row-level and stratified by regime x material, not grouped by exact layup or geometry family.",
            "Five canonical regimes repeat the same layup within each material, so 74.15% of test rows have an exact material-plus-layup group in training.",
            "Physics-mode features contain DY, DT, DYT, h and L, the exact ingredients of the deterministic target formula; near-perfect test R2 is therefore not independent physical validation.",
            "The ten physical beams come from Bani Hani et al. (2024), which also supplies calibration ranges and constants for the generator; this is a small legacy benchmark, not a new independent manufacturing batch.",
            "The deposit's own design-equation audit says the published synthetic R2 claim 0.9872 recomputes as 0.97697, the claimed derivation code was not found, and the two-parameter N=10 experimental fit falls to R2 0.95065 under leave-one-out validation.",
            "The associated Results in Engineering manuscript is identified only by submission number RINENG-D-26-26016; no public paper DOI or accepted-version date was verified.",
        ],
    }
    (OUT / "audit_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
