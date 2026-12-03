#!/usr/bin/env python3
"""Download and audit the fixed Mendeley v2 smartphone-motor release."""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import math
import tempfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, skew
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split


DATASET_ID = "rs4vz8n3t5"
VERSION = 2
API = f"https://data.mendeley.com/public-api/datasets/{DATASET_ID}"
UA = {"User-Agent": "Mozilla/5.0 research audit; contact repository owner"}
OUT = Path(__file__).resolve().parent
CLASSES = ["B1", "B2", "B3", "H", "R", "V"]
WINDOW = 200
STEP = 100
SEED = 42


def fetch_json(url: str) -> dict:
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def download(item: dict, raw: Path) -> dict:
    target = raw / item["filename"]
    url = item["content_details"]["download_url"]
    last_error = None
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as response, target.open("wb") as out:
                while True:
                    block = response.read(1024 * 1024)
                    if not block:
                        break
                    out.write(block)
            last_error = None
            break
        except Exception as error:  # public object storage occasionally returns 503
            last_error = error
            target.unlink(missing_ok=True)
            time.sleep(2 ** attempt)
    if last_error is not None:
        raise last_error
    got = sha256(target)
    expected = item["content_details"]["sha256_hash"]
    if got != expected or target.stat().st_size != item["size"]:
        raise RuntimeError(f"integrity mismatch: {item['filename']}")
    return {"filename": item["filename"], "bytes": target.stat().st_size, "sha256": got, "url": url}


def features_for_file(path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    data = pd.read_csv(path, sep=";")
    values = data.to_numpy(dtype=np.float64)
    if values.shape[1] != 6 or not np.isfinite(values).all():
        raise ValueError(f"unexpected data in {path.name}: {values.shape}")
    label, load, speed = path.stem.split("_")
    starts = np.arange(0, len(values) - WINDOW, STEP, dtype=int)
    rows = []
    for start in starts:
        w = values[start : start + WINDOW]
        rms = np.sqrt(np.mean(w * w, axis=0))
        std = np.std(w, axis=0, ddof=1)
        ptp = np.ptp(w, axis=0)
        kur = kurtosis(w, axis=0, fisher=True, bias=False)
        skw = skew(w, axis=0, bias=False)
        crest = np.max(np.abs(w), axis=0) / np.maximum(rms, 1e-12)
        rows.append(np.concatenate([rms, std, ptp, kur, skw, crest]))
    names = [f"{stat}_{ch}" for stat in ["rms", "std", "ptp", "kurtosis", "skewness", "crest"] for ch in data.columns]
    feat = pd.DataFrame(rows, columns=names)
    meta = pd.DataFrame(
        {
            "source_file": path.name,
            "label": label,
            "load": int(load),
            "speed_hz": int(speed.removesuffix("Hz")),
            "start_row": starts,
        }
    )
    return feat, meta


def score(model, X_train, y_train, X_test, y_test, protocol: str, group: str) -> tuple[dict, pd.DataFrame]:
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    row = {
        "protocol": protocol,
        "held_out": group,
        "train_windows": len(y_train),
        "test_windows": len(y_test),
        "accuracy": accuracy_score(y_test, pred),
        "macro_precision": precision_score(y_test, pred, average="macro", zero_division=0),
        "macro_recall": recall_score(y_test, pred, average="macro", zero_division=0),
        "macro_f1": f1_score(y_test, pred, average="macro", zero_division=0),
    }
    return row, pd.DataFrame({"true": np.asarray(y_test), "pred": pred})


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    api = fetch_json(API)
    (OUT / "official_api_snapshot.json").write_text(json.dumps(api, ensure_ascii=False, indent=2), encoding="utf-8")
    csv_items = sorted((f for f in api["files"] if f["filename"].endswith(".csv")), key=lambda x: x["filename"])
    if len(csv_items) != 36:
        raise RuntimeError(f"expected 36 CSV files, got {len(csv_items)}")

    inventory = []
    all_features = []
    all_meta = []
    representatives = []
    with tempfile.TemporaryDirectory(prefix="smartphone-motor-") as tmp:
        raw = Path(tmp)
        with ThreadPoolExecutor(max_workers=3) as pool:
            inventory = list(pool.map(lambda item: download(item, raw), csv_items))
        for item in inventory:
            path = raw / item["filename"]
            with path.open("rb") as stream:
                item["rows"] = sum(1 for _ in stream) - 1
            feat, meta = features_for_file(path)
            all_features.append(feat)
            all_meta.append(meta)
            if path.stem.endswith("_0_30Hz"):
                rep = pd.read_csv(path, sep=";").iloc[:1000].copy()
                rep.insert(0, "source_file", path.name)
                rep.insert(1, "source_row", np.arange(len(rep)))
                representatives.append(rep)

    pd.DataFrame(inventory).to_csv(OUT / "downloaded_csv_manifest.csv", index=False)
    Xdf = pd.concat(all_features, ignore_index=True)
    meta = pd.concat(all_meta, ignore_index=True)
    X = Xdf.to_numpy(dtype=np.float64)
    y = meta["label"].to_numpy()
    if len(X) != 32328:
        raise RuntimeError(f"expected paper's 32328 windows, got {len(X)}")

    results = []
    predictions = []
    indices = np.arange(len(y))
    train_idx, rest_idx = train_test_split(indices, test_size=0.4, random_state=SEED, stratify=y)
    val_idx, test_idx = train_test_split(rest_idx, test_size=0.5, random_state=SEED, stratify=y[rest_idx])
    model = RandomForestClassifier(n_estimators=100, random_state=SEED, n_jobs=-1)
    row, pred = score(model, X[train_idx], y[train_idx], X[test_idx], y[test_idx], "random_stratified_60_20_20", "test")
    results.append(row)
    pred.insert(0, "row_id", test_idx)
    pred.insert(1, "protocol", row["protocol"])
    predictions.append(pred)

    # Raw-sample leakage: adjacent 50%-overlapping windows from the same recording.
    train_keys = set(zip(meta.iloc[train_idx]["source_file"], meta.iloc[train_idx]["start_row"]))
    leaked = 0
    for rec in meta.iloc[test_idx].itertuples(index=False):
        if (rec.source_file, rec.start_row - STEP) in train_keys or (rec.source_file, rec.start_row + STEP) in train_keys:
            leaked += 1

    for load in [0, 1]:
        for speed in [30, 40, 50]:
            test = (meta["load"].to_numpy() == load) & (meta["speed_hz"].to_numpy() == speed)
            row, pred = score(
                RandomForestClassifier(n_estimators=100, random_state=SEED, n_jobs=-1),
                X[~test], y[~test], X[test], y[test],
                "leave_one_speed_load_condition", f"load={load};speed={speed}",
            )
            results.append(row)
            ids = np.flatnonzero(test)
            pred.insert(0, "row_id", ids)
            pred.insert(1, "protocol", row["protocol"] + ":" + row["held_out"])
            predictions.append(pred)

    for speed in [30, 40, 50]:
        test = meta["speed_hz"].to_numpy() == speed
        row, pred = score(
            RandomForestClassifier(n_estimators=100, random_state=SEED, n_jobs=-1),
            X[~test], y[~test], X[test], y[test],
            "leave_one_speed", str(speed),
        )
        results.append(row)
        ids = np.flatnonzero(test)
        pred.insert(0, "row_id", ids)
        pred.insert(1, "protocol", row["protocol"] + ":" + row["held_out"])
        predictions.append(pred)

    # Same-session temporal extrapolation: first 60% of each recording vs final 20%,
    # with the middle 20% unused so no raw samples overlap across train and test.
    temporal_train = np.zeros(len(meta), dtype=bool)
    temporal_test = np.zeros(len(meta), dtype=bool)
    for _, group in meta.groupby("source_file", sort=False):
        ids = group.index.to_numpy()
        temporal_train[ids[: math.floor(0.6 * len(ids))]] = True
        temporal_test[ids[math.ceil(0.8 * len(ids)) :]] = True
    row, pred = score(
        RandomForestClassifier(n_estimators=100, random_state=SEED, n_jobs=-1),
        X[temporal_train], y[temporal_train], X[temporal_test], y[temporal_test],
        "within_recording_temporal_60_gap20_test20", "all_files",
    )
    results.append(row)
    ids = np.flatnonzero(temporal_test)
    pred.insert(0, "row_id", ids)
    pred.insert(1, "protocol", row["protocol"])
    predictions.append(pred)

    results_df = pd.DataFrame(results)
    results_df.to_csv(OUT / "rf_protocol_results.csv", index=False)
    pd.concat(predictions, ignore_index=True).to_csv(OUT / "rf_predictions.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})
    meta.to_csv(OUT / "window_manifest.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})
    pd.concat(representatives, ignore_index=True).to_csv(
        OUT / "representative_raw_6classes_30Hz_unloaded.csv.gz",
        index=False,
        compression={"method": "gzip", "mtime": 0},
    )

    full_bytes = sum(f["size"] for f in api["files"])
    csv_bytes = sum(f["size"] for f in csv_items)
    audit = {
        "dataset_id": DATASET_ID,
        "version": VERSION,
        "doi": api["doi"]["id"],
        "publish_date": api["publish_date"],
        "created_on": api["created_on"],
        "modified_on": api["modified_on"],
        "license": api["data_licence"],
        "official_files": len(api["files"]),
        "official_total_bytes": full_bytes,
        "downloaded_csv_files": len(csv_items),
        "downloaded_csv_bytes": csv_bytes,
        "all_csv_sha256_verified": True,
        "raw_rows": int(sum(item["rows"] for item in inventory)),
        "windows": len(meta),
        "window_samples": WINDOW,
        "step_samples": STEP,
        "random_test_windows_with_adjacent_training_window": leaked,
        "random_test_windows": len(test_idx),
        "random_adjacent_overlap_fraction": leaked / len(test_idx),
        "experimental_unit_warning": "one 15-minute recording per class×speed×load; windows are not independent experiments",
    }
    (OUT / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")

    source_rows = [
        ["dataset", "https://data.mendeley.com/datasets/rs4vz8n3t5/2", "10.17632/rs4vz8n3t5.2", "v2", "2026-06-30", "CC BY 4.0"],
        ["paper", "https://doi.org/10.1016/j.dib.2026.112916", "10.1016/j.dib.2026.112916", "Version of Record", "2026-06-01 online", "CC BY-NC 4.0"],
    ]
    with (OUT / "sources.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["kind", "url", "identifier", "version", "date", "license"])
        writer.writerows(source_rows)

    files = [p for p in sorted(OUT.iterdir()) if p.is_file() and p.name != "SHA256SUMS"]
    (OUT / "SHA256SUMS").write_text("".join(f"{sha256(p)}  {p.name}\n" for p in files), encoding="utf-8")
    print(results_df.to_string(index=False))
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
