#!/usr/bin/env python3
"""Audit leakage sensitivity in the public centrifugal-pump vibration dataset.

Two protocols use the same 2,048-sample windows and deterministic features:
1. random_window: stratified random split of overlapping windows;
2. temporal_block: first 60% of each source record for training and last 20%
   for testing, leaving a 20% temporal embargo.

The temporal protocol is stricter than a random window split but is not an
acquisition-independent evaluation because the release contains one file per
condition and no run/session identifiers.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import openpyxl
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


WINDOW = 2048
STRIDE = 512
SEED = 20261203


def read_signal(path: Path) -> np.ndarray:
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    values = [row[0] for row in ws.iter_rows(values_only=True) if row[0] is not None]
    wb.close()
    return np.asarray(values, dtype=np.float64)


def feature(x: np.ndarray) -> np.ndarray:
    x = x - np.mean(x)
    rms = np.sqrt(np.mean(x * x))
    absx = np.abs(x)
    std = np.std(x)
    q = np.quantile(x, [0.01, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99])
    crest = np.max(absx) / (rms + 1e-12)
    kurt = np.mean(x**4) / (std**4 + 1e-12)
    spec = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    bands = np.array([np.log1p(v.sum()) for v in np.array_split(spec[1:], 64)])
    return np.r_[rms, std, np.mean(absx), np.max(absx), crest, kurt, q, bands]


def classifier() -> ExtraTreesClassifier:
    return ExtraTreesClassifier(
        n_estimators=400,
        min_samples_leaf=1,
        class_weight="balanced",
        random_state=SEED,
        n_jobs=-1,
    )


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--metadata", type=Path)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    upstream = {}
    if args.metadata:
        meta = json.loads(args.metadata.read_text(encoding="utf-8"))
        upstream = {item["filename"]: item for item in meta["files"]}

    records = []
    X, y, file_ids, starts, lengths = [], [], [], [], []
    for label, path in enumerate(sorted(args.raw.glob("*.xlsx"))):
        sig = read_signal(path)
        local_hash = sha256(path)
        source = upstream.get(path.name, {})
        source_details = source.get("content_details", {})
        source_hash = source_details.get("sha256_hash")
        source_size = source_details.get("size")
        records.append(
            {
                "file": path.name,
                "bytes": path.stat().st_size,
                "samples": int(sig.size),
                "duration_s_at_2000_hz": sig.size / 2000.0,
                "sha256": local_hash,
                "upstream_bytes": source_size,
                "upstream_sha256": source_hash,
                "upstream_match": bool(
                    source_hash == local_hash and source_size == path.stat().st_size
                ),
            }
        )
        for start in range(0, sig.size - WINDOW + 1, STRIDE):
            X.append(feature(sig[start : start + WINDOW]))
            y.append(label)
            file_ids.append(label)
            starts.append(start)
            lengths.append(sig.size)

    X = np.asarray(X)
    y = np.asarray(y)
    file_ids = np.asarray(file_ids)
    starts = np.asarray(starts)
    lengths = np.asarray(lengths)

    idx = np.arange(len(y))
    tr_r, te_r = train_test_split(
        idx, test_size=0.30, stratify=y, random_state=SEED
    )
    scaler_r = StandardScaler().fit(X[tr_r])
    model_r = classifier().fit(scaler_r.transform(X[tr_r]), y[tr_r])
    pred_r = model_r.predict(scaler_r.transform(X[te_r]))

    train_mask = starts + WINDOW <= (0.60 * lengths)
    test_mask = starts >= (0.80 * lengths)
    tr_b, te_b = idx[train_mask], idx[test_mask]
    scaler_b = StandardScaler().fit(X[tr_b])
    model_b = classifier().fit(scaler_b.transform(X[tr_b]), y[tr_b])
    pred_b = model_b.predict(scaler_b.transform(X[te_b]))

    overlap_test_windows = 0
    nearest_distances = []
    for i in te_r:
        same = tr_r[file_ids[tr_r] == file_ids[i]]
        d = int(np.min(np.abs(starts[same] - starts[i])))
        nearest_distances.append(d)
        if d < WINDOW:
            overlap_test_windows += 1

    results = {
        "dataset_files": len(records),
        "total_samples": int(sum(r["samples"] for r in records)),
        "all_files_match_upstream_size_and_sha256": all(
            r["upstream_match"] for r in records
        ),
        "window_samples": WINDOW,
        "stride_samples": STRIDE,
        "sampling_hz": 2000,
        "random_window": {
            "train_windows": int(len(tr_r)),
            "test_windows": int(len(te_r)),
            "accuracy": accuracy_score(y[te_r], pred_r),
            "macro_f1": f1_score(y[te_r], pred_r, average="macro"),
            "test_windows_overlapping_at_least_one_train_window": overlap_test_windows,
            "overlap_fraction": overlap_test_windows / len(te_r),
            "median_nearest_train_start_distance_samples": float(
                np.median(nearest_distances)
            ),
        },
        "temporal_block_60_20_embargo_20": {
            "train_windows": int(len(tr_b)),
            "test_windows": int(len(te_b)),
            "accuracy": accuracy_score(y[te_b], pred_b),
            "macro_f1": f1_score(y[te_b], pred_b, average="macro"),
            "minimum_nominal_train_test_gap_fraction_per_record": 0.20,
        },
        "interpretation": (
            "The random protocol permits heavily overlapping windows from one "
            "source recording on both sides of the split. The temporal protocol "
            "removes direct window overlap and adds an embargo, but cannot prove "
            "session/device generalization because each class has only one released "
            "record and no acquisition identifier. A group-by-file split would "
            "leave every held-out condition unseen during training."
        ),
    }

    with (args.out / "file_inventory.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)
    (args.out / "split_audit.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
