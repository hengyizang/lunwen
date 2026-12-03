#!/usr/bin/env python3
"""Audit the fixed Robo-SWE release without redistributing upstream patches."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
REVISION = "bbc22b944fa353cdd5016d044b23b63d2af6329b"
EXPECTED = {
    "data__test.jsonl": "f83caf78867fd81c714342fc27c6196ddb2707ec0930149de84dbe4d0242de81",
    "results__complete-cycles.csv": "836bbe194ac7430b16ba915e72d02b18b0a35fb13c018493d79dbfb14e852628",
    "results__summary.json": "5d1db5818f07c13184bd671818070acf697c05719876964456f6d7537ad346a5",
    "LICENSE": "f20213eaf1f3368ccd675a488fc36bcb8cee46ec2c049c7172a56bd4097bdd02",
    "MANIFEST.json": "1d0b366c0a988bf36cb100512adf8ba33708daad8983f3c1f740c80ff38891fb",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def patch_stats(text: str) -> tuple[int, int, int]:
    added = sum(line.startswith("+") and not line.startswith("+++") for line in text.splitlines())
    deleted = sum(line.startswith("-") and not line.startswith("---") for line in text.splitlines())
    files = sum(line.startswith("diff --git ") for line in text.splitlines())
    return added, deleted, files


def main() -> None:
    for name, digest in EXPECTED.items():
        assert sha256(RAW / name) == digest, name

    tasks = [json.loads(line) for line in (RAW / "data__test.jsonl").read_text().splitlines()]
    assert len(tasks) == 236
    assert len({row["instance_id"] for row in tasks}) == 236
    assert len({row["repo"] for row in tasks}) == 28

    safe_rows = []
    for row in tasks:
        added, deleted, files = patch_stats(row["patch"])
        safe_rows.append(
            {
                "instance_id": row["instance_id"],
                "repo": row["repo"],
                "domain": row["domain"],
                "pull_request": row["pull_request"],
                "issue_url": row["issue_url"],
                "merged_at": row["merged_at"],
                "fail_to_pass_count": len(row["FAIL_TO_PASS"]),
                "pass_to_pass_count": len(row["PASS_TO_PASS"]),
                "patch_added_lines": added,
                "patch_deleted_lines": deleted,
                "patch_files": files,
                "automated_review": row["automated_review"],
                "license_labels": "|".join(row["source_license_labels"]),
                "commercial_notice": row["source_commercial_notice"],
            }
        )
    write_csv(ROOT / "task_index.csv", safe_rows)

    summaries = json.loads((RAW / "results__summary.json").read_text())
    assert sum(row["attempts"] for row in summaries) == 4248
    with (RAW / "results__complete-cycles.csv").open(newline="", encoding="utf-8") as stream:
        attempts = list(csv.DictReader(stream))
    assert len(attempts) == 4248
    assert all(sum(a["instance_id"] == task["instance_id"] for a in attempts) == 18 for task in tasks)
    write_csv(
        ROOT / "result_summary.csv",
        [
            {
                "setup": row["setup"],
                "complete_cycles": row["complete_cycles"],
                "attempts": row["attempts"],
                "resolved": row["resolved"],
                "mean_resolve_rate": row["mean_resolve_rate"],
                "mean_known_cost_usd": row["mean_known_cost_usd"],
            }
            for row in summaries
        ],
    )

    review = Counter(row["automated_review"] for row in tasks)
    repositories = Counter(row["repo"] for row in tasks)
    manifest = json.loads((RAW / "MANIFEST.json").read_text())
    assert manifest["tasks"] == 236 and manifest["repositories"] == 28
    audit = {
        "revision": REVISION,
        "tasks": len(tasks),
        "repositories": len(repositories),
        "domain_counts": Counter(row["domain"] for row in tasks),
        "merge_year_counts": Counter(row["merged_at"][:4] for row in tasks),
        "automated_review_counts": review,
        "not_clean_automated_review": len(tasks) - review["not_reviewed"],
        "commercial_notice_tasks": sum(row["source_commercial_notice"] for row in tasks),
        "top_five_repository_tasks": sum(count for _, count in repositories.most_common(5)),
        "fail_to_pass_tests": sum(len(row["FAIL_TO_PASS"]) for row in tasks),
        "pass_to_pass_tests": sum(len(row["PASS_TO_PASS"]) for row in tasks),
        "complete_cycle_attempts": len(attempts),
        "complete_cycles_per_task": 18,
        "complete_release_bytes": manifest["total_bytes"],
        "source_sha256": {name: sha256(RAW / name) for name in EXPECTED},
    }
    (ROOT / "audit.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
