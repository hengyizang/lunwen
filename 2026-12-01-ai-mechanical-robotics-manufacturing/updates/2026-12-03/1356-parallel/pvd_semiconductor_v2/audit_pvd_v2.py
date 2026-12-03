#!/usr/bin/env python3
"""Audit and fixed-baseline evaluation for Zenodo record 23442538 (AlCu v2)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupShuffleSplit, train_test_split


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw" / "apc_spc_AlCu_inputs_outputs.csv"
DERIVED = ROOT / "derived"
RANDOM_STATE = 20261203


def checksum(path: Path, name: str) -> str:
    h = hashlib.new(name)
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def evaluate(data: pd.DataFrame, features: list[str], targets: list[str], train: np.ndarray, test: np.ndarray) -> dict:
    imputer = SimpleImputer(strategy="median")
    x_train = imputer.fit_transform(data.iloc[train][features])
    x_test = imputer.transform(data.iloc[test][features])
    y_train = data.iloc[train][targets].to_numpy()
    y_test = data.iloc[test][targets].to_numpy()
    model = ExtraTreesRegressor(
        n_estimators=200,
        min_samples_leaf=2,
        max_features=0.7,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    model.fit(x_train, y_train)
    pred = model.predict(x_test)
    return {
        "train_rows": int(len(train)),
        "test_rows": int(len(test)),
        "mae_arbitrary_units": float(mean_absolute_error(y_test, pred)),
        "rmse_arbitrary_units": float(np.sqrt(mean_squared_error(y_test, pred))),
        "r2_uniform_average": float(r2_score(y_test, pred, multioutput="uniform_average")),
        "train_test_lot_overlap": int(len(set(data.iloc[train]["lot"]) & set(data.iloc[test]["lot"]))),
        "train_test_equipment_overlap": int(len(set(data.iloc[train]["equipment"]) & set(data.iloc[test]["equipment"]))),
        "test_time_min": str(data.iloc[test]["runstart_parsed"].min()),
        "test_time_max": str(data.iloc[test]["runstart_parsed"].max()),
    }


def main() -> None:
    DERIVED.mkdir(exist_ok=True)
    data = pd.read_csv(RAW, sep=";", skiprows=1)
    data["runstart_parsed"] = pd.to_datetime(data["runstart"], errors="raise")

    # The deposit places 110 process aggregates between the ten metadata columns
    # and the first post-process metrology column.
    features = list(data.columns[10:120])
    targets = [f"RAW_VALUE_t_{i}" for i in range(1, 18)]
    assert len(features) == 110 and all(c in data for c in targets)
    assert all(pd.api.types.is_numeric_dtype(data[c]) for c in features + targets)

    row_index = np.arange(len(data))
    random_train, random_test = train_test_split(
        row_index, test_size=0.2, random_state=RANDOM_STATE
    )
    ordered = data.sort_values("runstart_parsed").index.to_numpy()
    cut = int(0.8 * len(ordered))
    time_train, time_test = ordered[:cut], ordered[cut:]
    group_split = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RANDOM_STATE)
    lot_train, lot_test = next(group_split.split(row_index, groups=data["lot"]))

    # Resistivity is a post-process derived output. It must never be used as a
    # predictor for thickness; quantify the exact relationship as a leakage warning.
    product_diff = []
    for i in range(1, 18):
        product_diff.append(
            np.max(
                np.abs(
                    data[f"RAW_VALUE_{i}"].to_numpy()
                    - data[f"RAW_VALUE_t_{i}"].to_numpy() * data[f"RAW_VALUE_r_{i}"].to_numpy()
                )
            )
        )

    representative = []
    for _, group in data.sort_values("runstart_parsed").groupby("equipment"):
        chosen = np.linspace(0, len(group) - 1, min(10, len(group)), dtype=int)
        representative.append(group.iloc[chosen].drop(columns="runstart_parsed"))
    representative_frame = pd.concat(representative).sort_values(["equipment", "runstart"])
    representative_path = DERIVED / "alcu_v2_equipment_time_160.csv"
    representative_frame.to_csv(representative_path, index=False)

    duplicate_feature_rows = int(data.duplicated(features, keep=False).sum())
    duplicate_full_rows = int(data.drop(columns="runstart_parsed").duplicated(keep=False).sum())
    result = {
        "source": {
            "record": "https://zenodo.org/records/23442538",
            "doi": "10.5281/zenodo.23442538",
            "bytes": RAW.stat().st_size,
            "md5": checksum(RAW, "md5"),
            "sha256": checksum(RAW, "sha256"),
            "license": "CC BY 4.0",
        },
        "table": {
            "rows": int(len(data)),
            "columns": int(len(data.columns) - 1),
            "process_features": len(features),
            "thickness_targets": len(targets),
            "lots": int(data["lot"].nunique()),
            "equipment_ids": int(data["equipment"].nunique()),
            "machine_ids": int(data["machine"].nunique()),
            "time_min": str(data["runstart_parsed"].min()),
            "time_max": str(data["runstart_parsed"].max()),
            "duplicate_complete_rows": duplicate_full_rows,
            "rows_in_duplicate_process_feature_vectors": duplicate_feature_rows,
            "process_missing_cells": int(data[features].isna().sum().sum()),
            "max_abs_resistivity_minus_thickness_times_resistance": float(max(product_diff)),
        },
        "fixed_extra_trees_baseline": {
            "model": "ExtraTreesRegressor(200 trees, min_samples_leaf=2, max_features=0.7, random_state=20261203)",
            "inputs": "110 process aggregates only; no metadata or post-process outputs",
            "targets": "17 RAW_VALUE_t_* thickness outputs",
            "random_80_20": evaluate(data, features, targets, random_train, random_test),
            "chronological_80_20": evaluate(data, features, targets, time_train, time_test),
            "lot_group_80_20": evaluate(data, features, targets, lot_train, lot_test),
        },
        "representative_subset": {
            "path": str(representative_path.relative_to(ROOT)),
            "rows": int(len(representative_frame)),
            "selection": "ten deterministic time-spread rows per each of 16 equipment IDs",
            "bytes": representative_path.stat().st_size,
            "sha256": checksum(representative_path, "sha256"),
            "license": "CC BY 4.0; attribution to Mevic, Laber and Krivic, DOI 10.5281/zenodo.23442538",
        },
    }
    (DERIVED / "audit_summary.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
