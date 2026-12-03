#!/usr/bin/env python3
"""Audit the official Machines 2026 AI4I supplement without loading pickle files."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "official" / "data" / "predictive_maintenance.csv"
SUMMARY = ROOT / "official" / "results" / "summary.txt"
DERIVED = ROOT / "derived"
T, H = 10, 1


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def split_indices(n_rows: int, kind: str):
    starts = np.arange(n_rows - T - H + 1)
    targets = starts + T - 1 + H
    n = len(starts)
    n_tr, n_va = int(0.70 * n), int(0.15 * n)
    if kind == "chrono":
        gap = T + H - 1
        tr = np.arange(0, n_tr)
        va = np.arange(n_tr + gap, n_tr + n_va)
        te = np.arange(n_tr + n_va + gap, n)
    else:
        p = np.random.default_rng(42).permutation(n)
        tr, va, te = p[:n_tr], p[n_tr:n_tr + n_va], p[n_tr + n_va:]
    return starts, targets, tr, va, te


def covered_rows(starts: np.ndarray, positions: np.ndarray) -> set[int]:
    return {int(row) for p in positions for row in range(int(starts[p]), int(starts[p]) + T + H)}


def lr_reproduction(data: pd.DataFrame, kind: str) -> dict[str, float]:
    air = data["Air temperature"].to_numpy()
    proc = data["Process temperature"].to_numpy()
    exo = np.column_stack([
        air,
        data["Rotational speed"].to_numpy(),
        data["Torque"].to_numpy(),
        data["Tool wear"].to_numpy(),
    ])
    typ = data["Type"].map({"L": 0, "M": 1, "H": 2}).to_numpy()
    onehot = np.eye(3)[typ]
    starts, targets, tr, va, te = split_indices(len(data), kind)
    train_rows = np.unique((starts[tr][:, None] + np.arange(T + H)).ravel())
    mu, sd = exo[train_rows].mean(0), exo[train_rows].std(0)
    ymu, ysd = proc[train_rows].mean(), proc[train_rows].std()
    z = np.column_stack([(exo - mu) / sd, onehot])
    windows = np.stack([z[s:s + T] for s in starts]).reshape(len(starts), -1)
    y = (proc[targets] - ymu) / ysd
    # The paper selects deep models with the validation block, but refits
    # deterministic tabular baselines on train+validation before final testing
    # (official analyze.py::refit_tabular).  Reproduce that stated protocol.
    train_validation = np.concatenate([tr, va])
    model = LinearRegression().fit(windows[train_validation], y[train_validation])
    pred = model.predict(windows[te]) * ysd + ymu
    truth = proc[targets[te]]
    error = truth - pred
    return {
        "mae_K": float(np.mean(np.abs(error))),
        "rmse_K": float(np.sqrt(np.mean(error ** 2))),
        "r2": float(1 - np.sum(error ** 2) / np.sum((truth - truth.mean()) ** 2)),
    }


def main() -> None:
    DERIVED.mkdir(exist_ok=True)
    data = pd.read_csv(DATA)
    paper = json.loads(SUMMARY.read_text(encoding="utf-8"), parse_constant=lambda _: None)

    split_audit = []
    for kind in ("chrono", "random"):
        starts, targets, tr, va, te = split_indices(len(data), kind)
        row_sets = {name: covered_rows(starts, pos) for name, pos in (("train", tr), ("validation", va), ("test", te))}
        test_overlaps_train = sum(
            bool(set(range(int(starts[p]), int(starts[p]) + T + H)) & row_sets["train"])
            for p in te
        )
        split_audit.append({
            "protocol": kind,
            "train_windows": len(tr),
            "validation_windows": len(va),
            "test_windows": len(te),
            "train_validation_shared_records": len(row_sets["train"] & row_sets["validation"]),
            "train_test_shared_records": len(row_sets["train"] & row_sets["test"]),
            "validation_test_shared_records": len(row_sets["validation"] & row_sets["test"]),
            "test_windows_sharing_any_record_with_train": test_overlaps_train,
            "test_target_first": int(targets[te].min()),
            "test_target_last": int(targets[te].max()),
        })

    with (DERIVED / "split_audit.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=split_audit[0])
        writer.writeheader()
        writer.writerows(split_audit)

    rows = []
    for section, protocol in (("exo_random", "random"), ("exo_chrono", "chronological_purged")):
        for row in paper[section]["rows"]:
            rows.append({
                "setting": "soft_sensing_exogenous",
                "protocol": protocol,
                "model": row["model"],
                "mae_K": row["MAE"],
                "rmse_K": row["RMSE"],
                "r2": row["R2"],
                "seed_sd_r2": (row.get("sd") or {}).get("R2"),
            })
    with (DERIVED / "paper_results.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

    reproduced = {
        "random": lr_reproduction(data, "random"),
        "chronological_purged": lr_reproduction(data, "chrono"),
    }
    publisher_lr = {}
    for protocol, section in (("random", "exo_random"), ("chronological_purged", "exo_chrono")):
        expected = next(row for row in paper[section]["rows"] if row["model"] == "LR (10-step window)")
        publisher_lr[protocol] = {
            "mae_K": expected["MAE"],
            "rmse_K": expected["RMSE"],
            "r2": expected["R2"],
            "absolute_delta": {
                "mae_K": abs(reproduced[protocol]["mae_K"] - expected["MAE"]),
                "rmse_K": abs(reproduced[protocol]["rmse_K"] - expected["RMSE"]),
                "r2": abs(reproduced[protocol]["r2"] - expected["R2"]),
            },
        }
        if max(publisher_lr[protocol]["absolute_delta"].values()) > 1e-12:
            raise RuntimeError(f"LR reproduction does not match publisher summary: {protocol}")

    report = {
        "dataset_rows": len(data),
        "dataset_columns": len(data.columns),
        "csv_bytes": DATA.stat().st_size,
        "csv_sha256": sha256(DATA),
        "process_temperature_lag1_correlation": float(pd.Series(data["Process temperature"]).autocorr(1)),
        "air_temperature_lag1_correlation": float(pd.Series(data["Air temperature"]).autocorr(1)),
        "split_audit": split_audit,
        "independent_linear_window_reproduction": reproduced,
        "comparison_to_publisher_lr": publisher_lr,
        "paper_summary_file_sha256": sha256(SUMMARY),
        "paper_result_sections": sorted(paper),
    }
    (DERIVED / "audit_summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
