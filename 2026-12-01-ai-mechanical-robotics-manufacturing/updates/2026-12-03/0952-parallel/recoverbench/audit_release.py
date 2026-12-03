#!/usr/bin/env python3
"""Audit the pinned RecoverBench v1.2.0 scene archives and public indexes."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import tarfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
OUT = ROOT / "derived"

EXPECTED_ARCHIVES = {
    "eval_data.tar": "0c2e732286d623a4f437b55996a78f3e3c0d6260d093c839d2524dd65d2182b0",
    "training_scenes.tar": "ddac00ac207f02d6360fb8990ad9c22cc182c0d8b8e88f196859803c80b61740",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_scene_archive(path: Path, split: str) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with tarfile.open(path) as archive:
        members = {member.name: member for member in archive.getmembers()}
        npz_names = sorted(name for name in members if name.endswith(".npz"))
        json_names = sorted(
            name
            for name in members
            if name.endswith(".json")
            and str(Path(name).with_suffix(".npz")) in members
        )
        assert len(json_names) == len(npz_names)
        for json_name in json_names:
            npz_name = str(Path(json_name).with_suffix(".npz"))
            metadata = json.load(archive.extractfile(members[json_name]))
            npz_bytes = archive.extractfile(members[npz_name]).read()
            with np.load(io.BytesIO(npz_bytes), allow_pickle=False) as arrays:
                assert "post_sim_state" in arrays.files
                state = np.asarray(arrays["post_sim_state"], dtype=np.float64)
                state_digest = hashlib.sha256(
                    metadata["labels"]["subtype_id"].encode("utf-8")
                    + b"\0"
                    + metadata["env_fingerprint"]["env_name"].encode("utf-8")
                    + b"\0"
                    + state.tobytes(order="C")
                ).hexdigest()
            rows.append(
                {
                    "split": split,
                    "task": metadata["env_fingerprint"]["env_args"]["env_name"],
                    "scene_id": metadata["scene_id"],
                    "error_name": metadata["labels"]["error_name"],
                    "degree": metadata["labels"]["degree"],
                    "subtype": metadata["labels"]["subtype_id"],
                    "source_trajectory": metadata["dataset"]["trajectory_id"],
                    "source_demo_key": metadata["dataset"]["demo_key"],
                    "injection_step": metadata["injection_step"],
                    "state_length": state.size,
                    "state_sha256": state_digest,
                    "npz_sha256": hashlib.sha256(npz_bytes).hexdigest(),
                }
            )
    return rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for name, expected in EXPECTED_ARCHIVES.items():
        assert sha256(RAW / name) == expected, name

    evaluation = load_scene_archive(RAW / "eval_data.tar", "evaluation")
    training = load_scene_archive(RAW / "training_scenes.tar", "training")
    assert len(evaluation) == 1360
    assert len(training) == 5038

    eval_cells = Counter((row["task"], row["subtype"]) for row in evaluation)
    assert len(eval_cells) == 136
    assert set(eval_cells.values()) == {10}

    eval_ids = {row["scene_id"] for row in evaluation}
    train_ids = {row["scene_id"] for row in training}
    eval_states = {row["state_sha256"] for row in evaluation}
    train_states = {row["state_sha256"] for row in training}
    assert len(eval_ids) == len(evaluation)
    assert len(train_ids) == len(training)
    assert not eval_ids & train_ids
    assert not eval_states & train_states

    source_eval = defaultdict(int)
    source_train = defaultdict(int)
    for row in evaluation:
        source_eval[(row["task"], row["source_trajectory"])] += 1
    for row in training:
        source_train[(row["task"], row["source_trajectory"])] += 1

    overlap_sources = set(source_eval) & set(source_train)
    training_state_counts = Counter(row["state_sha256"] for row in training)
    duplicate_training_rows = [
        row for row in training if training_state_counts[row["state_sha256"]] > 1
    ]
    by_task = []
    tasks = sorted({row["task"] for row in evaluation + training})
    for task in tasks:
        eval_rows = [row for row in evaluation if row["task"] == task]
        train_rows = [row for row in training if row["task"] == task]
        eval_source_set = {(row["task"], row["source_trajectory"]) for row in eval_rows}
        train_source_set = {(row["task"], row["source_trajectory"]) for row in train_rows}
        by_task.append(
            {
                "task": task,
                "evaluation_scenes": len(eval_rows),
                "training_scenes": len(train_rows),
                "evaluation_source_trajectories": len(eval_source_set),
                "training_source_trajectories": len(train_source_set),
                "shared_source_trajectories": len(eval_source_set & train_source_set),
                "max_eval_scenes_per_source": max(source_eval[key] for key in eval_source_set),
                "max_train_scenes_per_source": max(source_train[key] for key in train_source_set),
            }
        )

    with (RAW / "recovery_demos.csv").open(newline="", encoding="utf-8") as source:
        recovery_rows = list(csv.DictReader(source))
    with (RAW / "mimicgen_generated.csv").open(newline="", encoding="utf-8") as source:
        generated_rows = list(csv.DictReader(source))
    archive_types = Counter(row["archive_member"].split("/", 1)[0] for row in recovery_rows)
    assert archive_types == Counter(
        {"recovery_demos_human": 973, "recovery_demos_augmented": 8957}
    )
    assert len(generated_rows) == 668
    assert len(recovery_rows) + len(generated_rows) == 10598

    write_csv(OUT / "scene_audit.csv", evaluation + training)
    write_csv(OUT / "duplicate_training_states.csv", duplicate_training_rows)
    write_csv(OUT / "source_reuse_by_task.csv", by_task)
    write_csv(
        OUT / "evaluation_cell_counts.csv",
        [
            {"task": task, "subtype": subtype, "scene_count": count}
            for (task, subtype), count in sorted(eval_cells.items())
        ],
    )

    summary = {
        "release": "v1.2.0",
        "evaluation_scenes": len(evaluation),
        "training_scenes": len(training),
        "evaluation_cells": len(eval_cells),
        "evaluation_scenes_per_cell": sorted(set(eval_cells.values())),
        "evaluation_unique_state_hashes": len(eval_states),
        "training_unique_state_hashes": len(train_states),
        "training_duplicate_state_rows": len(duplicate_training_rows),
        "training_duplicate_state_groups": sum(
            count > 1 for count in training_state_counts.values()
        ),
        "train_eval_shared_scene_ids": len(eval_ids & train_ids),
        "train_eval_shared_state_hashes": len(eval_states & train_states),
        "evaluation_source_trajectories": len(source_eval),
        "training_source_trajectories": len(source_train),
        "train_eval_shared_source_trajectories": len(overlap_sources),
        "human_recovery_demos": archive_types["recovery_demos_human"],
        "augmented_recovery_demos": archive_types["recovery_demos_augmented"],
        "mimicgen_generated_recovery_demos": len(generated_rows),
        "total_recovery_trajectories": len(recovery_rows) + len(generated_rows),
        "archive_sha256": {name: sha256(RAW / name) for name in EXPECTED_ARCHIVES},
    }
    (OUT / "audit_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
