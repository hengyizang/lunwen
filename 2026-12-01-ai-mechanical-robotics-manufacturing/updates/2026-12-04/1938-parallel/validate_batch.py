#!/usr/bin/env python3
"""Check pinned-source identities and the deterministic tables in this batch."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent


def main() -> None:
    vla = ROOT / "vla_replica"
    api = json.loads((vla / "hf_api_snapshot.json").read_text())
    assert api["sha"] == "479d4565a6f21bfb8813ad97354227be1aab63f2"
    assert api["usedStorage"] == 1970280344
    info = json.loads((vla / "info.json").read_text())
    assert info["total_episodes"] == 501
    assert info["total_frames"] == 266240
    assert len(pd.read_csv(vla / "task_profile.csv")) == 27
    assert len(pd.read_csv(vla / "representative_frames_243.csv")) == 243

    ev = ROOT / "ev_traction"
    metadata = pd.read_csv(ev / "Dataset_Metadata.csv")
    assert len(metadata) == 382
    assert metadata["FaultClass"].nunique() == 7
    assert metadata["DatasetSplit"].value_counts().to_dict() == {"Train": 268, "Test": 114}
    results = pd.read_csv(ev / "baseline_results_7class.csv")
    fixed = results.query("protocol == 'fixed' and features == 'both68' and model == 'RF500'")
    assert abs(float(fixed.iloc[0]["macro_f1"]) - 0.9589813695076853) < 1e-12

    print("validated: D217/P205 and D218 source snapshots and derived tables")


if __name__ == "__main__":
    main()

