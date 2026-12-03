#!/usr/bin/env python3
"""Fresh, fixed 64 ms leakage-aware baseline on the official ZIP.

This is a smoke-test baseline, not a reproduction of the authors' models. It
uses simple per-channel statistics and a fixed logistic-regression recipe. No
test-fold result is used for feature, hyperparameter, or duration selection.
"""

from __future__ import annotations

import csv
import io
import json
import zipfile
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parent
ZIP_PATH = ROOT / "raw" / "Milling_Table11_Data_and_Code.zip"
WINDOW_MS = 64
SAMPLES = 12 * WINDOW_MS


def features(array: np.ndarray) -> np.ndarray:
    """Return fixed time-domain statistics, one set per channel."""
    mean = array.mean(axis=0)
    std = array.std(axis=0)
    minimum = array.min(axis=0)
    maximum = array.max(axis=0)
    rms = np.sqrt(np.mean(array * array, axis=0))
    mean_abs = np.mean(np.abs(array), axis=0)
    q25, q50, q75 = np.quantile(array, [0.25, 0.50, 0.75], axis=0)
    return np.concatenate([mean, std, minimum, maximum, rms, mean_abs, q25, q50, q75])


def load() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    with zipfile.ZipFile(ZIP_PATH) as zf:
        with zf.open("metadata/recordings.csv") as raw:
            meta = list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig")))
        force, combined = [], []
        for row in meta:
            payload = zf.read(row["csv_file"]).decode("utf-8-sig")
            values = np.loadtxt(io.StringIO(payload), delimiter=",", skiprows=1, dtype=np.float64)
            values = values[:SAMPLES, 1:]
            force.append(features(values[:, :3]))
            combined.append(features(values))
    return (
        np.asarray(force),
        np.asarray(combined),
        np.asarray([int(row["y_type"]) for row in meta]),
        np.asarray([int(row["y_ae"]) for row in meta]),
        np.asarray([row["fz_mm_per_tooth"] for row in meta]),
    )


def run_mode(x: np.ndarray, y_geometry: np.ndarray, y_ae: np.ndarray, feeds: np.ndarray) -> dict:
    rows = []
    all_geometry, all_ae = np.empty(len(feeds), dtype=int), np.empty(len(feeds), dtype=int)
    for feed in sorted(set(feeds)):
        test = feeds == feed
        train = ~test
        geometry_model = make_pipeline(
            StandardScaler(),
            LogisticRegression(C=1.0, solver="lbfgs", max_iter=5000, random_state=20261203),
        )
        ae_model = make_pipeline(
            StandardScaler(),
            LogisticRegression(C=1.0, solver="lbfgs", max_iter=5000, random_state=20261203),
        )
        geometry_model.fit(x[train], y_geometry[train])
        ae_model.fit(x[train], y_ae[train])
        pred_geometry = geometry_model.predict(x[test])
        pred_ae = ae_model.predict(x[test])
        all_geometry[test], all_ae[test] = pred_geometry, pred_ae
        rows.append(
            {
                "held_out_feed_mm_per_tooth": feed,
                "train_recordings": int(train.sum()),
                "test_recordings": int(test.sum()),
                "geometry_correct": int((pred_geometry == y_geometry[test]).sum()),
                "engagement_correct": int((pred_ae == y_ae[test]).sum()),
                "joint_correct": int(((pred_geometry == y_geometry[test]) & (pred_ae == y_ae[test])).sum()),
            }
        )
    return {
        "folds": rows,
        "overall": {
            "recordings": len(feeds),
            "geometry_correct": int((all_geometry == y_geometry).sum()),
            "engagement_correct": int((all_ae == y_ae).sum()),
            "joint_correct": int(((all_geometry == y_geometry) & (all_ae == y_ae)).sum()),
        },
    }


def main() -> None:
    force, combined, y_geometry, y_ae, feeds = load()
    result = {
        "status": "fresh independent smoke-test baseline",
        "window_ms": WINDOW_MS,
        "samples_per_channel": SAMPLES,
        "split": "leave-one-feed-group-out; each recording tested once",
        "model": "fixed StandardScaler + multinomial LogisticRegression(C=1.0)",
        "selection": "no test-fold tuning; fixed duration/features/hyperparameters",
        "forces": run_mode(force, y_geometry, y_ae, feeds),
        "forces_plus_vibration": run_mode(combined, y_geometry, y_ae, feeds),
        "caution": (
            "The deposit lacks tool/workpiece/batch/campaign entity identifiers. "
            "This baseline measures cross-feed generalisation only."
        ),
    }
    (ROOT / "independent_baseline_64ms.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
