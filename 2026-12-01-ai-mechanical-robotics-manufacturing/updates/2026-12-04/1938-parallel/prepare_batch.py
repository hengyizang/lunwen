#!/usr/bin/env python3
"""Build deterministic audit tables from the pinned source files in this batch."""

from __future__ import annotations

import csv
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent


def prepare_vla_replica() -> None:
    source = ROOT / "vla_replica"
    episodes = pd.read_parquet(source / "episodes.parquet")
    episodes = episodes.assign(task=episodes["tasks"].str[0])
    profile = (
        episodes.groupby("task", sort=True)
        .agg(
            episodes=("episode_index", "nunique"),
            frames=("length", "sum"),
            min_frames=("length", "min"),
            max_frames=("length", "max"),
            mean_frames=("length", "mean"),
        )
        .reset_index()
    )
    profile["duration_s"] = profile["frames"] / 30.0
    profile.to_csv(source / "task_profile.csv", index=False, float_format="%.6f")

    # The 243-row state/action representative is a frozen stratified extraction
    # from the pinned full-frame Parquet, whose official SHA is recorded in the
    # batch README. The full frame table remains at the official fixed revision.


if __name__ == "__main__":
    prepare_vla_replica()

