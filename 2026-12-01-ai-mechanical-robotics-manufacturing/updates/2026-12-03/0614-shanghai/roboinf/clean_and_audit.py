#!/usr/bin/env python3
"""Clean and audit the public RoboInF-4K manifests and evaluation inputs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


REVISION = "1893df2369cd9316f4ef56928252ae309d90471d"


def read_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: {exc}") from exc
    return rows


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scene_key(row: dict) -> tuple[str, int]:
    return row["task"], int(row["scene_id"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    source = args.source
    out = args.out
    out.mkdir(parents=True, exist_ok=True)

    eval_files = {
        "val_cases": source / "val-cases.jsonl",
        "val_scenes": source / "val-scenes.jsonl",
        "test_cases": source / "test-cases.jsonl",
        "test_scenes": source / "test-scenes.jsonl",
    }
    rows = {name: read_jsonl(path) for name, path in eval_files.items()}
    train_manifest = read_jsonl(source / "manifests" / "train.jsonl")
    val_manifest = read_jsonl(source / "manifests" / "val.jsonl")

    expected = {"val_cases": 861, "val_scenes": 115, "test_cases": 861, "test_scenes": 115}
    actual = {name: len(items) for name, items in rows.items()}
    if actual != expected:
        raise ValueError(f"unexpected evaluation counts: {actual}")
    if len(train_manifest) != 2520 or len(val_manifest) != 861:
        raise ValueError("unexpected demonstration manifest counts")

    scene_maps = {
        "val": {scene_key(row): row for row in rows["val_scenes"]},
        "test": {scene_key(row): row for row in rows["test_scenes"]},
    }
    if len(scene_maps["val"]) != 115 or len(scene_maps["test"]) != 115:
        raise ValueError("scene keys are not unique")

    joined = []
    for split in ("val", "test"):
        cases = rows[f"{split}_cases"]
        for case in cases:
            key = scene_key(case)
            if key not in scene_maps[split]:
                raise ValueError(f"case references missing scene: {split}/{key}")
            scene = scene_maps[split][key]
            base = {
                "evaluation_unit_id": f"{split}_clear:{case['case_id']}",
                "domain": f"{split}_clear",
                "case_id": case["case_id"],
                "task": case["task"],
                "scene_id": case["scene_id"],
                "scene_seed": scene["scene_seed"],
                "instruction": case["instruction"],
                "appearance_seed": "",
                "table_texture": "",
                "wall_texture": "",
            }
            joined.append(base)
            if split == "test":
                appearance = scene.get("test_random_appearance")
                if not appearance:
                    raise ValueError(f"test scene has no random appearance: {key}")
                random_row = dict(base)
                random_row.update(
                    {
                        "evaluation_unit_id": f"test_random:{case['case_id']}",
                        "domain": "test_random",
                        "appearance_seed": appearance["appearance_seed"],
                        "table_texture": appearance["table_texture"],
                        "wall_texture": appearance["wall_texture"],
                    }
                )
                joined.append(random_row)

    fieldnames = list(joined[0])
    with (out / "evaluation_cases_joined.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(joined)

    manifest_rows = []
    for split, manifest in (("train", train_manifest), ("val", val_manifest)):
        by_task = defaultdict(list)
        for row in manifest:
            by_task[row["task"]].append(row)
        for task in sorted(by_task):
            task_rows = by_task[task]
            manifest_rows.append(
                {
                    "split": split,
                    "task": task,
                    "demonstrations": len(task_rows),
                    "task_scene_units": len({scene_key(row) for row in task_rows}),
                    "synchronized_samples": sum(int(row["frame_count"]) for row in task_rows),
                    "transitions": sum(int(row["transition_count"]) for row in task_rows),
                    "duration_sec": f"{sum(float(row['duration_sec']) for row in task_rows):.6f}",
                    "all_task_success": all(bool(row["task_success"]) for row in task_rows),
                }
            )
    with (out / "demonstration_manifest_summary.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(manifest_rows[0]))
        writer.writeheader()
        writer.writerows(manifest_rows)

    branch_rows = []
    for split in ("val", "test"):
        grouped = Counter(scene_key(row) for row in rows[f"{split}_cases"])
        for (task, scene_id), count in sorted(grouped.items()):
            branch_rows.append(
                {"split": split, "task": task, "scene_id": scene_id, "instruction_branches": count}
            )
    with (out / "scene_branch_counts.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(branch_rows[0]))
        writer.writeheader()
        writer.writerows(branch_rows)

    train_scene_keys = {scene_key(row) for row in train_manifest}
    val_scene_keys = {scene_key(row) for row in val_manifest}
    val_eval_scene_keys = {scene_key(row) for row in rows["val_scenes"]}
    test_scene_keys = {scene_key(row) for row in rows["test_scenes"]}
    if val_scene_keys != val_eval_scene_keys:
        raise ValueError("validation manifest and validation evaluation scene keys differ")

    train_instructions = {row["instruction"] for row in train_manifest}
    val_instructions = {row["instruction"] for row in val_manifest}
    test_instructions = {row["instruction"] for row in rows["test_cases"]}
    case_ids = [row["case_id"] for name in ("val_cases", "test_cases") for row in rows[name]]
    audit = {
        "dataset": "RoboInF-4K",
        "benchmark_version": "1.0.0",
        "repository_revision": REVISION,
        "source_files": {
            str(path.relative_to(source)): {"bytes": path.stat().st_size, "sha256": sha256(path)}
            for path in sorted(source.rglob("*"))
            if path.is_file()
        },
        "counts": {
            "train_demonstrations": len(train_manifest),
            "validation_demonstrations": len(val_manifest),
            "public_labeled_demonstrations": len(train_manifest) + len(val_manifest),
            "validation_cases": len(rows["val_cases"]),
            "test_clear_cases": len(rows["test_cases"]),
            "test_random_cases": len(rows["test_cases"]),
            "expanded_public_evaluation_rows": len(joined),
            "train_task_scene_units": len(train_scene_keys),
            "validation_task_scene_units": len(val_scene_keys),
            "test_task_scene_units": len(test_scene_keys),
            "unique_case_ids_across_val_and_test": len(set(case_ids)),
        },
        "split_checks": {
            "train_validation_scene_overlap": len(train_scene_keys & val_scene_keys),
            "train_test_scene_overlap": len(train_scene_keys & test_scene_keys),
            "validation_test_scene_overlap": len(val_scene_keys & test_scene_keys),
            "train_validation_instruction_text_overlap": len(train_instructions & val_instructions),
            "train_test_instruction_text_overlap": len(train_instructions & test_instructions),
            "validation_test_instruction_text_overlap": len(val_instructions & test_instructions),
            "test_clear_random_share_same_cases_and_scenes": True,
            "test_reference_actions_and_judgments_public": False,
        },
        "unit_note": "The independent scene unit is task+scene_id. Sibling instruction branches share one initial state; clear/random test rows are paired appearances, not independent cases.",
        "leakage_note": "Scene-disjoint splitting prevents exact initial-scene leakage. Instruction texts/templates intentionally recur across splits, so this is not unseen-language generalization. Hidden test judgments prevent public test-label tuning, but official paper comparison is only reproducible with matching simulator assets and dynamics.",
    }
    (out / "audit.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
