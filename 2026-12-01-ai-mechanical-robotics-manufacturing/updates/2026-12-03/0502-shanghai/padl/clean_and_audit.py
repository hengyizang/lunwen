#!/usr/bin/env python3
"""Validate and clean the official EWSHM PADL CSV release."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    root = args.root
    raw = root / "raw"
    cleaned = root / "cleaned"
    cleaned.mkdir(parents=True, exist_ok=True)

    api_files = json.loads((root / "official_file_api.json").read_text(encoding="utf-8"))
    inventory = []
    for item in api_files:
        details = item["content_details"]
        path = raw / item["filename"]
        actual = sha256(path)
        if path.stat().st_size != int(details["size"]):
            raise ValueError(f"size mismatch: {path.name}")
        if actual != details["sha256_hash"]:
            raise ValueError(f"SHA-256 mismatch: {path.name}")
        inventory.append({
            "filename": path.name,
            "file_id": item["id"],
            "bytes": path.stat().st_size,
            "platform_sha256": details["sha256_hash"],
            "local_sha256": actual,
            "created_date": details["created_date"],
            "download_url": details["download_url"],
        })
    pd.DataFrame(inventory).sort_values("filename").to_csv(
        root / "official_file_inventory.csv", index=False
    )

    loads = pd.read_csv(raw / "Section_21_loads.csv")
    responses = pd.read_csv(raw / "Section_21_acceleration-responses.csv")
    if loads.shape != (10_000, 7) or responses.shape != (10_000, 25):
        raise ValueError("unexpected load/response shape")
    load_time = loads.iloc[:, 0].to_numpy(dtype=float)
    response_time = responses.iloc[:, 0].to_numpy(dtype=float)
    if not np.array_equal(load_time, response_time):
        raise ValueError("load and response time grids differ")
    dt = np.diff(load_time)
    if not (np.isfinite(loads.to_numpy()).all() and np.isfinite(responses.to_numpy()).all()):
        raise ValueError("non-finite time-series value")

    summaries = []
    sample_rate = 1.0 / float(np.median(dt))
    for trial in range(1, 7):
        force = loads[f"load {trial} [N]"].to_numpy(dtype=float)
        active = np.flatnonzero(np.abs(force) > 1e-12)
        spectrum = np.fft.rfft(force - force.mean())
        freqs = np.fft.rfftfreq(force.size, d=float(np.median(dt)))
        dominant_index = int(np.argmax(np.abs(spectrum[1:])) + 1)
        response_columns = [f"load {trial} - floor {floor} [m/s2]" for floor in range(1, 5)]
        response_block = responses[response_columns].to_numpy(dtype=float)
        summaries.append({
            "trial": trial,
            "paper_split": "train" if trial == 4 else "test",
            "time_points": force.size,
            "time_start_s": float(load_time[0]),
            "time_end_s": float(load_time[-1]),
            "nominal_sample_rate_hz": 1000,
            "actual_sample_rate_hz": sample_rate,
            "load_min_n": float(force.min()),
            "load_max_n": float(force.max()),
            "load_peak_abs_n": float(np.abs(force).max()),
            "active_start_s": float(load_time[active[0]]),
            "active_end_s": float(load_time[active[-1]]),
            "fft_dominant_frequency_hz": float(freqs[dominant_index]),
            "response_peak_abs_m_s2": float(np.abs(response_block).max()),
        })
    pd.DataFrame(summaries).to_csv(cleaned / "trial_summary.csv", index=False)

    matrix_rows = []
    for matrix_name in ("mass", "damping", "stiffness"):
        path = raw / f"Section_21_{matrix_name}-matrix.csv"
        matrix = np.loadtxt(path, delimiter=",")
        if matrix.shape != (216, 216) or not np.isfinite(matrix).all():
            raise ValueError(f"invalid {matrix_name} matrix")
        symmetric = (matrix + matrix.T) / 2
        matrix_rows.append({
            "matrix": matrix_name,
            "rows": matrix.shape[0],
            "columns": matrix.shape[1],
            "rank": int(np.linalg.matrix_rank(matrix)),
            "max_symmetry_abs_error": float(np.max(np.abs(matrix - matrix.T))),
            "minimum_symmetric_eigenvalue": float(np.linalg.eigvalsh(symmetric).min()),
            "maximum_symmetric_eigenvalue": float(np.linalg.eigvalsh(symmetric).max()),
            "finite": True,
        })
    pd.DataFrame(matrix_rows).to_csv(cleaned / "matrix_audit.csv", index=False)

    loss_path = raw / "Section_22_training-loss.csv"
    r2_path = raw / "Section_22_meanR2-test.csv"
    with loss_path.open(newline="", encoding="utf-8") as handle:
        loss_rows = list(csv.reader(handle))
    with r2_path.open(newline="", encoding="utf-8") as handle:
        r2_rows = list(csv.reader(handle))
    if loss_rows[0] != ["PADL", "DL"] or len(loss_rows) != 101:
        raise ValueError("unexpected training-loss schema")
    # The official first row parses as ['PADL,DL"', 'FEM'] although its data rows
    # correctly contain three values. Repair only this known header defect.
    if r2_rows[0] != ['PADL,DL"', "FEM"] or len(r2_rows) != 101:
        raise ValueError(f"unexpected mean-R2 header: {r2_rows[0]}")
    losses = np.asarray([[float(x) for x in row] for row in loss_rows[1:]], dtype=float)
    r2 = np.asarray([[float(x) for x in row] for row in r2_rows[1:]], dtype=float)
    curves = pd.DataFrame({
        "source_row_index_0based": np.arange(100),
        "epoch_assumed_1based": np.arange(1, 101),
        "padl_training_loss": losses[:, 0],
        "dl_training_loss": losses[:, 1],
        "padl_mean_test_r2": r2[:, 0],
        "dl_mean_test_r2": r2[:, 1],
        "fem_mean_test_r2": r2[:, 2],
    })
    curves.to_csv(cleaned / "model_curves_clean.csv", index=False)

    audit = {
        "dataset_doi": "10.17632/xrxgpn9njw.1",
        "dataset_version": 1,
        "dataset_publish_date": "2026-10-20",
        "license": "CC BY 4.0",
        "official_files": len(inventory),
        "official_total_bytes": int(sum(x["bytes"] for x in inventory)),
        "finite_values": True,
        "time_points_per_trial": int(loads.shape[0]),
        "trial_count": 6,
        "training_trials": [4],
        "test_trials": [1, 2, 3, 5, 6],
        "time_start_s": float(load_time[0]),
        "time_end_s": float(load_time[-1]),
        "median_dt_s": float(np.median(dt)),
        "actual_sample_rate_hz": sample_rate,
        "nominal_paper_sample_rate_hz": 1000,
        "matrix_shape": [216, 216],
        "response_channels_per_trial": 4,
        "official_r2_header_defect": 'first row is "PADL,"DL","FEM" and parses into two fields',
        "curve_rows": 100,
        "epoch_mapping_note": "The release has 100 curve rows but no explicit epoch column; both zero-based row and assumed one-based epoch are retained.",
        "padl_final_mean_test_r2": float(r2[-1, 0]),
        "padl_peak_mean_test_r2": float(r2[:, 0].max()),
        "padl_peak_row_index_0based": int(r2[:, 0].argmax()),
        "dl_final_mean_test_r2": float(r2[-1, 1]),
        "dl_peak_mean_test_r2": float(r2[:, 1].max()),
        "dl_peak_row_index_0based": int(r2[:, 1].argmax()),
        "fem_mean_test_r2": float(r2[0, 2]),
        "evaluation_unit_warning": "Six simulated load histories, not 60,000 independent physical experiments.",
        "selection_warning": "The paper plots mean test R2 at every training epoch and then reports stopping at epoch 50; no validation trial or pre-registered stopping rule is disclosed.",
    }
    (cleaned / "audit.json").write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == "__main__":
    main()
