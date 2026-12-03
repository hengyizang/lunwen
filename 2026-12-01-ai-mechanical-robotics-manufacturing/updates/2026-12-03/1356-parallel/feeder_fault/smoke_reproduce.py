#!/usr/bin/env python3
"""Small independent reproducibility smoke test on the deposited feature tables.

This is not an attempt to reproduce the paper's tuned scores.  It verifies that
the released labels, fixed group split, feature rows, and a deterministic AI
baseline can be executed end-to-end without the waveform archives.
"""

from __future__ import annotations

import json
import platform
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from sklearn.ensemble import ExtraTreesClassifier, ExtraTreesRegressor
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, mean_squared_error


ROOT = Path(__file__).resolve().parent
TABLES = ROOT / "extracted" / "03_data_tables"

meta = pd.read_csv(TABLES / "metadata.csv")
feat = pd.read_csv(TABLES / "features_base.csv")
meta2 = pd.read_csv(TABLES / "meta_fresh2.csv")
feat2 = pd.read_csv(TABLES / "features_base_fresh2.csv")

assert len(meta) == len(feat)
assert len(meta2) == len(feat2)
assert np.allclose(meta[["feeder_length_km", "feeder_load_MVA"]], feat[["feeder_length_km", "feeder_load_MVA"]])
assert np.allclose(meta2[["feeder_length_km", "feeder_load_MVA"]], feat2[["feeder_length_km", "feeder_load_MVA"]])
assert meta.loc[meta["set"].eq("main")].groupby("group")["split"].nunique().max() == 1

train = meta["split"].eq(0).to_numpy()
test = meta["split"].eq(2).to_numpy()

det = ExtraTreesClassifier(
    n_estimators=120,
    min_samples_leaf=2,
    class_weight="balanced",
    random_state=1356,
    n_jobs=-1,
)
cls = ExtraTreesClassifier(
    n_estimators=120,
    min_samples_leaf=2,
    class_weight="balanced",
    random_state=1356,
    n_jobs=-1,
)
loc = ExtraTreesRegressor(
    n_estimators=120,
    min_samples_leaf=2,
    random_state=1356,
    n_jobs=-1,
)

det.fit(feat.loc[train], meta.loc[train, "fault_flag"])
cls.fit(feat.loc[train], meta.loc[train, "fault_type"])
train_fault = train & meta["fault_flag"].eq(1).to_numpy()
loc.fit(feat.loc[train_fault], meta.loc[train_fault, "fault_distance_km"])


def evaluate(name: str, x: pd.DataFrame, y: pd.DataFrame) -> dict:
    p_det = det.predict(x)
    p_cls = cls.predict(x)
    fault = y["fault_flag"].eq(1).to_numpy()
    p_km = loc.predict(x.loc[fault])
    return {
        "set": name,
        "events": int(len(y)),
        "fault_events": int(fault.sum()),
        "detection_accuracy": float(accuracy_score(y["fault_flag"], p_det)),
        "detection_macro_f1": float(f1_score(y["fault_flag"], p_det, average="macro")),
        "six_class_accuracy": float(accuracy_score(y["fault_type"], p_cls)),
        "six_class_macro_f1": float(f1_score(y["fault_type"], p_cls, average="macro")),
        "localization_mae_km_all_fault_types": float(mean_absolute_error(y.loc[fault, "fault_distance_km"], p_km)),
        "localization_rmse_km_all_fault_types": float(mean_squared_error(y.loc[fault, "fault_distance_km"], p_km) ** 0.5),
    }


result = {
    "purpose": "independent end-to-end smoke test, not a claimed paper-score reproduction",
    "model": "scikit-learn ExtraTrees; fixed hyperparameters; no tuning or validation use",
    "task_units": "event-level classification/regression",
    "train_partition": {
        "split": 0,
        "events": int(train.sum()),
        "groups": int(meta.loc[train, "group"].nunique()),
    },
    "evaluations": [
        evaluate("main held-out split=2", feat.loc[test].reset_index(drop=True), meta.loc[test].reset_index(drop=True)),
        evaluate("fresh2 location-disjoint", feat2.reset_index(drop=True), meta2.reset_index(drop=True)),
    ],
    "versions": {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scikit_learn": sklearn.__version__,
    },
    "seed": 1356,
}

(ROOT / "smoke_experiment_results.json").write_text(
    json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print(json.dumps(result, indent=2, ensure_ascii=False))
