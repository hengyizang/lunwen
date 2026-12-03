"""Matched speed and reversal transfer on D67's v13 spot-measurement table."""
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "operating_point_features.csv"
EXPECTED_SHA = "083a012c59e41d735b8bcc9d963ffce02324c64ee3b48f2f963784b760aab9dc"
FEATURES = [
    f"{sensor}_{stat}" for sensor in ("velocity", "acceleration", "displacement")
    for stat in ("mean", "std", "median", "min", "max", "iqr")
]


def fit_predict(train, test, model):
    if model == "rbf_svm":
        clf = make_pipeline(StandardScaler(), SVC(C=1, gamma="scale"))
        return clf.fit(train[FEATURES], train.target_class).predict(test[FEATURES])
    scaler = StandardScaler().fit(train[FEATURES])
    normalized = scaler.transform(train[FEATURES])
    labels = sorted(train.target_class.unique())
    centers = np.stack([normalized[train.target_class == label].mean(axis=0) for label in labels])
    delta = scaler.transform(test[FEATURES])[:, None, :] - centers[None, :, :]
    return np.asarray(labels)[(delta**2).sum(axis=2).argmin(axis=1)]


def main():
    assert hashlib.sha256(DATA.read_bytes()).hexdigest() == EXPECTED_SHA
    data = pd.read_csv(DATA)
    group_keys = ["reversal", "target_class", "speed_percent"]
    assert len(data) == 91 and not data.duplicated(group_keys).any()
    speed_sets = data.groupby(group_keys[:2]).speed_percent.apply(set)
    common = sorted(set.intersection(*speed_sets))
    matched = data[data.speed_percent.isin(common)].copy()
    assert len(speed_sets) == 8 and len(matched) == 56
    predictions, fold_rows = [], []
    for (direction, speed), test in matched.groupby(["reversal", "speed_percent"]):
        for protocol in ("within_mode", "cross_mode"):
            same_mode = matched.reversal == direction
            train = matched[(same_mode if protocol == "within_mode" else ~same_mode)
                            & (matched.speed_percent != speed)]
            assert set(train.target_class.value_counts()) == {6}
            assert len(train) == 24 and len(test) == 4 and test.target_class.nunique() == 4
            for source in train.source_file:
                fold_rows.append((direction, speed, protocol, "train", source))
            for source in test.source_file:
                fold_rows.append((direction, speed, protocol, "test", source))
            for model in ("rbf_svm", "nearest_centroid"):
                guesses = fit_predict(train, test, model)
                for row, guess in zip(test.itertuples(), guesses):
                    predictions.append((protocol, model, direction, speed, row.source_file, row.target_class, guess))
    pd.DataFrame(fold_rows, columns=["test_mode", "test_speed_percent", "protocol", "role", "source_file"]).to_csv(
        ROOT / "fold_manifest.csv", index=False)
    pred = pd.DataFrame(predictions, columns=["protocol", "model", "test_mode", "test_speed_percent",
                                               "source_file", "true_class", "predicted_class"])
    pred.to_csv(ROOT / "predictions.csv", index=False)
    metrics = []
    for (protocol, model), group in pred.groupby(["protocol", "model"]):
        for direction, subset in [("both", group), *group.groupby("test_mode")]:
            metrics.append((protocol, model, direction, len(subset), (subset.true_class == subset.predicted_class).sum(),
                            accuracy_score(subset.true_class, subset.predicted_class),
                            f1_score(subset.true_class, subset.predicted_class, average="macro", zero_division=0)))
    pd.DataFrame(metrics, columns=["protocol", "model", "test_mode", "n", "correct", "accuracy", "macro_f1"]).to_csv(
        ROOT / "metrics.csv", index=False, float_format="%.8f")
    counts = pred.groupby(["protocol", "model", "true_class", "predicted_class"]).size().rename("n")
    counts.to_csv(ROOT / "confusion_counts.csv")
    paired = pred.assign(correct=pred.true_class == pred.predicted_class).pivot(
        index=["model", "source_file", "true_class"], columns="protocol", values="correct").reset_index()
    assert len(paired) == 112 and not paired.isna().any().any()
    paired.groupby(["model", "within_mode", "cross_mode"]).size().rename("n").to_csv(ROOT / "paired_correctness.csv")


if __name__ == "__main__":
    main()
