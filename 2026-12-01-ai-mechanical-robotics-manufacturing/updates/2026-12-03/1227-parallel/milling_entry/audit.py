#!/usr/bin/env python3
"""Independent structural, split and result audit for Mendeley y93db8mvhm v1."""

from __future__ import annotations

import hashlib
import json
import tempfile
import zipfile
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    with ExitStack() as stack:
        data = ROOT / "extracted"
        if not data.exists():
            temporary = Path(stack.enter_context(tempfile.TemporaryDirectory()))
            with zipfile.ZipFile(ROOT / "raw/Milling_Table11_Data_and_Code.zip") as archive:
                archive.extractall(temporary)
            data = temporary
        audit(data)


def audit(data: Path) -> None:
    recordings = pd.read_csv(data / "metadata/recordings.csv")
    folds = pd.read_csv(data / "metadata/outer_folds.csv")
    sources = pd.read_csv(data / "metadata/source_rows.csv")
    scores = pd.read_csv(data / "results/window_scores_64_120.csv")
    decisions = pd.read_csv(data / "results/out_of_fold_decisions.csv")

    assert len(recordings) == 54
    assert recordings["record_id"].is_unique
    assert set(folds["record_id"]) == set(recordings["record_id"])
    assert len(folds) == 54 * 3
    assert not folds.duplicated(["held_out_feed_mm_per_tooth", "record_id"]).any()

    file_hashes: dict[str, list[str]] = {}
    flattened = []
    for row in recordings.itertuples(index=False):
        path = data / row.csv_file
        frame = pd.read_csv(path)
        assert frame.shape == (1440, 7)
        assert np.array_equal(frame["sample_from_onset"].to_numpy(), np.arange(1440))
        assert np.isfinite(frame.iloc[:, 1:].to_numpy(float)).all()
        file_hashes.setdefault(sha256(path), []).append(path.name)
        values = frame.iloc[:, 1:].to_numpy(float)
        values = (values - values.mean(axis=0)) / (values.std(axis=0) + 1e-12)
        flattened.append(values.ravel())
    exact_duplicate_groups = [group for group in file_hashes.values() if len(group) > 1]
    assert not exact_duplicate_groups

    correlation = np.corrcoef(np.asarray(flattened))
    np.fill_diagonal(correlation, np.nan)
    left, right = np.unravel_index(np.nanargmax(correlation), correlation.shape)

    expected_test_counts = {0.075: 18, 0.1: 19, 0.15: 17}
    test_counts = (
        folds[folds["role"] == "test"]
        .groupby("held_out_feed_mm_per_tooth")["record_id"]
        .nunique()
        .to_dict()
    )
    assert test_counts == expected_test_counts
    for held_out, group in folds.groupby("held_out_feed_mm_per_tooth"):
        test_ids = set(group.loc[group.role == "test", "record_id"])
        train_ids = set(group.loc[group.role == "train", "record_id"])
        assert not test_ids & train_ids
        expected = set(recordings.loc[recordings.fz_mm_per_tooth == held_out, "record_id"])
        assert test_ids == expected

    assert sources["record_id"].nunique() == 54
    unique_source_fields = {
        column: int(sources[column].nunique())
        for column in [
            "source_run_id", "synchronization_run_id", "force_source_sha256",
            "synchronized_csv_sha256", "native_vibration_csv_sha256",
            "force_array_sha256", "vibration_array_sha256",
        ]
    }
    assert all(value == 54 for value in unique_source_fields.values())

    condition_counts = (
        recordings.groupby(["geometry", "ae_mm", "fz_mm_per_tooth"])
        .size().rename("recordings").reset_index()
    )
    full_cells = pd.MultiIndex.from_product(
        [sorted(recordings.geometry.unique()), sorted(recordings.ae_mm.unique()),
         sorted(recordings.fz_mm_per_tooth.unique())],
        names=["geometry", "ae_mm", "fz_mm_per_tooth"],
    )
    observed = condition_counts.set_index(["geometry", "ae_mm", "fz_mm_per_tooth"])["recordings"]
    all_cells = observed.reindex(full_cells, fill_value=0).reset_index()
    duplicate_cells = all_cells[all_cells.recordings > 1]
    missing_cells = all_cells[all_cells.recordings == 0]

    assert len(scores) == 654
    assert len(decisions) == 35316 == 654 * 54
    assert not decisions.duplicated(["model", "input", "window_ms_nominal", "record_id"]).any()
    joined = decisions.merge(
        recordings[["record_id", "fz_mm_per_tooth"]], on="record_id", validate="many_to_one"
    )
    assert np.allclose(joined.heldout_fz_mm_per_tooth, joined.fz_mm_per_tooth)
    rebuilt = (
        decisions.groupby(["model", "input", "window_ms_nominal"], as_index=False)
        .agg(n_recordings=("record_id", "size"), joint_correct=("joint_correct", "sum"))
    )
    checked = scores.merge(
        rebuilt, on=["model", "input", "window_ms_nominal"], suffixes=("_saved", "_rebuilt"),
        validate="one_to_one",
    )
    assert (checked.n_recordings_saved == checked.n_recordings_rebuilt).all()
    assert (checked.joint_correct_saved == checked.joint_correct_rebuilt).all()

    common = scores[scores.window_ms_nominal <= 96]
    paired = common.pivot_table(
        index=["model", "window_ms_nominal"], columns="input", values="joint_correct"
    )
    delta = paired["forces_plus_vibration"] - paired["forces"]
    modality = pd.DataFrame([{
        "paired_model_window_cells": int(len(delta)),
        "vibration_improves": int((delta > 0).sum()),
        "vibration_ties": int((delta == 0).sum()),
        "vibration_worsens": int((delta < 0).sum()),
        "mean_joint_correct_delta": float(delta.mean()),
    }])
    modality.to_csv(ROOT / "modality_pair_audit.csv", index=False)
    all_cells.to_csv(ROOT / "condition_cell_counts.csv", index=False)

    result = {
        "dataset": "10.17632/y93db8mvhm.1",
        "release_date": "2026-12-02",
        "recordings": 54,
        "samples_per_recording": 1440,
        "sample_rate_hz": 12000,
        "measured_channel_values": 54 * 1440 * 6,
        "outer_test_recordings_by_feed": {str(k): v for k, v in test_counts.items()},
        "train_test_record_id_overlap_each_fold": 0,
        "unique_source_fields": unique_source_fields,
        "exact_duplicate_recording_files": 0,
        "maximum_pairwise_standardized_waveform_correlation": float(correlation[left, right]),
        "maximum_correlation_record_ids": [int(left), int(right)],
        "full_factorial_cells": int(len(all_cells)),
        "duplicate_condition_cells": duplicate_cells.to_dict("records"),
        "missing_condition_cells": missing_cells.to_dict("records"),
        "reported_model_input_window_cells": 654,
        "out_of_fold_recording_decisions": 35316,
        "all_decision_heldout_feed_matches_recording_feed": True,
        "common_64_96_ms_modality_comparison": modality.iloc[0].to_dict(),
        "risk_note": (
            "Each model/input/window cell is evaluated on whole recordings from a held-out feed, and "
            "the documented recipe selection excludes that outer feed. Table 11 peaks and earliest "
            "threshold crossings are nevertheless selected descriptively after inspecting many outer "
            "test cells, so they are not a single sealed-duration estimate. The data do not hold out a "
            "new cutter specimen, machine, material batch or acquisition campaign."
        ),
    }
    (ROOT / "audit.json").write_text(json.dumps(result, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
