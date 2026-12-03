#!/usr/bin/env python3
"""Audit the LUH turning HDF5 and run fixed predictive-quality baselines."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import ExtraTreesRegressor, HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


SIGNALS = ["FX", "FY", "FZ", "I4", "IX", "IZ", "M4", "MX", "PosX", "PosZ", "VelX", "VelZ", "aX", "aY", "aZ", "eX", "eZ", "n4"]
STATS = ("mean", "std", "rms", "median", "q25", "q75", "min", "max", "ptp")
TARGETS = ("Ra", "d_error")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def scalar(value):
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, bytes):
        return value.decode("utf-8")
    return value


def summarize(x: np.ndarray) -> dict[str, float]:
    x = np.asarray(x, dtype=np.float64)
    if not np.isfinite(x).all() or x.size < 2:
        raise ValueError("segment contains non-finite values or fewer than two samples")
    q25, med, q75 = np.quantile(x, [0.25, 0.5, 0.75])
    return {
        "mean": float(x.mean()),
        "std": float(x.std(ddof=1)),
        "rms": float(np.sqrt(np.mean(x * x))),
        "median": float(med),
        "q25": float(q25),
        "q75": float(q75),
        "min": float(x.min()),
        "max": float(x.max()),
        "ptp": float(np.ptp(x)),
    }


def extract(source: Path, out: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict]:
    feature_rows: list[dict] = []
    inventory_rows: list[dict] = []
    rep_rows: list[dict] = []
    material_counts: dict[str, int] = {}
    total_values = 0
    segmented_values = 0
    invalid_segments = 0
    source_labels: dict[str, set[str]] = {s: set() for s in SIGNALS}
    rates: dict[str, set[float]] = {s: set() for s in SIGNALS}

    with h5py.File(source, "r") as h5:
        if sorted(h5.keys()) != ["K0025", "K0026", "K0027"]:
            raise ValueError(f"unexpected root groups: {list(h5.keys())}")
        rep_cut = {
            sample_id: min(h5[sample_id], key=lambda c: int(h5[sample_id][c].attrs["Measurement_ID"]))
            for sample_id in h5
        }
        for sample_id in sorted(h5):
            sample = h5[sample_id]
            sample_attrs = {k: scalar(v) for k, v in sample.attrs.items()}
            material = str(sample_attrs["SampleMaterial"])
            material_counts[material] = len(sample)
            for cut_name in sorted(sample):
                cut = sample[cut_name]
                if sorted(cut.keys()) != sorted(SIGNALS):
                    raise ValueError(f"unexpected signals at {sample_id}/{cut_name}: {list(cut.keys())}")
                attrs = {k: scalar(v) for k, v in cut.attrs.items()}
                row = {
                    "sample_id": sample_id,
                    "material": material,
                    "cut_name": cut_name,
                    "measurement_id": int(attrs["Measurement_ID"]),
                    "ap": float(attrs["ap"]),
                    "vc": float(attrs["vc"]),
                    "feed": float(attrs["f"]),
                    "HV": float(sample_attrs["HV"]),
                    "Ra": float(attrs["Ra"]),
                    "Rz": float(attrs["Rz"]),
                    "d_error": float(attrs["d_error"]),
                }
                for signal in SIGNALS:
                    ds = cut[signal]
                    sr = float(ds.attrs["sampling_rate"])
                    start_s = float(ds.attrs["segment_start"])
                    stop_s = float(ds.attrs["segment_stop"])
                    i0 = max(0, int(round(start_s * sr)))
                    i1 = min(len(ds), int(round(stop_s * sr)))
                    if i1 <= i0 + 1:
                        invalid_segments += 1
                        raise ValueError(f"invalid segment {sample_id}/{cut_name}/{signal}: {i0}:{i1}")
                    x = np.asarray(ds[i0:i1], dtype=np.float64)
                    stats = summarize(x)
                    for stat_name, value in stats.items():
                        row[f"{signal}__{stat_name}"] = value
                    total_values += len(ds)
                    segmented_values += len(x)
                    source_label = str(scalar(ds.attrs["signal_source"]))
                    source_labels[signal].add(source_label)
                    rates[signal].add(sr)
                    inventory_rows.append({
                        "sample_id": sample_id,
                        "material": material,
                        "cut_name": cut_name,
                        "measurement_id": int(attrs["Measurement_ID"]),
                        "signal": signal,
                        "dtype": str(ds.dtype),
                        "samples_total": len(ds),
                        "sampling_rate_hz": sr,
                        "segment_start_s": start_s,
                        "segment_stop_s": stop_s,
                        "segment_i0": i0,
                        "segment_i1_exclusive": i1,
                        "segment_samples": len(x),
                        "signal_source_attr": source_label,
                        "segment_min": stats["min"],
                        "segment_max": stats["max"],
                    })
                    if cut_name == rep_cut[sample_id]:
                        n = min(64, len(x))
                        positions = np.linspace(0, len(x) - 1, n, dtype=int)
                        for p in positions:
                            rep_rows.append({
                                "sample_id": sample_id,
                                "material": material,
                                "cut_name": cut_name,
                                "measurement_id": int(attrs["Measurement_ID"]),
                                "signal": signal,
                                "sampling_rate_hz": sr,
                                "segment_index": int(p),
                                "relative_time_s": float(p / sr),
                                "value": float(x[p]),
                            })
                feature_rows.append(row)

    features = pd.DataFrame(feature_rows).sort_values(["sample_id", "measurement_id"]).reset_index(drop=True)
    combo_count = features.groupby(["ap", "vc", "feed"])["measurement_id"].transform("size")
    features.insert(7, "parameter_combo_count", combo_count.astype(int))
    features.insert(8, "intended_random_parameter_test", combo_count.eq(1))
    inventory = pd.DataFrame(inventory_rows).sort_values(["sample_id", "measurement_id", "signal"]).reset_index(drop=True)
    representative = pd.DataFrame(rep_rows).sort_values(["sample_id", "signal", "segment_index"]).reset_index(drop=True)

    test = features[features["intended_random_parameter_test"]]
    grid = features[~features["intended_random_parameter_test"]]
    if len(features) != 453 or len(test) != 75 or len(grid) != 378:
        raise ValueError(f"unexpected cut/split counts: {len(features)}, {len(grid)}, {len(test)}")
    if test.groupby("sample_id").size().to_dict() != {"K0025": 25, "K0026": 25, "K0027": 25}:
        raise ValueError("inferred random-parameter test is not 25 cuts per sample")
    if not ((test["ap"] >= 0.5) & (test["ap"] <= 1.0) & (test["vc"] >= 100) & (test["vc"] <= 300) & (test["feed"] >= 0.1) & (test["feed"] <= 0.3)).all():
        raise ValueError("inferred test cut falls outside paper random-parameter bounds")

    file_size = source.stat().st_size
    file_sha = sha256_file(source)
    audit = {
        "dataset": "Multivariate time series dataset for predicting surface roughness and dimensional error in longitudinal turning",
        "dataset_doi": "10.25835/9xffqwnc",
        "dataset_created_utc": "2026-06-01T12:20:25.649815",
        "dataset_modified_utc": "2026-06-01T12:27:00.588378",
        "paper_doi": "10.1016/j.dib.2026.113325",
        "paper_first_online": "2026-10-09",
        "license": "CC BY 3.0",
        "source_file": source.name,
        "source_file_bytes": file_size,
        "source_file_sha256": file_sha,
        "cuts": len(features),
        "cuts_per_material": material_counts,
        "sample_groups": int(features["sample_id"].nunique()),
        "signals_per_cut": len(SIGNALS),
        "signal_datasets": len(inventory),
        "total_signal_values": int(total_values),
        "segmented_signal_values": int(segmented_values),
        "signal_names_actual": SIGNALS,
        "sampling_rates_by_signal_hz": {s: sorted(rates[s]) for s in SIGNALS},
        "signal_source_attrs": {s: sorted(source_labels[s]) for s in SIGNALS},
        "invalid_segments": invalid_segments,
        "intended_grid_train_cuts": len(grid),
        "inferred_random_parameter_test_cuts": len(test),
        "test_inference": "The paper states 75 random parameter cuts, equally split among three materials. Exactly 75 parameter triples occur once globally, 25 per material, and all lie inside the stated random bounds; the HDF5 has no explicit split flag.",
        "independent_unit": "one longitudinal turning cut; time samples and signals within a cut are not independent experiments",
        "physical_replication_note": "Three HDF5 sample groups correspond to one sample identifier per material, with 151 cuts each; no repeated physical specimen within a material is identified.",
        "feature_leakage_control": "Models use ap, vc, feed, sample hardness and within-segment signal summaries only. Material/sample identifiers and all post-cut quality or diameter attributes are excluded.",
    }
    out.mkdir(parents=True, exist_ok=True)
    features.to_csv(out / "cut_features.csv", index=False)
    inventory.to_csv(out / "hdf5_signal_inventory.csv", index=False)
    representative.to_csv(out / "representative_signal_subset.csv", index=False)
    (out / "audit.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return features, inventory, representative, audit


def metric_row(y_true, y_pred) -> dict[str, float]:
    return {
        "n_test": int(len(y_true)),
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": float(math.sqrt(mean_squared_error(y_true, y_pred))),
        "r2": float(r2_score(y_true, y_pred)),
    }


def benchmark(features: pd.DataFrame, out: Path) -> None:
    process_features = ["ap", "vc", "feed", "HV"]
    signal_features = [f"{s}__{stat}" for s in SIGNALS for stat in STATS]
    feature_cols = process_features + signal_features
    feature_sets = {
        "process_only": process_features,
        "process_plus_signals": feature_cols,
    }
    models = {
        "Ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
        "RandomForest": RandomForestRegressor(n_estimators=500, min_samples_leaf=3, max_features=0.7, random_state=42, n_jobs=-1),
        "ExtraTrees": ExtraTreesRegressor(n_estimators=500, min_samples_leaf=2, max_features=1.0, random_state=42, n_jobs=-1),
        "HistGradientBoosting": HistGradientBoostingRegressor(max_iter=300, l2_regularization=0.1, random_state=42),
    }
    intended_test = features["intended_random_parameter_test"].to_numpy(bool)
    chrono_train, chrono_test = [], []
    for _, group in features.groupby("sample_id", sort=True):
        ordered = group.sort_values("cut_name").index.to_numpy()
        boundary = int(math.floor(0.7 * len(ordered)))
        chrono_train.extend(ordered[:boundary])
        chrono_test.extend(ordered[boundary:])
    protocols = [
        ("intended_random_parameter_holdout", [(np.flatnonzero(~intended_test), np.flatnonzero(intended_test))]),
        ("random_cut_5fold", list(KFold(n_splits=5, shuffle=True, random_state=42).split(features))),
        ("chronological_within_material_70_30", [(np.asarray(chrono_train), np.asarray(chrono_test))]),
        ("leave_one_material_out", list(GroupKFold(n_splits=3).split(features, groups=features["sample_id"]))),
    ]
    fold_rows: list[dict] = []
    prediction_rows: list[dict] = []
    for feature_set, selected_features in feature_sets.items():
        X = features[selected_features]
        for protocol, folds in protocols:
            for model_name, model in models.items():
                for target in TARGETS:
                    y = features[target].to_numpy(float)
                    for fold, (train_idx, test_idx) in enumerate(folds):
                        fitted = clone(model).fit(X.iloc[train_idx], y[train_idx])
                        pred = fitted.predict(X.iloc[test_idx])
                        row = {"feature_set": feature_set, "protocol": protocol, "model": model_name, "target": target, "fold": fold, **metric_row(y[test_idx], pred)}
                        row["train_sample_ids"] = "|".join(sorted(features.iloc[train_idx]["sample_id"].unique()))
                        row["test_sample_ids"] = "|".join(sorted(features.iloc[test_idx]["sample_id"].unique()))
                        fold_rows.append(row)
                        for idx, p in zip(test_idx, pred):
                            r = features.iloc[idx]
                            prediction_rows.append({
                                "feature_set": feature_set,
                                "protocol": protocol,
                                "model": model_name,
                                "target": target,
                                "fold": fold,
                                "sample_id": r["sample_id"],
                                "material": r["material"],
                                "cut_name": r["cut_name"],
                                "measurement_id": int(r["measurement_id"]),
                                "actual": float(y[idx]),
                                "predicted": float(p),
                            })
    folds_df = pd.DataFrame(fold_rows)
    preds_df = pd.DataFrame(prediction_rows)
    results = []
    for (feature_set, protocol, model, target), g in preds_df.groupby(["feature_set", "protocol", "model", "target"], sort=False):
        results.append({"feature_set": feature_set, "protocol": protocol, "model": model, "target": target, **metric_row(g["actual"], g["predicted"]), "folds": int(g["fold"].nunique())})
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(results).to_csv(out / "model_results.csv", index=False)
    folds_df.to_csv(out / "fold_results.csv", index=False)
    preds_df.to_csv(out / "predictions.csv", index=False)
    pd.DataFrame({"feature": feature_cols, "role": ["process_or_material_property"] * len(process_features) + ["within_cut_signal_summary"] * len(signal_features)}).to_csv(out / "model_features.csv", index=False)


def write_discrepancies(out: Path) -> None:
    rows = []
    for paper, actual in [("AccX", "aX"), ("AccY", "aY"), ("AccZ", "aZ"), ("ForceX", "FX"), ("ForceY", "FY"), ("ForceZ", "FZ")]:
        rows.append({"paper_table_name": paper, "hdf5_name": actual, "impact": "name mismatch only; cleaning script uses HDF5 keys"})
    rows.append({"paper_table_name": "sensor versus machine source as listed in Table 2", "hdf5_name": "signal_source=numerical_control for all 8,154 signal datasets", "impact": "HDF5 source attribute cannot distinguish dynamometer/accelerometer from control signals; use the paper table for provenance"})
    with (out / "schema_discrepancies.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--source", type=Path, default=Path("Database.h5"))
    p.add_argument("--out", type=Path, default=Path("output"))
    args = p.parse_args()
    cleaned = args.out / "cleaned"
    baseline = args.out / "baseline"
    features, _, _, _ = extract(args.source, cleaned)
    write_discrepancies(cleaned)
    benchmark(features, baseline)


if __name__ == "__main__":
    main()
