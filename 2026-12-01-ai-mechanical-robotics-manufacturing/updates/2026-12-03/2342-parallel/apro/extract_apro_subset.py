#!/usr/bin/env python3
"""Audit the fixed APRO R1-1 parquet and extract a tiny, attributable sample."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

import pyarrow.parquet as pq


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "raw" / "R1-1.parquet"
DERIVED = HERE / "derived"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    if not SOURCE.exists():
        parts = sorted(SOURCE.parent.glob(SOURCE.name + ".part*"))
        if not parts:
            raise FileNotFoundError(f"missing {SOURCE} and its split parts")
        with SOURCE.open("wb") as output:
            for part in parts:
                with part.open("rb") as handle:
                    for block in iter(lambda: handle.read(1024 * 1024), b""):
                        output.write(block)
    DERIVED.mkdir(parents=True, exist_ok=True)
    table = pq.read_table(SOURCE)
    rows = table.to_pylist()

    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate APRO item ids")
    if len(rows) != 50 or {row["task"] for row in rows} != {"R1-1"}:
        raise ValueError("unexpected R1-1 task coverage")

    manifest = []
    for row in rows:
        manifest.append(
            {
                "id": row["id"],
                "task": row["task"],
                "difficulty": row["difficulty"],
                "answer": row["answer"],
                "step_count": len(row["steps"]),
                "image_count": len(row["images"]),
                "image_paths": [image["path"] for image in row["images"]],
            }
        )

    with (DERIVED / "r1_1_manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=manifest[0].keys())
        writer.writeheader()
        for row in manifest:
            writer.writerow({**row, "image_paths": json.dumps(row["image_paths"], ensure_ascii=False)})

    first = rows[0]
    sample_dir = DERIVED / "sample_R1-1_s001"
    sample_dir.mkdir(exist_ok=True)
    for image in first["images"]:
        target = sample_dir / image["path"]
        target.write_bytes(image["bytes"])

    sample_meta = {key: first[key] for key in ("id", "task", "difficulty", "answer", "steps")}
    (sample_dir / "metadata.json").write_text(
        json.dumps(sample_meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    inventory = {
        "source": "https://huggingface.co/datasets/Kyunnilee/APRO",
        "fixed_revision": "61aec21c9abb289e7da04ad11a7d67c245b57462",
        "license": "MIT",
        "file": "data/R1-1.parquet",
        "file_bytes": SOURCE.stat().st_size,
        "file_sha256": sha256(SOURCE),
        "rows": len(rows),
        "unique_ids": len(set(ids)),
        "task": "R1-1 Cup capacity",
        "difficulty_counts": dict(sorted(Counter(row["difficulty"] for row in rows).items())),
        "step_count_counts": dict(sorted(Counter(len(row["steps"]) for row in rows).items())),
        "image_count_counts": dict(sorted(Counter(len(row["images"]) for row in rows).items())),
        "representative_item": first["id"],
        "redistribution_scope": "complete R1-1 task parquet (50 of APRO's 480 evaluation items) plus one extracted item",
    }
    (DERIVED / "inventory.json").write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
