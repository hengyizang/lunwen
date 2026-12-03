#!/usr/bin/env python3
"""Independent structural and outcome audit for the compact VLA evidence package."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path


SUITES = ("goal", "long", "object", "spatial")
EXPECTED_CONFIGS = {
    "smolvla": ("base_s10_k1", "s3_k1", "joint_s4_k10"),
    "pi05": ("base_s10", "s1_masked_prefix"),
}
EXPECTED_RATES = {
    ("smolvla", "base_s10_k1"): 61.25,
    ("smolvla", "s3_k1"): 66.75,
    ("smolvla", "joint_s4_k10"): 64.125,
    ("pi05", "base_s10"): 89.25,
    ("pi05", "s1_masked_prefix"): 89.375,
}
STATE_LINE = re.compile(
    r"\[libero-state-map\] task_id=(\d+) seed=(\d+) init_state_id=(\d+)"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_cell(path: Path) -> tuple[int, int, int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    tasks = data["per_task"]
    outcomes = [bool(value) for task in tasks for value in task["metrics"]["successes"]]
    return len(tasks), len(outcomes), sum(outcomes)


def audit_representative(package: Path) -> tuple[dict, list[dict]]:
    root = package / "raw" / "representative" / "preregistered_5pp_ni"
    eval_paths = sorted(root.rglob("eval_info.json"))
    audit_paths = sorted(root.rglob("run_audit.log"))
    errors: list[str] = []
    rows: list[dict] = []
    expected_relpaths = {
        Path(model, block, config, suite, "eval_info.json")
        for model, configs in EXPECTED_CONFIGS.items()
        for block in ("b1", "b2")
        for config in configs
        for suite in SUITES
    }
    actual_relpaths = {path.relative_to(root) for path in eval_paths}
    if actual_relpaths != expected_relpaths:
        errors.append(
            f"eval path mismatch: missing={sorted(map(str, expected_relpaths-actual_relpaths))}; "
            f"extra={sorted(map(str, actual_relpaths-expected_relpaths))}"
        )

    for path in eval_paths:
        rel = path.relative_to(root)
        model, block, config, suite, _ = rel.parts
        n_tasks, n_episodes, successes = read_cell(path)
        if n_tasks != 10 or n_episodes != 100:
            errors.append(f"{rel}: expected 10 tasks/100 episodes, got {n_tasks}/{n_episodes}")
        log_path = path.with_name("run_audit.log")
        mappings = [
            tuple(map(int, match.groups()))
            for match in STATE_LINE.finditer(log_path.read_text(encoding="utf-8"))
        ]
        expected_offset = 10 if block == "b1" else 20
        expected_seed_base = 11000 if block == "b1" else 21000
        expected_mappings = {
            (task, expected_seed_base + episode, expected_offset + episode)
            for task in range(10)
            for episode in range(10)
        }
        if len(mappings) != 100 or set(mappings) != expected_mappings:
            errors.append(f"{log_path.relative_to(root)}: seed/state audit mismatch")
        rows.append(
            {
                "model": model,
                "block": block,
                "config": config,
                "suite": suite,
                "tasks": n_tasks,
                "episodes": n_episodes,
                "successes": successes,
                "success_pct": successes / n_episodes * 100,
                "eval_sha256": sha256(path),
                "audit_sha256": sha256(log_path),
            }
        )

    grouped: dict[tuple[str, str], dict[str, float | int]] = defaultdict(
        lambda: {"episodes": 0, "successes": 0}
    )
    for row in rows:
        key = (str(row["model"]), str(row["config"]))
        grouped[key]["episodes"] += int(row["episodes"])
        grouped[key]["successes"] += int(row["successes"])

    aggregate_rows: list[dict] = []
    for key in sorted(grouped):
        counts = grouped[key]
        rate = round(int(counts["successes"]) / int(counts["episodes"]) * 100, 6)
        expected = EXPECTED_RATES[key]
        if int(counts["episodes"]) != 800 or abs(rate - expected) > 1e-12:
            errors.append(
                f"{key}: expected 800 episodes/{expected}%, got "
                f"{counts['episodes']}/{rate}%"
            )
        aggregate_rows.append(
            {
                "model": key[0],
                "config": key[1],
                "blocks": "b1+b2",
                "episodes": int(counts["episodes"]),
                "successes": int(counts["successes"]),
                "success_pct": rate,
            }
        )

    overlap = json.loads(
        (package / "raw" / "reports" / "selection_overlap_posthoc_results.json").read_text(
            encoding="utf-8"
        )
    )
    selection_overlap = overlap["selection_grid_overlap"]
    if max(item["max_state_index"] for item in selection_overlap.values()) != 18:
        errors.append("unexpected exploratory-selection maximum state index")

    summary = {
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "representative": {
            "eval_info_files": len(eval_paths),
            "run_audit_files": len(audit_paths),
            "stored_episode_outcomes": sum(int(row["episodes"]) for row in rows),
            "coverage": "all original co-primary B1+B2 raw cells (five model/config aggregates)",
            "aggregate_results": aggregate_rows,
            "state_ranges": {"b1": "10-19", "b2": "20-29"},
            "selection_overlap": selection_overlap,
        },
    }
    return summary, rows


def audit_full_archive(full_root: Path) -> dict:
    files = sorted(path for path in full_root.rglob("*") if path.is_file())
    eval_paths = [path for path in files if path.name == "eval_info.json"]
    episode_count = 0
    for path in eval_paths:
        _, episodes, _ = read_cell(path)
        episode_count += episodes
    return {
        "root_name": full_root.name,
        "files": len(files),
        "unpacked_bytes": sum(path.stat().st_size for path in files),
        "eval_info_files": len(eval_paths),
        "stored_episode_outcomes": episode_count,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--package", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--full-root", type=Path)
    args = parser.parse_args()
    package = args.package.resolve()
    derived = package / "derived"
    derived.mkdir(exist_ok=True)

    summary, cell_rows = audit_representative(package)
    if args.full_root:
        summary["full_archive"] = audit_full_archive(args.full_root.resolve())

    with (derived / "representative_cells.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(cell_rows[0]))
        writer.writeheader()
        writer.writerows(cell_rows)
    aggregate_rows = summary["representative"]["aggregate_results"]
    with (derived / "primary_results.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(aggregate_rows[0]))
        writer.writeheader()
        writer.writerows(aggregate_rows)
    (derived / "audit_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
