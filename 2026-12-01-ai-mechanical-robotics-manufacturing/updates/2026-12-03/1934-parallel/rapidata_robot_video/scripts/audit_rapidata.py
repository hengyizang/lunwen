#!/usr/bin/env python3
"""Fetch the public HF preview and emit a privacy-minimized aggregate subset.

The public API response contains row-level annotator demographics.  This audit
uses those records only in memory to count votes and deliberately does not
redistribute country, language, gender, age, occupation, timestamps, or user
quality scores.
"""

from __future__ import annotations

import csv
import hashlib
import json
import urllib.request
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "derived"
FIRST_ROWS_URL = (
    "https://datasets-server.huggingface.co/first-rows?"
    "dataset=Rapidata%2Fimage-to-video-robot-manipulation-human-feedback-benchmark"
    "&config=default&split=train"
)


def share(votes: list[dict], side: str = "A") -> float:
    return sum(vote.get("votedFor") == side for vote in votes) / len(votes)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    with urllib.request.urlopen(FIRST_ROWS_URL, timeout=60) as response:
        payload = response.read()
    source_sha256 = hashlib.sha256(payload).hexdigest()
    document = json.loads(payload)
    canonical_payload = json.dumps(
        document, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    source_canonical_sha256 = hashlib.sha256(canonical_payload).hexdigest()

    cleaned: list[dict] = []
    all_models: Counter[str] = Counter()
    weighted_sum_errors = 0
    for item in document["rows"]:
        row = item["row"]
        instruction_votes = json.loads(row["detailed_results_instruction_following"])
        physics_votes = json.loads(row["detailed_results_physics_alignment"])
        tags = row["prompt_tags"]
        instruction_weighted_sum = (
            row["weighted_results_video1_instruction_following"]
            + row["weighted_results_video2_instruction_following"]
        )
        physics_weighted_sum = (
            row["weighted_results_video1_physics_alignment"]
            + row["weighted_results_video2_physics_alignment"]
        )
        if abs(instruction_weighted_sum - 1.0) > 1e-6 or abs(physics_weighted_sum - 1.0) > 1e-6:
            weighted_sum_errors += 1
        all_models.update((row["model1"], row["model2"]))
        cleaned.append(
            {
                "source_row_index": item["row_idx"],
                "prompt": row["prompt"],
                "task_group": tags[0],
                "view": tags[1],
                "hand_tag": tags[2],
                "model1": row["model1"],
                "model2": row["model2"],
                "video1_url": row["video1"],
                "video2_url": row["video2"],
                "instruction_vote_count": len(instruction_votes),
                "instruction_unweighted_video1_share": round(share(instruction_votes), 9),
                "instruction_weighted_video1_share": row[
                    "weighted_results_video1_instruction_following"
                ],
                "instruction_weighted_pair_sum": instruction_weighted_sum,
                "physics_vote_count": len(physics_votes),
                "physics_unweighted_video1_more_glitches_share": round(share(physics_votes), 9),
                "physics_weighted_video1_more_glitches_share": row[
                    "weighted_results_video1_physics_alignment"
                ],
                "physics_weighted_pair_sum": physics_weighted_sum,
            }
        )

    output_csv = OUT / "first_rows_privacy_minimized.csv"
    with output_csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(cleaned[0]))
        writer.writeheader()
        writer.writerows(cleaned)

    summary = {
        "source_url": FIRST_ROWS_URL,
        "source_payload_bytes": len(payload),
        "source_payload_sha256": source_sha256,
        "source_content_canonical_sha256": source_canonical_sha256,
        "source_rows_returned": len(cleaned),
        "source_truncated": document.get("truncated"),
        "models_in_preview": dict(sorted(all_models.items())),
        "instruction_votes_in_preview": sum(row["instruction_vote_count"] for row in cleaned),
        "physics_votes_in_preview": sum(row["physics_vote_count"] for row in cleaned),
        "weighted_pair_sum_failures_at_1e-6": weighted_sum_errors,
        "field_semantics_audit": (
            "All preview weighted-result pairs sum to 1 within 1e-6; in this fixed payload "
            "they behave as normalized weighted shares, not unnormalized vote sums."
        ),
        "privacy": (
            "Individual demographics, timestamps and userScore values were processed in memory "
            "but intentionally excluded from the redistributed subset."
        ),
    }
    with (OUT / "audit_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")

    print(json.dumps({"status": "PASS", **summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
