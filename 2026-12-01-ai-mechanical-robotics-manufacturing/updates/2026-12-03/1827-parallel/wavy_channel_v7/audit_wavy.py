#!/usr/bin/env python3
"""Independent structural, split, and metric audit for the extracted v7 subset."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
OUT = ROOT / "derived"
FEATURES = ["Re", "Pr", "Da", "epsi", "Hp_mm", "a_mm", "Lw_mm"]
TARGETS = [("Nuavg", "Nuavg_pred_RF"), ("DelP_Pa", "DelP_pred_RF")]


def metrics(y_true: pd.Series, y_pred: pd.Series) -> dict[str, float]:
    return {
        "R2": float(r2_score(y_true, y_pred)),
        "MAE": float(mean_absolute_error(y_true, y_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
    }


def close_row(actual: dict[str, float], expected: pd.Series, tol: float = 1e-10) -> None:
    for key, value in actual.items():
        if not np.isclose(value, float(expected[key]), rtol=tol, atol=tol):
            raise AssertionError(f"metric mismatch for {key}: {value} != {expected[key]}")


def main() -> None:
    df = pd.read_csv(RAW / "ML_dataset_longform.csv")
    random_split = pd.read_csv(RAW / "random80_20_split.csv")
    logo = pd.read_csv(RAW / "logo_geometry_folds.csv.gz")
    wre = pd.read_csv(RAW / "withheld_re_folds.csv")

    assert df.shape == (4608, 12)
    assert not df.isna().any().any()
    assert df["case_uid"].is_unique
    assert not df.duplicated(["geometry_id", "raw_row_id"]).any()
    assert df[FEATURES].drop_duplicates().shape[0] == 4608
    assert set(df["geometry_id"].unique()) == {f"G{i:02d}" for i in range(1, 7)}
    assert df[["a_mm", "Lw_mm"]].drop_duplicates().shape[0] == 6
    assert df[["a_mm", "Lw_mm", "Hp_mm"]].drop_duplicates().shape[0] == 18
    assert df[["Re", "Pr", "Da", "epsi", "Hp_mm"]].drop_duplicates().shape[0] == 768
    assert df.groupby("geometry_id").size().eq(768).all()

    assert random_split.shape == (4608, 2)
    assert random_split["case_uid"].is_unique
    assert set(random_split["case_uid"]) == set(df["case_uid"])
    random_counts = random_split["split"].value_counts().to_dict()
    assert random_counts == {"train": 3686, "test": 922}
    joined = df.merge(random_split, on="case_uid", validate="one_to_one")
    train = joined[joined["split"] == "train"]
    test = joined[joined["split"] == "test"]
    random_overlap = {
        "geometry_ids": sorted(set(train.geometry_id) & set(test.geometry_id)),
        "Re_levels": sorted(set(train.Re) & set(test.Re)),
        "Pr_levels": sorted(set(train.Pr) & set(test.Pr)),
        "Da_levels": sorted(set(train.Da) & set(test.Da)),
        "epsi_levels": sorted(set(train.epsi) & set(test.epsi)),
        "Hp_levels": sorted(set(train.Hp_mm) & set(test.Hp_mm)),
    }
    assert all(random_overlap.values())

    logo_folds = sorted(logo["logo_fold"].unique())
    assert len(logo_folds) == 6 and logo.shape[0] == 4608 * 6
    logo_test_seen: list[str] = []
    for fold in logo_folds:
        part = logo[logo["logo_fold"] == fold]
        assert part.shape[0] == 4608
        te = part[part["split"] == "test"]
        tr = part[part["split"] == "train"]
        assert len(te) == 768 and len(tr) == 3840
        assert set(te.geometry_id).isdisjoint(set(tr.geometry_id))
        assert te.geometry_id.nunique() == 1
        logo_test_seen.extend(te.case_uid.tolist())
    assert len(logo_test_seen) == 4608 and len(set(logo_test_seen)) == 4608

    re_folds = sorted(wre["fold_name"].unique())
    assert len(re_folds) == 4 and wre.shape[0] == 4608 * 4
    re_test_seen: list[str] = []
    for fold in re_folds:
        part = wre[wre["fold_name"] == fold]
        assert part.shape[0] == 4608
        te = part[part["split"] == "test"]
        tr = part[part["split"] == "train"]
        assert len(te) == 1152 and len(tr) == 3456
        assert set(te.Re).isdisjoint(set(tr.Re))
        assert te.Re.nunique() == 1
        re_test_seen.extend(te.case_uid.tolist())
    assert len(re_test_seen) == 4608 and len(set(re_test_seen)) == 4608

    recomputed: list[dict] = []
    for protocol, pred_file, fold_col, published_file in [
        ("LOGO", "logo_pooled_predictions.csv.gz", "fold_name", "logo_fold_metrics.csv"),
        ("WITHHELD_RE", "withheld_re_pooled_predictions.csv.gz", "fold_name", "withheld_re_fold_metrics.csv"),
    ]:
        pred = pd.read_csv(RAW / pred_file)
        published = pd.read_csv(RAW / published_file)
        assert pred.shape[0] == 4608
        assert pred.case_uid.is_unique
        for fold_name, fold_df in pred.groupby(fold_col):
            for target, pred_col in TARGETS:
                result = metrics(fold_df[target], fold_df[pred_col])
                expected = published[(published.fold_name == fold_name) & (published.output == target)].iloc[0]
                close_row(result, expected)
                recomputed.append({"protocol": protocol, "fold_name": fold_name, "output": target, **result})

    # Verify the archived random predictions exactly, then independently rerun the
    # documented model. A small rerun delta is retained because tree construction
    # can drift slightly across scikit-learn/runtime versions.
    rf_rows: list[dict] = []
    published_random = pd.read_csv(RAW / "test_metrics.csv")
    archived_random = pd.read_csv(RAW / "test_predictions.csv")
    assert archived_random.shape[0] == 922 and archived_random.case_uid.is_unique
    assert set(archived_random.case_uid) == set(test.case_uid)
    for target, pred_col in TARGETS:
        archived_result = metrics(archived_random[target], archived_random[pred_col])
        expected = published_random[published_random.output == target].iloc[0]
        close_row(archived_result, expected)
        recomputed.append({"protocol": "Random 80/20 archived predictions", "fold_name": "fixed", "output": target, **archived_result})

    rerun_deltas: dict[str, dict[str, float]] = {}
    for target, _ in TARGETS:
        model = RandomForestRegressor(
            n_estimators=800, min_samples_leaf=2, random_state=42, n_jobs=-1
        )
        model.fit(train[FEATURES], train[target])
        pred = model.predict(test[FEATURES])
        result = metrics(test[target], pred)
        expected = published_random[published_random.output == target].iloc[0]
        deltas = {}
        for key in ("R2", "MAE", "RMSE"):
            delta = round(result[key] - float(expected[key]), 12)
            deltas[key] = 0.0 if abs(delta) < 5e-13 else delta
        assert max(abs(value) for value in deltas.values()) < 1e-3
        rerun_deltas[target] = deltas
        rf_rows.append({"protocol": "Random 80/20 independent rerun", "fold_name": "fixed", "output": target, **result})
    recomputed.extend(rf_rows)

    pd.DataFrame(recomputed).round(12).to_csv(OUT / "recomputed_metrics.csv", index=False)
    summary = {
        "status": "PASS",
        "dataset": {
            "rows": len(df),
            "columns": len(df.columns),
            "unique_case_uid": int(df.case_uid.nunique()),
            "geometry_groups": int(df.geometry_id.nunique()),
            "geometry_configurations_a_Lw_Hp": int(df[["a_mm", "Lw_mm", "Hp_mm"]].drop_duplicates().shape[0]),
            "operating_combinations_per_geometry": int(df[["Re", "Pr", "Da", "epsi", "Hp_mm"]].drop_duplicates().shape[0]),
            "missing_values": int(df.isna().sum().sum()),
            "duplicate_feature_vectors": int(df.duplicated(FEATURES).sum()),
        },
        "random_80_20": {
            "train": int(random_counts["train"]),
            "test": int(random_counts["test"]),
            "all_factor_levels_shared_between_train_and_test": random_overlap,
            "interpretation": "Interpolation within a deterministic full-factor grid; not unseen-geometry or unseen-Re evidence.",
        },
        "logo": {
            "folds": 6,
            "test_per_fold": 768,
            "each_case_tested_once": True,
            "group_unit": "geometry_id = one (a_mm, Lw_mm) pair, including all three Hp_mm levels",
        },
        "withheld_re": {
            "folds": 4,
            "test_per_fold": 1152,
            "each_case_tested_once": True,
            "held_out_levels": sorted(int(x) for x in df.Re.unique()),
        },
        "metric_verification": {
            "archived_predictions": "Exact agreement with the published CSV tables.",
            "fixed_random_RF_rerun": "Recreated with the documented hyperparameters; metric differences are below 1e-3.",
            "rerun_minus_published": rerun_deltas,
        },
    }
    (OUT / "audit_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
