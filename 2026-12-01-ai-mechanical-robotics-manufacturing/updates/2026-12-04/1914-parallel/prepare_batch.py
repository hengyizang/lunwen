#!/usr/bin/env python3
"""Create a privacy-minimized, policy-stratified RoboColosseum sample and profile."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "robocolosseum25k"
RAW = DATA / "so101_open_track_scores.parquet"
REVISION = "92ce78c1e34068547a8a7759736671081373316b"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


df = pd.read_parquet(RAW)

# Preserve evaluation outcomes and physical units, but omit free-text instructions,
# notes, scene strings, run identifiers and pseudonymous evaluator identifiers.
keep = [
    "episode_index", "policy", "model_kind", "model_name", "model_revision",
    "action_space", "control_hz", "created_at", "partial_success", "success",
    "preference", "result", "task_difficulty", "frames", "capture_span_s",
    "capture_time_in_pauses_over_1s", "faces_blurred_frames",
]

ordered = df.sort_values(["policy", "episode_index"])
sample = pd.concat(
    [ordered.groupby("policy", sort=True).head(5), ordered.groupby("policy", sort=True).tail(5)],
    ignore_index=True,
).sort_values(["policy", "episode_index"])
sample[keep].to_csv(DATA / "so101_representative_scores_120.csv", index=False)

valid_created = pd.to_datetime(df["created_at"], utc=True, errors="coerce")
profile = {
    "source_revision": REVISION,
    "source_file": "open-track/so101/meta/robocolosseum/episodes.parquet",
    "source_file_bytes": RAW.stat().st_size,
    "source_file_sha256": sha256(RAW),
    "rows": int(len(df)),
    "columns": int(len(df.columns)),
    "policy_count": int(df["policy"].nunique()),
    "model_kind_counts": {str(k): int(v) for k, v in df["model_kind"].value_counts().items()},
    "result_counts": {str(k): int(v) for k, v in df["result"].value_counts().items()},
    "success_counts": {str(k): int(v) for k, v in df["success"].value_counts().items()},
    "success_rate": float(df["success"].mean()),
    "median_partial_success": float(df["partial_success"].median()),
    "comparison_ids": int(df["comparison_id"].nunique()),
    "complete_pairs": int(df["opponent_episode_index"].notna().sum() // 2),
    "missing_opponent_rows": int(df["opponent_episode_index"].isna().sum()),
    "scene_labels": int(df["scene"].nunique()),
    "evaluator_ids": int(df["evaluator_id"].nunique()),
    "frame_rows": int(df["frames"].sum()),
    "created_at_min": valid_created.min().isoformat(),
    "created_at_max": valid_created.max().isoformat(),
    "representative_rows": int(len(sample)),
    "representative_selection": "per policy, five lowest and five highest episode_index rows",
    "privacy_minimization": "removed free-text instruction/note/scene and run/evaluator identifiers",
}
(DATA / "profile.json").write_text(
    json.dumps(profile, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

print(json.dumps(profile, ensure_ascii=False, indent=2))
