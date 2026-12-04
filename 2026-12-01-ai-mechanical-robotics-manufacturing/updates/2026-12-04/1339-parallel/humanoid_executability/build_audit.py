#!/usr/bin/env python3
"""Build deterministic, license-safe audit files from the official arXiv ancillary CSV."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path


def kappa(a: list[int], b: list[int]) -> float:
    n = len(a)
    agree = sum(x == y for x, y in zip(a, b)) / n
    pa = sum(a) / n
    pb = sum(b) / n
    expected = pa * pb + (1 - pa) * (1 - pb)
    return (agree - expected) / (1 - expected)


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("usage: build_audit.py OFFICIAL_ZIP OUT_DIR")
    archive = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(archive) as zf:
        infos = zf.infolist()
        member = "supplementary_material/data/per_motion.csv"
        rows = list(csv.DictReader(line.decode("utf-8") for line in zf.open(member)))
        inventory = [
            {
                "member": i.filename,
                "uncompressed_bytes": i.file_size,
                "compressed_bytes": i.compress_size,
                "crc32": f"{i.CRC:08x}",
            }
            for i in infos
            if not i.is_dir()
        ]

    with (out / "archive_inventory.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(inventory[0]))
        w.writeheader()
        w.writerows(inventory)

    strata: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        strata[(row["prompt_set"], row["generator"], row["flight_band"])].append(row)
    sample = []
    for key in sorted(strata):
        sample.extend(sorted(strata[key], key=lambda r: r["motion"])[:2])
    with (out / "per_motion_stratified_64.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(sample)

    by_text: dict[str, set[str]] = defaultdict(set)
    row_count_by_text_set: Counter[tuple[str, str]] = Counter()
    for row in rows:
        by_text[row["prompt"]].add(row["prompt_set"])
        row_count_by_text_set[(row["prompt"], row["prompt_set"])] += 1
    duplicates = []
    for text, sets in sorted(by_text.items()):
        if len(sets) > 1:
            duplicates.append(
                {
                    "prompt": text,
                    "prompt_sets": "|".join(sorted(sets)),
                    "phase2_rows": row_count_by_text_set[(text, "phase2")],
                    "jump_heavy_rows": row_count_by_text_set[(text, "jump_heavy")],
                    "risk_note": "exact text is treated as two groups because group key prefixes prompt_set",
                }
            )
    with (out / "cross_set_duplicate_prompts.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(duplicates[0]))
        w.writeheader()
        w.writerows(duplicates)

    pm = [int(r["protomotions_success"]) for r in rows]
    gmt = [int(r["gmt_success"]) for r in rows]
    bands = sorted({r["flight_band"] for r in rows})
    summary = {
        "source_archive": {
            "url": "https://arxiv.org/src/2612.00551v2/anc/supplementary_material.zip",
            "bytes": archive.stat().st_size,
            "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
            "members": len(inventory),
            "uncompressed_bytes": sum(i["uncompressed_bytes"] for i in inventory),
        },
        "per_motion": {
            "rows": len(rows),
            "columns": len(rows[0]),
            "unique_motion_ids": len({r["motion"] for r in rows}),
            "prompt_group_keys": len({(r["prompt_set"], r["prompt_id"]) for r in rows}),
            "unique_prompt_texts": len(by_text),
            "exact_prompt_texts_repeated_across_sets": len(duplicates),
            "sampling_seeds": dict(sorted(Counter(r["seed"] for r in rows).items())),
            "prompt_sets": dict(sorted(Counter(r["prompt_set"] for r in rows).items())),
            "generators": dict(sorted(Counter(r["generator"] for r in rows).items())),
            "flight_bands": dict(sorted(Counter(r["flight_band"] for r in rows).items())),
            "protomotions_successes": sum(pm),
            "gmt_successes": sum(gmt),
            "tracker_agreement": sum(x == y for x, y in zip(pm, gmt)) / len(rows),
            "cohen_kappa": kappa(pm, gmt),
            "success_rate_by_flight_band": {
                band: {
                    "n": sum(r["flight_band"] == band for r in rows),
                    "protomotions": sum(int(r["protomotions_success"]) for r in rows if r["flight_band"] == band)
                    / sum(r["flight_band"] == band for r in rows),
                    "gmt": sum(int(r["gmt_success"]) for r in rows if r["flight_band"] == band)
                    / sum(r["flight_band"] == band for r in rows),
                }
                for band in bands
            },
        },
        "representative_sample": {
            "rows": len(sample),
            "rule": "first two motion IDs in every prompt_set x generator x flight_band stratum",
            "strata": len(strata),
        },
        "leakage_boundary": {
            "primary_descriptive_metrics": "not a learned train/test task; repeated motions are clustered by prompt for uncertainty",
            "learned_predictor": "5-fold StratifiedGroupKFold, 5 repeats, group key prompt_set:prompt_id",
            "remaining_risk": "19 identical prompt texts occur in both prompt sets and are distinct groups; the feature-only predictor does not ingest text, but semantic duplicates may cross folds",
            "independent_unit": "495 prompt-set prompt groups, not 7,920 independent motions",
        },
    }
    (out / "audit_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
