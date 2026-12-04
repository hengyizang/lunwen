#!/usr/bin/env python3
"""Independent checks for Zenodo record 24503848's serialized result tables."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from sklearn.metrics import f1_score, roc_auc_score


BASE = Path(__file__).resolve().parent
ROOT = BASE / "representative_data"


def data_path(nested: str, flat: str) -> Path:
    """Use the compact delivery layout, with fallback to the source ZIP layout."""
    candidate = ROOT / flat
    if candidate.exists():
        return candidate
    return BASE / "extracted" / nested


def metric_block(frame: pd.DataFrame) -> dict[str, float | int]:
    return {
        "n_records": int(len(frame)),
        "n_unique_records": int(frame["record_id"].nunique()),
        "roc_auc": float(roc_auc_score(frame["true_label"], frame["used_score"])),
        "macro_f1": float(f1_score(frame["true_label"], frame["predicted"], average="macro")),
        "correct": int((frame["true_label"] == frame["predicted"]).sum()),
    }


def main() -> None:
    target = pd.read_csv(
        data_path("07_ottawa_exploratory/ottawa_record_predictions.csv", "ottawa_record_predictions.csv"),
        float_precision="round_trip",
    )
    splits = pd.read_csv(data_path("03_source_cv/source_group_splits.csv", "source_group_splits.csv"))

    key_cols = ["arm", "model", "decision", "record_id"]
    assert not target.duplicated(key_cols).any()
    assert set(target["target_used_for_training"].astype(str).str.lower()) == {"false"}
    assert set(target["target_status"]) == {"EXPLORATORY", "EXPLORATORY_OOD_CONTROL"}
    assert target.groupby(["arm", "model", "decision"])["record_id"].nunique().eq(32).all()
    assert target["record_id"].nunique() == 32
    assert set(target["true_label"].value_counts().to_dict().keys()) == {0, 1}

    # The held-out target actually represents two physical motors/classes; the
    # 32 recordings are not 32 independent motors.
    assert sorted(target["true_label"].value_counts().unique()) == [3600]

    leakage_checks = []
    for fold, part in splits.groupby("outer_fold"):
        train_groups = set(part.loc[part.role == "train", "group"])
        test_groups = set(part.loc[part.role == "test", "group"])
        overlap = sorted(train_groups & test_groups)
        assert not overlap
        leakage_checks.append(
            {
                "outer_fold": int(fold),
                "train_group_count": len(train_groups),
                "test_group_count": len(test_groups),
                "train_test_group_overlap": overlap,
            }
        )

    checks = {}
    selections = {
        "table07_primary_raw_050": ("T0__GAIN_INVARIANT_16", "SNN_PHYS", "K0_RAW_050"),
        "table07_primary_raw_source_threshold": ("T0__GAIN_INVARIANT_16", "SNN_PHYS", "K1_RAW_SRC_BA"),
        "table08_extra_trees_raw_source_threshold": ("T2__GAIN_INVARIANT_16", "ET_CONTINUOUS", "K1_RAW_SRC_BA"),
        "table06_physical_time_snn": ("T0__GAIN_SHAPE_9", "SNN_PHYS", "K0_RAW_050"),
        "table06_continuous_extra_trees": ("T0__GAIN_SHAPE_9", "ET_CONTINUOUS", "K0_RAW_050"),
    }
    for name, (arm, model, decision) in selections.items():
        frame = target[(target.arm == arm) & (target.model == model) & (target.decision == decision)]
        assert len(frame) == 32
        checks[name] = metric_block(frame)

    expected = {
        "table07_primary_raw_050": (0.728515625, 0.6101882613510521, 21),
        "table07_primary_raw_source_threshold": (0.728515625, 0.7702564102564102, 25),
        "table08_extra_trees_raw_source_threshold": (0.9921875, 0.9687194525904204, 31),
        "table06_physical_time_snn": (0.9765625, 0.8745098039215686, 28),
        "table06_continuous_extra_trees": (0.98046875, 0.9061583577712610, 29),
    }
    for name, (auc, macro_f1, correct) in expected.items():
        observed = checks[name]
        assert abs(observed["roc_auc"] - auc) < 1e-12
        assert abs(observed["macro_f1"] - macro_f1) < 1e-12
        assert observed["correct"] == correct

    report = {
        "status": "PASS",
        "serialized_target_rows": int(len(target)),
        "target_recordings": int(target.record_id.nunique()),
        "target_rows_per_class_across_all_225_model_rule_groups": target.true_label.value_counts().sort_index().to_dict(),
        "source_split_rows": int(len(splits)),
        "outer_group_disjointness": leakage_checks,
        "recomputed_metrics": checks,
        "important_boundary": (
            "Ottawa results are exploratory recording-level transfer results from two physical motors/classes; "
            "they are not independent validation on 32 motors, and target labels were used for evaluation."
        ),
    }
    out = Path(__file__).resolve().parent / "audit_report.json"
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
