#!/usr/bin/env python3
"""Check deterministic VLA audit tables retained in this batch."""

from __future__ import annotations

import csv
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent


def prepare_vla_replica() -> None:
    source = ROOT / "vla_replica"
    profile = pd.read_csv(source / "task_profile.csv")
    representative = pd.read_csv(source / "representative_frames_243.csv")
    assert len(profile) == 27 and int(profile["episodes"].sum()) == 501
    assert int(profile["frames"].sum()) == 266240
    assert len(representative) == 243


if __name__ == "__main__":
    prepare_vla_replica()

