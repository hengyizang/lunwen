#!/usr/bin/env python3
"""Audit the 22MnB5 hardness workbook and compare leaky vs grouped validation."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, KFold
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parent
RAW = next((ROOT / "raw").rglob("*.xlsx"))
FEATURES = ["austenitization_temperature_c", "dwell_time_min", "deformation_temperature_c", "cooling_rate_c_per_s"]
TARGET = "hardness_hv"


def sha256(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def model(kind: str):
    if kind == "extra_trees":
        return ExtraTreesRegressor(n_estimators=500, random_state=42, n_jobs=-1)
    if kind == "one_nearest_neighbor":
        return make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=1))
    raise ValueError(kind)


def evaluate(frame: pd.DataFrame, split_name: str, folds) -> tuple[list[dict], list[dict]]:
    predictions: list[dict] = []
    summaries: list[dict] = []
    X = frame[FEATURES].to_numpy(float)
    y = frame[TARGET].to_numpy(float)
    for kind in ["extra_trees", "one_nearest_neighbor"]:
        pred = np.empty(len(frame), dtype=float)
        exact_overlap = np.zeros(len(frame), dtype=bool)
        fold_id = np.empty(len(frame), dtype=int)
        for fold, (train, test) in enumerate(folds):
            fitted = model(kind).fit(X[train], y[train])
            pred[test] = fitted.predict(X[test])
            fold_id[test] = fold
            train_keys = {tuple(row) for row in X[train]}
            exact_overlap[test] = [tuple(row) in train_keys for row in X[test]]
        summaries.append(
            {
                "split": split_name,
                "model": kind,
                "rows": len(frame),
                "folds": int(fold_id.max() + 1),
                "exact_feature_overlap_test_rows": int(exact_overlap.sum()),
                "exact_feature_overlap_fraction": float(exact_overlap.mean()),
                "mae_hv": float(mean_absolute_error(y, pred)),
                "rmse_hv": float(mean_squared_error(y, pred) ** 0.5),
                "r2": float(r2_score(y, pred)),
            }
        )
        for i in range(len(frame)):
            predictions.append(
                {
                    "split": split_name,
                    "model": kind,
                    "row": int(i),
                    "fold": int(fold_id[i]),
                    "exact_feature_match_in_train": bool(exact_overlap[i]),
                    "actual_hv": float(y[i]),
                    "predicted_hv": float(pred[i]),
                }
            )
    return summaries, predictions


raw = pd.read_excel(RAW).iloc[:, :5]
raw.columns = FEATURES + [TARGET]
assert raw.shape == (88, 5)
assert raw.notna().all().all()

unique = raw.drop_duplicates().reset_index(drop=True)
assert len(unique) == 40
assert len(raw.drop_duplicates(subset=FEATURES)) == 40
assert raw.iloc[:44].reset_index(drop=True).equals(raw.iloc[44:].reset_index(drop=True))

counts = raw.value_counts(sort=True).rename("copies").reset_index()
all_rows = raw.copy()
all_rows.insert(0, "source_row_1based", np.arange(2, len(raw) + 2))
all_rows.to_csv(ROOT / "all_rows.csv", index=False)
unique.to_csv(ROOT / "unique_rows.csv", index=False)
counts.to_csv(ROOT / "duplicate_groups.csv", index=False)

row_kfold = list(KFold(n_splits=5, shuffle=True, random_state=42).split(raw))
groups = pd.factorize(pd.MultiIndex.from_frame(raw[FEATURES]))[0]
group_kfold = list(GroupKFold(n_splits=5).split(raw, groups=groups))
unique_kfold = list(KFold(n_splits=5, shuffle=True, random_state=42).split(unique))

summaries, predictions = evaluate(raw, "random_row_5fold", row_kfold)
s2, p2 = evaluate(raw, "exact_feature_group_5fold", group_kfold)
summaries += s2
predictions += p2
s3, p3 = evaluate(unique, "unique_rows_random_5fold", unique_kfold)
summaries += s3
predictions += p3

pd.DataFrame(summaries).to_csv(ROOT / "model_results.csv", index=False)
pd.DataFrame(predictions).to_csv(ROOT / "predictions.csv", index=False)

audit = {
    "official_workbook": RAW.relative_to(ROOT).as_posix(),
    "official_workbook_bytes": RAW.stat().st_size,
    "official_workbook_sha256": sha256(RAW),
    "sheet_count": 1,
    "rows_in_workbook": len(raw),
    "unique_complete_rows": len(unique),
    "unique_feature_vectors": int(raw[FEATURES].drop_duplicates().shape[0]),
    "first_44_rows_equal_last_44_rows": True,
    "description_claims": {
        "initial_records": 23,
        "expanded_records": 93,
        "expanded_unique_parameter_combinations": 89,
        "python_code_and_hyperparameters": True,
    },
    "files_actually_present": [RAW.name],
    "code_or_hyperparameter_file_present": False,
    "provenance_or_original_augmented_flag_present": False,
    "validation_warning": "Random row folds split exact duplicates. Group by the complete feature vector at minimum; source-study grouping cannot be performed because no source labels are deposited.",
    "model_results": summaries,
}
(ROOT / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

manifest_rows = []
for path in sorted(p for p in ROOT.rglob("*") if p.is_file() and p.name not in {"SHA256SUMS", "page.html"}):
    manifest_rows.append(f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}\n")
(ROOT / "SHA256SUMS").write_text("".join(manifest_rows), encoding="utf-8")

