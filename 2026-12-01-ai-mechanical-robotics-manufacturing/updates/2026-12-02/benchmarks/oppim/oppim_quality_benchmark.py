"""Predict quality from six pre-injection settings; outputs use only held-out labels for evaluation."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, recall_score
from sklearn.model_selection import StratifiedGroupKFold

FEATURES = [
    "injection_temperature_c", "injection_time_s", "injection_pressure_bar",
    "holding_pressure_bar", "back_pressure_bar", "holding_time_s",
]
CLASSES = ["G", "Y", "R"]
SEED = 20261201


def predict(train, test, x, y):
    forest = RandomForestClassifier(
        n_estimators=300, min_samples_leaf=2, class_weight="balanced_subsample",
        random_state=SEED, n_jobs=2,
    )
    forest.fit(x[train], y[train])
    majority = Counter(y[train]).most_common(1)[0][0]
    return forest.predict(x[test]), np.full(len(test), majority)


def scores(y, pred):
    return {
        "accuracy": float(accuracy_score(y, pred)),
        "macro_f1": float(f1_score(y, pred, labels=CLASSES, average="macro", zero_division=0)),
        "class_recall": dict(zip(CLASSES, map(float, recall_score(
            y, pred, labels=CLASSES, average=None, zero_division=0)))),
        "confusion_matrix_true_rows_predicted_columns_GYR": confusion_matrix(
            y, pred, labels=CLASSES).tolist(),
    }


def counts(y):
    return {label: int(np.count_nonzero(y == label)) for label in CLASSES}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path(__file__).with_name("oppim_injection_batches.csv"))
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    with args.input.open(encoding="utf-8-sig", newline="") as stream:
        rows = sorted(csv.DictReader(stream), key=lambda r: int(r["batch_id"]))
    ids = np.array([int(row["batch_id"]) for row in rows])
    x = np.array([[float(row[column]) for column in FEATURES] for row in rows])
    y = np.array([row["viability_code"] for row in rows])
    if len(np.unique(ids)) != len(ids) or not np.isfinite(x).all() or set(y) != set(CLASSES):
        raise ValueError("Unexpected duplicate batch, nonfinite setting, or quality label.")
    _, groups = np.unique(x, axis=0, return_inverse=True)
    splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
    folds = np.zeros(len(rows), dtype=int)
    forest_oof = np.full(len(rows), "", dtype="U1")
    baseline_oof = np.full(len(rows), "", dtype="U1")
    fold_metrics = []
    for fold, (train, test) in enumerate(splitter.split(x, y, groups=groups), start=1):
        if np.intersect1d(groups[train], groups[test]).size or np.any(folds[test]):
            raise ValueError("Overlap between held-out and training recipes or repeated test assignment.")
        forest_oof[test], baseline_oof[test] = predict(train, test, x, y)
        folds[test] = fold
        fold_metrics.append({
            "fold": fold, "train_rows": len(train), "test_rows": len(test),
            "test_labels": counts(y[test]), "train_majority": str(baseline_oof[test][0]),
            "forest": scores(y[test], forest_oof[test]), "majority": scores(y[test], baseline_oof[test]),
        })
    if np.any(folds == 0):
        raise ValueError("Missing out-of-fold predictions.")
    # The authors specify ID 1–768 as the factorial design and 769–1000 as maximin additions.
    # Fit on factorial recipes only. Remove any duplicate recipe from the second block before evaluation.
    first = np.flatnonzero(ids <= 768)
    last = np.flatnonzero((ids > 768) & ~np.isin(groups, groups[first]))
    block_pred, block_baseline = predict(first, last, x, y)
    result = {
        "input_sha256": hashlib.sha256(args.input.read_bytes()).hexdigest(),
        "sklearn": sklearn.__version__, "numpy": np.__version__, "seed": SEED,
        "predictors": FEATURES, "class_order": CLASSES, "rows": len(rows),
        "unique_exact_recipes": int(np.unique(groups).size), "label_counts": counts(y),
        "pooled_oof": {"forest": scores(y, forest_oof), "majority": scores(y, baseline_oof)},
        "folds": fold_metrics,
        "factorial_train_maximin_test": {
            "train_rows": len(first), "test_rows": len(last), "train_labels": counts(y[first]),
            "test_labels": counts(y[last]), "forest": scores(y[last], block_pred),
            "majority": scores(y[last], block_baseline),
        },
    }
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "oppim_out_of_fold.csv").open("w", encoding="utf-8", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(["batch_id", "design_block", "fold", "true_label", "forest_prediction", "fold_majority_prediction"])
        for i, batch_id in enumerate(ids):
            block = "factorial" if batch_id <= 768 else "maximin"
            out.writerow([batch_id, block, folds[i], y[i], forest_oof[i], baseline_oof[i]])
    with (args.out / "oppim_validation.json").open("w", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    main()
