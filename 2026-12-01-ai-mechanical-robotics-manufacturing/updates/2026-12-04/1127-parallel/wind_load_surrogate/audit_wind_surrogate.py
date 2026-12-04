#!/usr/bin/env python3
import csv
import hashlib
import io
import json
import pickle
import zipfile
from pathlib import Path

import h5py
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent
SEL = ROOT / "selected"
BASE = SEL / "01_Main_recommended_surrogates" / "BasedOnDWM" / "SAWS4A_RATI_Yaw_PowerDemand"
TRAIN_H5 = SEL / "00_All_datasets_IEA_3400" / "IEA_3400 - Surrogate Training Validation Dataset_ Averaged Seeds.h5"
TEST_H5 = SEL / "00_All_datasets_IEA_3400" / "IEA_3400 - Farm Level Testing Dataset_ Averaged Seeds.h5"
INPUTS = ["SAWS_up", "SAWS_right", "SAWS_down", "SAWS_left", "RATI", "YawDemand", "PowerDemand"]
CHANNELS = ["DEL_BrProj", "DEL_ShProj", "DEL_YbProj", "DEL_TbProj"]


def load_frame(path):
    with h5py.File(path) as h:
        data = h["data"][:]
        cols = [x.decode() if isinstance(x, bytes) else x for x in h["data"].attrs["columns"]]
    return pd.DataFrame(data.T, columns=cols)


def dense_weights(model_path):
    with zipfile.ZipFile(model_path) as z:
        config = json.loads(z.read("config.json"))
        raw = z.read("model.weights.h5")
    dense = [x for x in config["config"]["layers"] if x["class_name"] == "Dense"]
    out = []
    with h5py.File(io.BytesIO(raw)) as h:
        for i, layer in enumerate(dense):
            group = "dense" if i == 0 else f"dense_{i}"
            out.append((
                h[f"layers/{group}/vars/0"][:],
                h[f"layers/{group}/vars/1"][:],
                layer["config"]["activation"],
            ))
    return out


def predict(model_path, x):
    z = x
    for kernel, bias, activation in dense_weights(model_path):
        z = z @ kernel + bias
        if activation == "tanh":
            z = np.tanh(z)
        elif activation != "linear":
            raise ValueError(activation)
    return z


def metrics(y, pred, normal_range):
    err = pred - y
    return {
        "rmse": float(np.sqrt(np.mean(err ** 2))),
        "mae": float(np.mean(np.abs(err))),
        "nrmse_percent": float(np.sqrt(np.mean(err ** 2)) / normal_range * 100),
        "r2": float(r2_score(y, pred)),
        "corr": float(np.corrcoef(y.ravel(), pred.ravel())[0, 1]),
    }


train = load_frame(TRAIN_H5)
test = load_frame(TEST_H5)
indices = np.arange(len(train))
train_idx, val_idx = train_test_split(indices, test_size=0.2, random_state=42, shuffle=True)
case_train = set(train.iloc[train_idx]["SimulationCase"])
case_val = set(train.iloc[val_idx]["SimulationCase"])
cross_cases = case_train & case_val
cross_rows_train = int(train.iloc[train_idx]["SimulationCase"].isin(cross_cases).sum())
cross_rows_val = int(train.iloc[val_idx]["SimulationCase"].isin(cross_cases).sum())

audit = {
    "training_validation_rows": len(train),
    "independent_simulation_cases": int(train["SimulationCase"].nunique()),
    "rows_per_case_counts": {str(k): int(v) for k, v in train.groupby("SimulationCase").size().value_counts().sort_index().items()},
    "split_seed": 42,
    "train_rows": len(train_idx),
    "validation_rows": len(val_idx),
    "train_cases": len(case_train),
    "validation_cases": len(case_val),
    "cross_split_simulation_cases": len(cross_cases),
    "cross_split_train_rows": cross_rows_train,
    "cross_split_validation_rows": cross_rows_val,
    "validation_rows_from_cross_split_cases": cross_rows_val / len(val_idx),
    "test_rows": len(test),
    "test_simulation_cases": int(test["SimulationCase"].nunique()),
    "test_turbines": int(test["WTNumber"].nunique()),
    "interpretation": "Published train/validation split is row-random after expanding each FAST.Farm operating case to three turbine rows. Shared SimulationCase groups cross the split, so validation is not simulation-case-disjoint. The 735-row five-turbine test is layout-disjoint but uses the same turbine, FAST.Farm and controller physics.",
}
(ROOT / "split_audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")

rng = np.random.default_rng(20261204)
representative = []
for split_name, frame, source_indices in [
    ("train", train.iloc[train_idx], train_idx),
    ("validation", train.iloc[val_idx], val_idx),
    ("independent_test", test, np.arange(len(test))),
]:
    chosen_positions = np.sort(rng.choice(len(frame), size=20, replace=False))
    selected = frame.iloc[chosen_positions].copy()
    selected.insert(0, "source_row_zero_based", np.asarray(source_indices)[chosen_positions])
    selected.insert(0, "published_split", split_name)
    representative.append(selected)
pd.concat(representative, ignore_index=True).to_csv(ROOT / "representative_rows_60.csv", index=False)

result_rows = []
for channel in CHANNELS:
    folder = BASE / channel
    scaler_x = joblib.load(folder / "scaler_X.pkl")
    scaler_y = joblib.load(folder / "scaler_y.pkl")
    normal_range = float(np.ptp(train.iloc[train_idx][channel].to_numpy()))
    for split_name, frame in [
        ("validation", train.iloc[val_idx]),
        ("independent_test", test),
    ]:
        x = scaler_x.transform(frame[INPUTS].to_numpy(dtype=float))
        pred = scaler_y.inverse_transform(predict(folder / "model.keras", x))
        y = frame[[channel]].to_numpy(dtype=float)
        result_rows.append({
            "channel": channel,
            "split": split_name,
            **metrics(y, pred, normal_range),
            "rows": len(frame),
        })

with (ROOT / "independent_test_metrics.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=result_rows[0].keys())
    writer.writeheader()
    writer.writerows(result_rows)

lines = []
for p in sorted(SEL.rglob("*")):
    if p.is_file():
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        lines.append(f"{h.hexdigest()}  {p.relative_to(ROOT)}")
(ROOT / "selected_SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")

candidate_lines = []
for p in sorted(ROOT.rglob("*")):
    if p.is_file() and p.name != "CANDIDATE_SHA256SUMS":
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        candidate_lines.append(f"{h.hexdigest()}  {p.relative_to(ROOT)}")
(ROOT / "CANDIDATE_SHA256SUMS").write_text("\n".join(candidate_lines) + "\n", encoding="utf-8")

print(json.dumps(audit, indent=2))
print(pd.DataFrame(result_rows).to_string(index=False))
