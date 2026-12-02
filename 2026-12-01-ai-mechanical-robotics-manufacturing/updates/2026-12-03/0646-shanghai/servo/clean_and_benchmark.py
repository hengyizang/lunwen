#!/usr/bin/env python3
"""Audit Mendeley v13 servo-motor files and run grouped ML baselines."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import xlrd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score, matthews_corrcoef
from sklearn.model_selection import LeaveOneGroupOut, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


SHORT_TO_VARIANT = {
    "normal_no": "normal_no_reversal",
    "normal_with": "normal_with_reversal",
    "loose_no": "loose_foundation_no_reversal",
    "loose_with": "loose_foundation_with_reversal",
    "subopt_no": "suboptimal_control_no_reversal",
    "subopt_with": "suboptimal_control_with_reversal",
    "suboptrt_no": "suboptimal_control_rt_no_reversal",
    "suboptrt_with": "suboptimal_control_rt_with_reversal",
}

VARIANT_TO_CLASS = {
    "normal_no_reversal": "normal",
    "normal_with_reversal": "normal",
    "loose_foundation_no_reversal": "loose_foundation",
    "loose_foundation_with_reversal": "loose_foundation",
    "suboptimal_control_no_reversal": "suboptimal_speed_control",
    "suboptimal_control_with_reversal": "suboptimal_speed_control",
    "suboptimal_control_rt_no_reversal": "suboptimal_current_control",
    "suboptimal_control_rt_with_reversal": "suboptimal_current_control",
}

MEASURES = ("Velocity", "Acceleration", "Displacement")
STATS = ("mean", "std", "median", "min", "max", "iqr")
LABELS = sorted(set(VARIANT_TO_CLASS.values()))


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_api_inventory(api_dir: Path) -> list[dict]:
    rows = []
    sources = [api_dir / "root_files.json", api_dir / "quality_files.json"]
    sources.extend(sorted(api_dir.glob("*_spot_files.json")))
    for source in sources:
        items = json.loads(source.read_text(encoding="utf-8"))
        for item in items:
            detail = item["content_details"]
            rows.append(
                {
                    "api_source": source.name,
                    "filename": item["filename"],
                    "file_id": item["id"],
                    "bytes": int(detail["size"]),
                    "platform_sha256": detail["sha256_hash"],
                    "created_date": detail["created_date"],
                    "download_url": detail["download_url"],
                }
            )
    return rows


def local_path_for_api(source: Path, row: dict) -> Path:
    name = row["api_source"]
    if name == "root_files.json":
        return source / row["filename"]
    if name == "quality_files.json":
        return source / "quality" / row["filename"]
    short = name.removesuffix("_spot_files.json")
    return source / "spot_xls" / short / row["filename"]


def parse_xls(path: Path, short: str) -> tuple[list[dict], dict]:
    match = re.fullmatch(r"speed(\d{3})_vibration\.xls", path.name)
    if not match:
        raise ValueError(f"unexpected XLS name: {path}")
    speed = int(match.group(1))
    variant = SHORT_TO_VARIANT[short]
    target = VARIANT_TO_CLASS[variant]
    reversal = "yes" if "with_reversal" in variant else "no"
    book = xlrd.open_workbook(path, logfile=open("/dev/null", "w"))
    if book.nsheets != 1:
        raise ValueError(f"unexpected sheet count: {path}")
    sheet = book.sheet_by_index(0)
    long_rows = []
    values = defaultdict(list)
    for index in range(1, sheet.nrows):
        row = sheet.row_values(index)
        measure = str(row[3]).strip()
        if measure not in MEASURES:
            continue
        value = float(row[4])
        if not np.isfinite(value):
            raise ValueError(f"non-finite value: {path}:{index + 1}")
        values[measure].append(value)
        long_rows.append(
            {
                "condition_variant": variant,
                "target_class": target,
                "reversal": reversal,
                "speed_percent": speed,
                "source_file": f"{short}/{path.name}",
                "row_number": index + 1,
                "timestamp": str(row[2]),
                "measurement": measure.lower(),
                "value": value,
                "raw_unit": str(row[5]),
            }
        )
    if any(len(values[name]) < 2 for name in MEASURES):
        raise ValueError(f"too few spot readings: {path} {dict(map(lambda x:(x[0],len(x[1])),values.items()))}")
    feature = {
        "condition_variant": variant,
        "target_class": target,
        "reversal": reversal,
        "speed_percent": speed,
        "source_file": f"{short}/{path.name}",
        "acquisition_date": min(row["timestamp"][:10] for row in long_rows),
        "reading_rows": len(long_rows),
    }
    for measure in MEASURES:
        arr = np.asarray(values[measure], dtype=float)
        stats = {
            "mean": arr.mean(),
            "std": arr.std(ddof=1),
            "median": np.median(arr),
            "min": arr.min(),
            "max": arr.max(),
            "iqr": np.quantile(arr, 0.75) - np.quantile(arr, 0.25),
        }
        for stat, value in stats.items():
            feature[f"{measure.lower()}_{stat}"] = float(value)
        feature[f"{measure.lower()}_n"] = len(arr)
    return long_rows, feature


def models(feature_names: list[str]) -> dict[str, Pipeline]:
    scaled = ColumnTransformer(
        [("numeric", Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), feature_names)],
        remainder="drop",
    )
    unscaled = ColumnTransformer(
        [("numeric", SimpleImputer(strategy="median"), feature_names)],
        remainder="drop",
    )
    return {
        "LogisticRegression": Pipeline(
            [("prep", scaled), ("model", LogisticRegression(max_iter=5000, class_weight="balanced", random_state=42))]
        ),
        "RBF-SVM": Pipeline([( "prep", scaled), ("model", SVC(C=1.0, kernel="rbf", class_weight="balanced"))]),
        "RandomForest": Pipeline(
            [("prep", unscaled), ("model", RandomForestClassifier(n_estimators=500, min_samples_leaf=2, class_weight="balanced", random_state=42, n_jobs=-1))]
        ),
        "ExtraTrees": Pipeline(
            [("prep", unscaled), ("model", ExtraTreesClassifier(n_estimators=500, min_samples_leaf=2, class_weight="balanced", random_state=42, n_jobs=-1))]
        ),
    }


def evaluate(features: pd.DataFrame, out: Path) -> None:
    feature_names = [f"{m.lower()}_{s}" for m in MEASURES for s in STATS]
    protocols = {
        "stratified_random_5fold": (StratifiedKFold(n_splits=5, shuffle=True, random_state=42), None),
        "leave_one_speed_out": (LeaveOneGroupOut(), features["speed_percent"].to_numpy()),
        "leave_one_session_out": (LeaveOneGroupOut(), features["condition_variant"].to_numpy()),
    }
    X = features[feature_names]
    y = features["target_class"].to_numpy()
    prediction_rows = []
    fold_rows = []
    result_rows = []
    for protocol, (splitter, groups) in protocols.items():
        split_iter = splitter.split(X, y, groups)
        for model_name, estimator in models(feature_names).items():
            predictions = np.empty(len(features), dtype=object)
            fold_count = 0
            for fold, (train_idx, test_idx) in enumerate(split_iter if model_name == "LogisticRegression" else splitter.split(X, y, groups), 1):
                fold_count += 1
                estimator.fit(X.iloc[train_idx], y[train_idx])
                pred = estimator.predict(X.iloc[test_idx])
                predictions[test_idx] = pred
                held_out = "mixed"
                if groups is not None:
                    held_out = "|".join(map(str, sorted(set(groups[test_idx]))))
                fold_rows.append(
                    {
                        "protocol": protocol,
                        "model": model_name,
                        "fold": fold,
                        "held_out_group": held_out,
                        "train_rows": len(train_idx),
                        "test_rows": len(test_idx),
                        "test_classes": "|".join(sorted(set(y[test_idx]))),
                        "accuracy": accuracy_score(y[test_idx], pred),
                        "balanced_accuracy": balanced_accuracy_score(y[test_idx], pred),
                        "macro_f1_all_four_classes": f1_score(y[test_idx], pred, labels=LABELS, average="macro", zero_division=0),
                    }
                )
                for idx, value in zip(test_idx, pred):
                    prediction_rows.append(
                        {
                            "protocol": protocol,
                            "model": model_name,
                            "fold": fold,
                            "row_id": int(idx),
                            "source_file": features.iloc[idx]["source_file"],
                            "speed_percent": int(features.iloc[idx]["speed_percent"]),
                            "condition_variant": features.iloc[idx]["condition_variant"],
                            "true_class": y[idx],
                            "predicted_class": value,
                        }
                    )
            result_rows.append(
                {
                    "protocol": protocol,
                    "model": model_name,
                    "rows": len(features),
                    "folds": fold_count,
                    "accuracy": accuracy_score(y, predictions),
                    "balanced_accuracy": balanced_accuracy_score(y, predictions),
                    "macro_f1": f1_score(y, predictions, labels=LABELS, average="macro", zero_division=0),
                    "matthews_corrcoef": matthews_corrcoef(y, predictions),
                    "feature_set": "18 spot statistics; excludes speed, reversal, date, path and labels",
                    "seed": 42,
                }
            )
    pd.DataFrame(result_rows).sort_values(["protocol", "macro_f1"], ascending=[True, False]).to_csv(out / "model_results.csv", index=False)
    pd.DataFrame(fold_rows).to_csv(out / "fold_results.csv", index=False)
    pd.DataFrame(prediction_rows).to_csv(out / "predictions.csv", index=False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    source, out = args.source, args.out
    cleaned, baseline = out / "cleaned", out / "baseline"
    cleaned.mkdir(parents=True, exist_ok=True)
    baseline.mkdir(parents=True, exist_ok=True)

    inventory = read_api_inventory(source / "api")
    for row in inventory:
        path = local_path_for_api(source, row)
        if not path.is_file():
            raise FileNotFoundError(path)
        row["local_path"] = str(path.relative_to(source))
        row["local_bytes"] = path.stat().st_size
        row["local_sha256"] = digest(path)
        row["size_match"] = row["bytes"] == row["local_bytes"]
        row["sha256_match"] = row["platform_sha256"] == row["local_sha256"]
        if not row["size_match"] or not row["sha256_match"]:
            raise ValueError(f"inventory mismatch: {row}")
    with (cleaned / "official_file_inventory.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(inventory[0]))
        writer.writeheader()
        writer.writerows(inventory)

    long_rows, feature_rows = [], []
    for short_dir in sorted((source / "spot_xls").iterdir()):
        for path in sorted(short_dir.glob("*.xls")):
            long_part, feature = parse_xls(path, short_dir.name)
            long_rows.extend(long_part)
            feature_rows.append(feature)
    if len(feature_rows) != 91:
        raise ValueError(f"expected 91 spot files, got {len(feature_rows)}")
    pd.DataFrame(long_rows).to_csv(cleaned / "spot_measurements_long.csv", index=False)
    features = pd.DataFrame(feature_rows).sort_values(["condition_variant", "speed_percent"]).reset_index(drop=True)
    features.to_csv(cleaned / "operating_point_features.csv", index=False)

    metadata = pd.read_csv(source / "metadata.csv")
    measurement_metadata = metadata[metadata["condition"].notna()].copy()
    spot_meta = metadata[metadata["sensor"] == "vibration"].copy()
    expected_paths = {
        f"data/{row.condition_variant}/vibration/speed{int(row.speed_percent):03d}_vibration.xls"
        for row in features.itertuples()
    }
    published_paths = set(spot_meta["new_path"].dropna())
    if expected_paths != published_paths:
        raise ValueError(f"metadata/XLS path mismatch: local-only={expected_paths-published_paths}; metadata-only={published_paths-expected_paths}")

    evaluate(features, baseline)
    audit = {
        "dataset": "Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor",
        "dataset_version": 13,
        "dataset_doi": "10.17632/g28trvywnx.13",
        "dataset_publish_date": "2026-10-12",
        "machine_units": 1,
        "condition_speed_operating_points_claimed": 98,
        "measurement_files_in_metadata": len(measurement_metadata),
        "measurement_files_total_bytes": int(measurement_metadata["file_size_bytes"].fillna(0).sum()),
        "spot_xls_files": len(feature_rows),
        "spot_reading_rows": len(long_rows),
        "spot_files_by_target": dict(Counter(row["target_class"] for row in feature_rows)),
        "spot_files_by_variant": dict(Counter(row["condition_variant"] for row in feature_rows)),
        "speeds_present": sorted({int(row["speed_percent"]) for row in feature_rows}),
        "api_files_downloaded": len(inventory),
        "api_files_downloaded_bytes": sum(row["local_bytes"] for row in inventory),
        "all_platform_hashes_match": all(row["sha256_match"] for row in inventory),
        "independent_unit": "one condition × speed operating point; each modality was recorded once and sequentially, not synchronized",
        "split_note": "Random folds mix speed groups. Leave-one-speed-out holds each speed out completely. Leave-one-session-out holds one condition×reversal acquisition series out while retaining the paired reversal series of the same target class.",
        "external_validity_note": "One unloaded motor, one laboratory, one acquisition period; no across-motor or across-day independent replication.",
    }
    (cleaned / "audit.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
