#!/usr/bin/env python3
"""Audit Zenodo v2 and run fixed, leakage-aware bandgap classifiers."""

from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
FILES = {
    "grid": RAW / "grid_12005_labels.csv",
    "offgrid_concentrated": RAW / "offgrid_1100_labels.csv",
    "offgrid_independent": RAW / "offgrid_independent_1000_labels.csv",
}
FEATURES = ["R", "E1", "E2", "Rho1", "Rho2"]
COUNT_COLS = ["Small_Bandgap", "Medium_Bandgap", "Large_Bandgap"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def model(name: str):
    if name == "logistic":
        return make_pipeline(
            StandardScaler(),
            LogisticRegression(C=1.0, class_weight="balanced", max_iter=5000, random_state=42),
        )
    if name == "random_forest":
        return RandomForestClassifier(
            n_estimators=500,
            min_samples_leaf=2,
            class_weight="balanced_subsample",
            random_state=42,
            # Keep tree construction and probability aggregation byte-for-byte
            # reproducible across reruns; parallel reduction can perturb the
            # last floating-point digits written to predictions.csv.gz.
            n_jobs=1,
        )
    raise ValueError(name)


def score(protocol: str, model_name: str, y: np.ndarray, probability: np.ndarray) -> dict:
    predicted = (probability >= 0.5).astype(int)
    return {
        "protocol": protocol,
        "model": model_name,
        "n": len(y),
        "positive_n": int(y.sum()),
        "positive_prevalence": float(y.mean()),
        "f1": float(f1_score(y, predicted, zero_division=0)),
        "balanced_accuracy": float(balanced_accuracy_score(y, predicted)),
        "roc_auc": float(roc_auc_score(y, probability)),
    }


def main() -> None:
    frames = {name: pd.read_csv(path) for name, path in FILES.items()}
    audit = {"files": {}, "cross_dataset_parameter_overlap": {}}
    for name, frame in frames.items():
        expected_count = frame[COUNT_COLS].sum(axis=1)
        assert np.array_equal(expected_count.to_numpy(), frame["Bandgap_count"].to_numpy())
        assert np.array_equal((expected_count > 0).astype(int).to_numpy(), frame["Bandgap"].to_numpy())
        duplicate_parameters = int(frame.duplicated(FEATURES).sum())
        assert duplicate_parameters == 0
        audit["files"][name] = {
            "path": FILES[name].name,
            "bytes": FILES[name].stat().st_size,
            "sha256": sha256(FILES[name]),
            "rows": len(frame),
            "columns": len(frame.columns),
            "positive_rows": int(frame["Bandgap"].sum()),
            "total_gaps": int(frame["Bandgap_count"].sum()),
            "duplicate_parameter_rows": duplicate_parameters,
        }

    parameter_sets = {
        name: set(map(tuple, frame[FEATURES].to_numpy())) for name, frame in frames.items()
    }
    names = list(frames)
    for i, left in enumerate(names):
        for right in names[i + 1 :]:
            overlap = len(parameter_sets[left] & parameter_sets[right])
            audit["cross_dataset_parameter_overlap"][f"{left}__{right}"] = overlap
            assert overlap == 0

    grid = frames["grid"]
    X = grid[FEATURES].to_numpy(float)
    y = grid["Bandgap"].to_numpy(int)
    splitter = StratifiedShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_idx, test_idx = next(splitter.split(X, y))

    results: list[dict] = []
    predictions: list[dict] = []
    for model_name in ["logistic", "random_forest"]:
        estimator = model(model_name)
        estimator.fit(X[train_idx], y[train_idx])
        probability = estimator.predict_proba(X[test_idx])[:, 1]
        results.append(score("grid_stratified_80_20", model_name, y[test_idx], probability))
        predictions.extend(
            {"protocol": "grid_stratified_80_20", "model": model_name,
             "row_index": int(index), "y": int(target), "p": float(prob)}
            for index, target, prob in zip(test_idx, y[test_idx], probability)
        )

        full = model(model_name)
        full.fit(X, y)
        for dataset_name in ["offgrid_concentrated", "offgrid_independent"]:
            frame = frames[dataset_name]
            target = frame["Bandgap"].to_numpy(int)
            probability = full.predict_proba(frame[FEATURES].to_numpy(float))[:, 1]
            results.append(score(f"grid_full_to_{dataset_name}", model_name, target, probability))
            predictions.extend(
                {"protocol": f"grid_full_to_{dataset_name}", "model": model_name,
                 "row_index": int(index), "y": int(actual), "p": float(prob)}
                for index, actual, prob in zip(frame.index, target, probability)
            )

        # Leave one of the five factorial-grid radius levels out. No validation or tuning.
        oof_probability = np.full(len(grid), np.nan)
        for radius in sorted(grid["R"].unique()):
            held = grid["R"].to_numpy() == radius
            fold = model(model_name)
            fold.fit(X[~held], y[~held])
            oof_probability[held] = fold.predict_proba(X[held])[:, 1]
        assert np.isfinite(oof_probability).all()
        results.append(score("grid_leave_one_radius_out_oof", model_name, y, oof_probability))
        predictions.extend(
            {"protocol": "grid_leave_one_radius_out_oof", "model": model_name,
             "row_index": int(index), "y": int(actual), "p": float(prob)}
            for index, actual, prob in zip(grid.index, y, oof_probability)
        )

    with (ROOT / "model_results.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(results[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
    with (ROOT / "predictions.csv.gz").open("wb") as raw_stream:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw_stream, mtime=0) as compressed:
            with io.TextIOWrapper(compressed, encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(predictions[0]), lineterminator="\n")
                writer.writeheader()
                writer.writerows(predictions)
    audit["experiment"] = {
        "features": FEATURES,
        "target": "Bandgap",
        "random_seed": 42,
        "random_split_train_n": len(train_idx),
        "random_split_test_n": len(test_idx),
        "model_results": results,
    }
    (ROOT / "audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
