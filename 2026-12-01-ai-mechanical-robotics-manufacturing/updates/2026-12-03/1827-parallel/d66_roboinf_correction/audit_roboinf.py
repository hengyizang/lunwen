#!/usr/bin/env python3
"""Audit the small, public RoboInF-4K index/evaluation release.

This script deliberately reads only the fixed-revision files copied under raw/.
It does not require or infer withheld test labels, expert trajectories, or results.
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
OUT = ROOT / "derived"


def rows(relpath: str) -> list[dict]:
    path = RAW / relpath
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def task_scene(row: dict) -> tuple[str, int]:
    return row["task"], int(row["scene_id"])


def main() -> None:
    OUT.mkdir(exist_ok=True)
    train = rows("manifests/train.jsonl.gz")
    val = rows("manifests/val.jsonl")
    val_cases = rows("evaluation/val-cases.jsonl")
    val_scenes = rows("evaluation/val-scenes.jsonl")
    test_cases = rows("evaluation/test-cases.jsonl")
    test_scenes = rows("evaluation/test-scenes.jsonl")

    split_rows = {
        "train_manifest": train,
        "val_manifest": val,
        "val_cases": val_cases,
        "val_scenes": val_scenes,
        "test_cases": test_cases,
        "test_scenes": test_scenes,
    }

    split_counts: list[dict] = []
    for split, data in split_rows.items():
        by_task = Counter(row["task"] for row in data)
        for task in sorted(by_task):
            task_rows = [r for r in data if r["task"] == task]
            split_counts.append(
                {
                    "split_table": split,
                    "task": task,
                    "rows": len(task_rows),
                    "unique_task_scene_pairs": len({task_scene(r) for r in task_rows}),
                    "unique_instructions": len({r.get("instruction") for r in task_rows if "instruction" in r}),
                }
            )

    scene_sets = {
        "train": {task_scene(r) for r in train},
        "val": {task_scene(r) for r in val},
        "test": {task_scene(r) for r in test_cases},
    }
    overlaps = []
    for left, right in (("train", "val"), ("train", "test"), ("val", "test")):
        shared = sorted(scene_sets[left] & scene_sets[right])
        overlaps.append(
            {
                "left": left,
                "right": right,
                "shared_task_scene_pairs": len(shared),
                "examples": json.dumps(shared[:10], ensure_ascii=False),
            }
        )

    val_manifest_keys = Counter((r["task"], r["scene_id"], r["instruction"]) for r in val)
    val_case_keys = Counter((r["task"], r["scene_id"], r["instruction"]) for r in val_cases)
    val_alignment = {
        "manifest_rows": len(val),
        "case_rows": len(val_cases),
        "exact_multiset_match_on_task_scene_instruction": val_manifest_keys == val_case_keys,
        "only_in_manifest": sum((val_manifest_keys - val_case_keys).values()),
        "only_in_cases": sum((val_case_keys - val_manifest_keys).values()),
    }

    test_scene_keys = {task_scene(r) for r in test_scenes}
    test_case_scene_keys = {task_scene(r) for r in test_cases}
    random_specs = [r.get("test_random_appearance") for r in test_scenes]
    branch_counts = Counter(Counter(task_scene(r) for r in test_cases).values())

    manifest_stats = {}
    for split, data in (("train", train), ("val", val)):
        manifest_stats[split] = {
            "episodes": len(data),
            "unique_task_scene_pairs": len({task_scene(r) for r in data}),
            "sample_times": sum(int(r["frame_count"]) for r in data),
            "transitions": sum(int(r["transition_count"]) for r in data),
            "synchronized_rgb_images_4_views": 4 * sum(int(r["frame_count"]) for r in data),
            "physical_time_valid_false": sum(not bool(r["physical_time_valid"]) for r in data),
            "task_success_false": sum(not bool(r["task_success"]) for r in data),
            "duration_sec_sum": sum(float(r["duration_sec"]) for r in data),
        }

    api = json.loads((RAW / "hf_api.json").read_text(encoding="utf-8"))
    audit = {
        "dataset": "JGuo666/RoboInF-4K",
        "fixed_revision": api["sha"],
        "created_at": api.get("createdAt"),
        "last_modified": api.get("lastModified"),
        "used_storage_bytes": api.get("usedStorage"),
        "manifest_stats": manifest_stats,
        "public_labeled_demonstrations": len(train) + len(val),
        "benchmark_4k_case_total_train_val_clear_test": len(train) + len(val) + len(test_cases),
        "scene_overlap": overlaps,
        "validation_alignment": val_alignment,
        "test_release": {
            "cases": len(test_cases),
            "unique_case_ids": len({r["case_id"] for r in test_cases}),
            "unique_task_scene_pairs": len(test_case_scene_keys),
            "scene_table_rows": len(test_scenes),
            "scene_table_exactly_covers_case_scenes": test_scene_keys == test_case_scene_keys,
            "scene_rows_with_random_appearance_spec": sum(spec is not None for spec in random_specs),
            "branch_count_distribution_across_scenes": dict(sorted(branch_counts.items())),
            "clear_and_random_share_case_table": True,
            "reason": "The release has one test case table. Each test scene row carries the alternate appearance specification used for test_random.",
        },
        "withheld_test_fields_confirmed_absent": {
            name: all(
                key not in row
                for row in test_cases
                for key in ("action", "actions", "label", "task_success", "joint_success", "trajectory", "result")
            )
            for name in ("test_cases",)
        },
    }

    subset_dir = ROOT / "subset" / "open_laptop_val_episode_0000441"
    if subset_dir.exists():
        import h5py

        header = json.loads((subset_dir / "episode.json").read_text(encoding="utf-8"))
        with gzip.open(subset_dir / "annotations.json.gz", "rt", encoding="utf-8") as handle:
            annotations = json.load(handle)
        datasets: list[dict] = []
        with h5py.File(subset_dir / "trajectory.hdf5", "r") as h5:
            def visit(name: str, obj: object) -> None:
                if isinstance(obj, h5py.Dataset):
                    datasets.append(
                        {
                            "path": name,
                            "shape": list(obj.shape),
                            "dtype": str(obj.dtype),
                        }
                    )

            h5.visititems(visit)
            time_length = len(h5["time/frame_index"])
            transition_length = len(h5["time/action_frame_index"])
            h5_instruction = h5["instructions"][()]
            if isinstance(h5_instruction, bytes):
                h5_instruction = h5_instruction.decode("utf-8")
        audit["representative_subset"] = {
            "episode_uid": header["episode_uid"],
            "source_shard": "data/open_laptop/val-000.tar",
            "source_shard_sha256": "cab9a9b3728861159f3b47a61cdb6d86f9191936d5a0bae14f6fab85957de29d",
            "source_shard_official_sha256_match_at_extraction": True,
            "source_shard_retained_in_compact_package": False,
            "scene_id": header["scene_id"],
            "instruction": header["instruction"],
            "control_spec": header["control_spec"],
            "frame_count": header["frame_count"],
            "transition_count": header["transition_count"],
            "hdf5_time_length_matches_header": time_length == header["frame_count"],
            "hdf5_transition_length_matches_header": transition_length == header["transition_count"],
            "hdf5_instruction_matches_header": h5_instruction == header["instruction"],
            "annotation_actor_count": len(annotations.get("actors", {})),
            "annotation_point_id_count": len(annotations.get("point_ids", [])),
            "annotation_field_names": sorted(annotations.get("fields", {})),
            "hdf5_dataset_count": len(datasets),
        }
        with (OUT / "subset_hdf5_inventory.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["path", "shape", "dtype"])
            writer.writeheader()
            writer.writerows({**row, "shape": json.dumps(row["shape"])} for row in datasets)

    with (OUT / "audit_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")

    for filename, data, fields in (
        ("split_counts.csv", split_counts, ["split_table", "task", "rows", "unique_task_scene_pairs", "unique_instructions"]),
        ("scene_overlap.csv", overlaps, ["left", "right", "shared_task_scene_pairs", "examples"]),
    ):
        with (OUT / filename).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data)

    checksums = []
    for path in sorted(RAW.rglob("*")):
        if path.is_file():
            checksums.append({"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size, "sha256": sha256(path)})
    with (OUT / "source_manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "bytes", "sha256"])
        writer.writeheader()
        writer.writerows(checksums)


if __name__ == "__main__":
    main()
