#!/usr/bin/env python3
"""Reproduce fixed-split and grouped 7-class baselines on the released feature tables."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


ROOT = Path(__file__).resolve().parent
META_COLUMNS = [
    "SampleID",
    "DatasetSplit",
    "FaultType",
    "ReferenceSpeed",
    "WindSpeed",
    "RoadSlope",
]


def model(name: str):
    if name == "RF500":
        return RandomForestClassifier(
            n_estimators=500, random_state=42, n_jobs=-1, class_weight="balanced"
        )
    return make_pipeline(
        StandardScaler(), SVC(C=10, kernel="rbf", class_weight="balanced")
    )


def metric_row(features, model_name, protocol, fold, y_true, y_pred, n_train):
    return {
        "task": "7class",
        "features": features,
        "model": model_name,
        "protocol": protocol,
        "fold": fold,
        "n_train": n_train,
        "n_test": len(y_true),
        "accuracy": accuracy_score(y_true, y_pred),
        "balanced_accuracy": balanced_accuracy_score(y_true, y_pred),
        "macro_f1": f1_score(y_true, y_pred, average="macro"),
    }


def main() -> None:
    metadata = pd.read_csv(ROOT / "Dataset_Metadata.csv")
    battery = pd.read_csv(ROOT / "Battery_Current_Features.csv")
    motor = pd.read_csv(ROOT / "Motor_PhaseA_Features.csv")
    battery_cols = [c for c in battery if c not in META_COLUMNS]
    motor_cols = [c for c in motor if c not in META_COLUMNS]
    tables = {
        "battery34": battery[battery_cols],
        "motor34": motor[motor_cols],
        "both68": pd.concat(
            [battery[battery_cols].add_prefix("battery_"), motor[motor_cols].add_prefix("motor_")],
            axis=1,
        ),
    }
    labels = metadata["FaultClass"]
    fixed_train = metadata["DatasetSplit"].eq("Train")
    groups = metadata[["ReferenceSpeed", "WindSpeed", "RoadSlope"]].astype(str).agg("|".join, axis=1)
    grouped = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    results = []
    for feature_name, features in tables.items():
        for model_name in ("RF500", "RBF-SVC"):
            estimator = model(model_name)
            estimator.fit(features[fixed_train], labels[fixed_train])
            prediction = estimator.predict(features[~fixed_train])
            results.append(
                metric_row(
                    feature_name,
                    model_name,
                    "fixed",
                    -1,
                    labels[~fixed_train],
                    prediction,
                    int(fixed_train.sum()),
                )
            )
            for fold, (train, test) in enumerate(grouped.split(features, labels, groups)):
                estimator = model(model_name)
                estimator.fit(features.iloc[train], labels.iloc[train])
                prediction = estimator.predict(features.iloc[test])
                results.append(
                    metric_row(
                        feature_name,
                        model_name,
                        "group5",
                        fold,
                        labels.iloc[test],
                        prediction,
                        len(train),
                    )
                )
    pd.DataFrame(results).to_csv(ROOT / "baseline_results_7class.csv", index=False)


if __name__ == "__main__":
    main()

