#!/usr/bin/env python3
"""Audit, sample, and rerun the Zenodo wire-drawing Random Forest protocols.

Protocol logic is derived from the CC BY 4.0 upstream eval_multimodal.py:
Pismisoglu, Ozkat & Konar (2026), DOI 10.5281/zenodo.21526135.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import RFE
from sklearn.metrics import accuracy_score, f1_score, matthews_corrcoef
from sklearn.model_selection import StratifiedGroupKFold, cross_val_score, train_test_split
from sklearn.preprocessing import LabelEncoder

warnings.filterwarnings("ignore")
RNG = 42
WINDOW, HOP = 60, 10
PURGE = WINDOW // HOP
N_FEATURES = 60
ORDER = ["Best", "Better", "Good", "Bad", "Worse", "Worst"]
EXPECTED_MD5 = "d38d88e474b40e791b96290ad6565295"
CYCLES = [
    ("C1", "2026-01-07 12:55:30", "2026-01-17 23:59:59"),
    ("C2", "2026-01-31 00:00:00", "2026-02-17 23:59:59"),
    ("C3", "2026-02-18 00:00:00", "2026-02-26 23:59:59"),
]


def digest(path: Path, name: str) -> str:
    h = hashlib.new(name)
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def label_cycle(data: pd.DataFrame, name: str, start: str, end: str) -> pd.DataFrame:
    start_t, end_t = pd.Timestamp(start), pd.Timestamp(end)
    sub = data[(data.t >= start_t) & (data.t <= end_t)].copy()
    first_end, last_start = start_t + pd.Timedelta(hours=24), end_t - pd.Timedelta(hours=24)
    post = sub[sub.t <= first_end].copy()
    post.loc[post.t <= start_t + pd.Timedelta(hours=8), "label"] = "Best"
    post.loc[(post.t > start_t + pd.Timedelta(hours=8)) & (post.t <= start_t + pd.Timedelta(hours=16)), "label"] = "Better"
    post.loc[post.t > start_t + pd.Timedelta(hours=16), "label"] = "Good"
    pre = sub[sub.t >= last_start].copy()
    pre.loc[pre.t <= last_start + pd.Timedelta(hours=8), "label"] = "Bad"
    pre.loc[(pre.t > last_start + pd.Timedelta(hours=8)) & (pre.t <= last_start + pd.Timedelta(hours=16)), "label"] = "Worse"
    pre.loc[pre.t > last_start + pd.Timedelta(hours=16), "label"] = "Worst"
    out = pd.concat([post, pre]).dropna(subset=["label"])
    out["cycle"] = name
    return out


def make_features(labeled: pd.DataFrame, channels: list[str]) -> pd.DataFrame:
    work = labeled.copy()
    for col in channels:
        work[col + "_z"] = (work[col] - work[col].mean()) / (work[col].std() + 1e-8)
    zcols = [col + "_z" for col in channels]
    records = []
    segment_id = 0
    for (cycle, label), segment in work.groupby(["cycle", "label"], sort=False):
        segment = segment.sort_values("t").reset_index(drop=True)
        for window_index, start in enumerate(range(0, len(segment) - WINDOW + 1, HOP)):
            window = segment.iloc[start : start + WINDOW]
            features = {}
            for col in zcols:
                values = window[col].to_numpy()
                base = col.replace("_z", "").replace(" ", "_").replace(".", "")
                features[base + "_mean"] = np.mean(values)
                features[base + "_rms"] = np.sqrt(np.mean(values**2))
                features[base + "_std"] = np.std(values)
                features[base + "_range"] = np.ptp(values)
                features[base + "_skew"] = stats.skew(values, nan_policy="omit")
                features[base + "_kurt"] = stats.kurtosis(values, nan_policy="omit")
                features[base + "_slope"] = np.polyfit(np.arange(len(values)), values, 1)[0]
            features.update(label=label, group=segment_id, window=window_index)
            records.append(features)
        segment_id += 1
    return pd.DataFrame(records).replace([np.inf, -np.inf], np.nan).dropna().reset_index(drop=True)


def evaluate(labeled: pd.DataFrame, channels: list[str], tag: str) -> dict:
    features = make_features(labeled, channels)
    feature_cols = [c for c in features.columns if c not in ("label", "group", "window")]
    y = LabelEncoder().fit(ORDER).transform(features["label"])

    def select(train_x: pd.DataFrame, train_y: np.ndarray) -> list[str]:
        selector = RFE(
            RandomForestClassifier(n_estimators=100, random_state=RNG, n_jobs=-1),
            n_features_to_select=min(N_FEATURES, len(feature_cols)),
            step=10,
        ).fit(train_x, train_y)
        return [feature_cols[i] for i, keep in enumerate(selector.support_) if keep]

    train_a, test_a = train_test_split(
        np.arange(len(features)), test_size=0.30, stratify=y, random_state=RNG
    )
    selected_a = select(features.iloc[train_a][feature_cols], y[train_a])
    model_a = RandomForestClassifier(n_estimators=200, random_state=RNG, n_jobs=-1)
    model_a.fit(features.iloc[train_a][selected_a], y[train_a])
    pred_a = model_a.predict(features.iloc[test_a][selected_a])

    train_b = np.zeros(len(features), dtype=bool)
    test_b = np.zeros(len(features), dtype=bool)
    for _, segment in features.groupby("group"):
        indices = segment.sort_values("window").index.to_numpy()
        n_test = int(round(len(indices) * 0.30))
        if n_test < 1 or len(indices) - n_test - PURGE < 1:
            train_b[indices] = True
            continue
        n_train = len(indices) - n_test - PURGE
        train_b[indices[:n_train]] = True
        test_b[indices[n_train + PURGE :]] = True
    selected_b = select(features[train_b][feature_cols], y[train_b])
    model_b = RandomForestClassifier(n_estimators=200, random_state=RNG, n_jobs=-1)
    model_b.fit(features[train_b][selected_b], y[train_b])
    pred_b = model_b.predict(features[test_b][selected_b])

    selected_c = select(features[feature_cols], y)
    cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=RNG)
    scores_c = cross_val_score(
        RandomForestClassifier(n_estimators=200, random_state=RNG, n_jobs=-1),
        features[selected_c], y, groups=features["group"], cv=cv, scoring="accuracy", n_jobs=-1
    )
    return {
        "feature_set": tag,
        "channels": len(channels),
        "raw_features": len(feature_cols),
        "windows": len(features),
        "segments": int(features.group.nunique()),
        "protocol_a_test_windows": len(test_a),
        "protocol_a_accuracy": accuracy_score(y[test_a], pred_a),
        "protocol_b_train_windows": int(train_b.sum()),
        "protocol_b_test_windows": int(test_b.sum()),
        "protocol_b_purged_windows": int((~train_b & ~test_b).sum()),
        "protocol_b_accuracy": accuracy_score(y[test_b], pred_b),
        "protocol_b_macro_f1": f1_score(y[test_b], pred_b, average="macro"),
        "protocol_b_mcc": matthews_corrcoef(y[test_b], pred_b),
        "protocol_c_accuracy_mean": float(np.mean(scores_c)),
        "protocol_c_accuracy_std": float(np.std(scores_c)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--output", type=Path, default=Path("."))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if digest(args.workbook, "md5") != EXPECTED_MD5:
        raise SystemExit("source workbook MD5 does not match the Zenodo v1 record")

    raw = pd.read_excel(args.workbook)
    raw["t"] = pd.to_datetime(raw["Date Detailed"])
    raw["source_row_1based"] = np.arange(2, len(raw) + 2)
    raw = raw.sort_values("t").reset_index(drop=True)

    sample_rows = []
    for day, group in raw.groupby(raw.t.dt.date, sort=True):
        positions = [0, len(group) // 2, len(group) - 1]
        labels = ["first", "median", "last"]
        for label, position in zip(labels, positions):
            row = group.iloc[position].copy()
            row["selection"] = label
            row["active_day"] = str(day)
            sample_rows.append(row)
    sample = pd.DataFrame(sample_rows)
    sample = sample[["source_row_1based", "active_day", "selection"] + list(pd.read_excel(args.workbook, nrows=0).columns)]
    sample.to_csv(args.output / "representative_99_rows.csv", index=False)

    labeled = pd.concat([label_cycle(raw, *cycle) for cycle in CYCLES]).reset_index(drop=True)
    vibration = [c for c in raw.columns if "RMS Velocity" in c or "RMS Acceleration" in c or "Peak Acceleration" in c]
    current = [c for c in raw.columns if "Current" in c]
    results = pd.DataFrame([
        evaluate(labeled, vibration, "vibration_only_24ch"),
        evaluate(labeled, vibration + current, "vibration_plus_current_32ch"),
    ])
    results.to_csv(args.output / "rf_protocol_results.csv", index=False, float_format="%.9f")

    audit = {
        "source": "https://zenodo.org/records/21526135",
        "version": "v1",
        "source_md5": digest(args.workbook, "md5"),
        "source_sha256": digest(args.workbook, "sha256"),
        "rows": len(raw),
        "source_columns": len(pd.read_excel(args.workbook, nrows=0).columns),
        "missing_cells": int(raw.drop(columns=["t", "source_row_1based"]).isna().sum().sum()),
        "fully_duplicate_rows": int(raw.drop(columns=["t", "source_row_1based"]).duplicated().sum()),
        "active_days": int(raw.t.dt.date.nunique()),
        "first_timestamp": raw.t.min().isoformat(),
        "last_timestamp": raw.t.max().isoformat(),
        "representative_rows": len(sample),
        "representative_sha256": digest(args.output / "representative_99_rows.csv", "sha256"),
        "results_sha256": digest(args.output / "rf_protocol_results.csv", "sha256"),
        "environment": {"pandas": pd.__version__},
    }
    (args.output / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(results.to_string(index=False))


if __name__ == "__main__":
    main()
