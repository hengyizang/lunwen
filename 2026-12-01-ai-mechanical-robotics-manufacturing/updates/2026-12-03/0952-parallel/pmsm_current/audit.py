#!/usr/bin/env python3
"""Audit and independently benchmark the PMSM feature-window release."""

from __future__ import annotations

import csv
import hashlib
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from sklearn.metrics import accuracy_score, f1_score
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "raw" / "PMSM_current_sampling_fault_dataset_v1.zip"
EXTRACTED = ROOT / "extracted"
FEATURES = [
    "iu_rms", "iv_rms", "iw_rms", "iu_mean", "iv_mean",
    "iu_p2p", "iv_p2p", "iw_p2p", "smo_rb_rms", "iqerr_rms",
]
EXPECTED_ARCHIVE_SHA256 = "73e68cc119109a68557b969a6ded390ba01eb15f0519c876c1ffa691d4b688f6"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def joint_label(frame: pd.DataFrame) -> np.ndarray:
    return np.where(frame["label"].to_numpy() == 0, 0,
                    2 * frame["label"].to_numpy() - 1 + frame["sensor"].to_numpy())


def fit_protocol(name: str, groups: np.ndarray, frame: pd.DataFrame) -> tuple[list[dict], np.ndarray]:
    X = frame[FEATURES].to_numpy(dtype=np.float64)
    y = joint_label(frame)
    predictions = np.full(len(y), -1, dtype=np.int64)
    fold_rows: list[dict] = []
    for group in sorted(np.unique(groups)):
        test = groups == group
        train = ~test
        model = make_pipeline(
            StandardScaler(),
            MLPClassifier(
                hidden_layer_sizes=(32, 16),
                max_iter=400,
                random_state=42,
                early_stopping=False,
            ),
        )
        model.fit(X[train], y[train])
        predicted = model.predict(X[test])
        predictions[test] = predicted
        fold_rows.append({
            "protocol": name,
            "group": str(group),
            "train_rows": int(train.sum()),
            "test_rows": int(test.sum()),
            "accuracy": accuracy_score(y[test], predicted),
            "observed_joint_classes": int(np.unique(y[test]).size),
            "mlp_iterations": int(model[-1].n_iter_),
        })
    assert np.all(predictions >= 0)
    fold_rows.append({
        "protocol": name,
        "group": "POOLED",
        "train_rows": "varies",
        "test_rows": len(y),
        "accuracy": accuracy_score(y, predictions),
        "macro_f1": f1_score(y, predictions, average="macro"),
        "observed_joint_classes": int(np.unique(y).size),
        "mlp_iterations": "",
    })
    return fold_rows, predictions


def main() -> None:
    assert digest(ARCHIVE) == EXPECTED_ARCHIVE_SHA256
    upstream_hashes: dict[str, str] = {}
    with zipfile.ZipFile(ARCHIVE) as archive:
        assert set(archive.namelist()) == {
            "README.md", "fault_dataset.csv", "fault_dataset_manifest.csv",
            "fault_dataset_10800.csv", "SHA256SUMS.txt",
        }
        for line in archive.read("SHA256SUMS.txt").decode().splitlines():
            value, filename = line.split("  ", 1)
            upstream_hashes[filename] = value
            assert hashlib.sha256(archive.read(filename)).hexdigest() == value

    aligned = pd.read_csv(EXTRACTED / "fault_dataset.csv")
    fixed = pd.read_csv(EXTRACTED / "fault_dataset_10800.csv")
    manifest = pd.read_csv(EXTRACTED / "fault_dataset_manifest.csv")
    assert aligned.shape == (13_500, 15)
    assert fixed.shape == (10_800, 15)
    assert manifest.shape == (54, 11)
    assert not aligned.isna().any().any()
    assert not fixed.isna().any().any()

    aligned["condition_id"] = np.repeat(np.arange(54), 250)
    fixed["condition_id"] = np.repeat(np.arange(54), 200)
    for condition, row in manifest.iterrows():
        for frame, size in ((aligned, 250), (fixed, 200)):
            block = frame[frame["condition_id"] == condition]
            assert len(block) == size
            assert block["label"].nunique() == block["sensor"].nunique() == 1
            assert int(block["label"].iloc[0]) == int(row["want_label"])
            assert int(block["sensor"].iloc[0]) == int(row["want_sensor"])
    for frame in (aligned, fixed):
        frame["target_rpm"] = frame["condition_id"].map(manifest["rpm"])
        frame["target_iq"] = frame["condition_id"].map(manifest["iq"])
        frame["operating_point"] = frame["target_rpm"].astype(str) + "rpm_" + frame["target_iq"].astype(str) + "iq"

    feature_duplicates = int(aligned.duplicated(FEATURES).sum())
    row_duplicates = int(aligned.drop(columns=["condition_id", "target_rpm", "target_iq", "operating_point"]).duplicated().sum())
    adjacent_feature_duplicates = int(np.all(
        aligned[FEATURES].to_numpy()[1:] == aligned[FEATURES].to_numpy()[:-1], axis=1
    ).sum())
    cross_condition_duplicates = 0
    keys_by_condition = {
        condition: set(map(tuple, group[FEATURES].to_numpy()))
        for condition, group in aligned.groupby("condition_id")
    }
    for left in range(54):
        for right in range(left + 1, 54):
            cross_condition_duplicates += len(keys_by_condition[left] & keys_by_condition[right])

    all_folds: list[dict] = []
    prediction_tables = []
    for dataset_name, frame in (("aligned", aligned), ("fixed_256", fixed)):
        protocols = {
            "leave_one_condition": frame["condition_id"].to_numpy(),
            "leave_one_operating_point": frame["operating_point"].to_numpy(),
            "leave_one_target_speed": frame["target_rpm"].to_numpy(),
            "leave_one_current_command": frame["target_iq"].to_numpy(),
        }
        truth = joint_label(frame)
        for protocol, groups in protocols.items():
            name = dataset_name + "__" + protocol
            folds, predicted = fit_protocol(name, groups, frame)
            all_folds.extend(folds)
            prediction_tables.append(pd.DataFrame({
                "dataset": dataset_name,
                "protocol": protocol,
                "row_index": np.arange(len(frame)),
                "condition_id": frame["condition_id"],
                "target_rpm": frame["target_rpm"],
                "target_iq": frame["target_iq"],
                "joint_true": truth,
                "joint_predicted": predicted,
            }))

    pd.DataFrame(all_folds).to_csv(ROOT / "model_results.csv", index=False)
    pd.concat(prediction_tables, ignore_index=True).to_csv(ROOT / "predictions.csv.gz", index=False)
    pd.DataFrame([{
        "archive_bytes": ARCHIVE.stat().st_size,
        "archive_sha256": digest(ARCHIVE),
        "aligned_rows": len(aligned),
        "fixed_rows": len(fixed),
        "conditions": len(manifest),
        "aligned_unique_feature_vectors": int(aligned[FEATURES].drop_duplicates().shape[0]),
        "aligned_duplicate_feature_rows_after_first": feature_duplicates,
        "aligned_duplicate_full_rows_after_first": row_duplicates,
        "adjacent_identical_feature_pairs": adjacent_feature_duplicates,
        "cross_condition_shared_feature_vector_pairs": cross_condition_duplicates,
        "raw_current_samples_in_archive": False,
        "training_script_in_archive": False,
        "trained_model_in_archive": False,
        "int8_model_artifact_in_archive": False,
        "scikit_learn": sklearn.__version__,
    }]).to_csv(ROOT / "audit_summary.csv", index=False)
    (ROOT / "audit.json").write_text(json.dumps({
        "archive_sha256": digest(ARCHIVE),
        "upstream_member_sha256": upstream_hashes,
        "member_names": sorted(upstream_hashes) + ["SHA256SUMS.txt"],
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
