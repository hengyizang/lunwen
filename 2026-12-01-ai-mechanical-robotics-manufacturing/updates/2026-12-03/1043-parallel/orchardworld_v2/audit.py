#!/usr/bin/env python3
"""Audit OrchardWorld-Sim v2 prediction dumps without loading pickle objects."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
DUMPS = HERE / "prediction_subset"


def sha256(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


rows = []
idx_by_name: dict[str, set[int]] = {}
for path in sorted(DUMPS.glob("*.npz")):
    with np.load(path, allow_pickle=False) as data:
        assert "idx" in data.files
        idx = data["idx"].astype(np.int64)
        assert len(idx) == len(set(idx.tolist()))
        split = path.stem.split("__", 1)[1]
        rows.append(
            {
                "file": path.name,
                "split": split,
                "rows": len(idx),
                "idx_unique": len(set(idx.tolist())),
                "idx_min": int(idx.min()),
                "idx_max": int(idx.max()),
                "arrays": "|".join(data.files),
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            }
        )
        idx_by_name[path.name] = set(idx.tolist())

with (HERE / "prediction_subset_inventory.csv").open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

reference = {split: idx_by_name[f"full_s0__{split}.npz"] for split in ("val", "test", "cf")}
for split in ("val", "test", "cf"):
    for name, idx in idx_by_name.items():
        if name.endswith(f"__{split}.npz"):
            assert idx == reference[split], name

summary = {
    "release": "Zenodo record 24647511, rendered version v2",
    "publication_date": "2026-11-29",
    "official_prediction_archive_bytes": 62197760,
    "official_prediction_archive_md5": "3e90c30ff7a4b2aac9eb98b9d1f7e59f",
    "official_prediction_archive_sha256": "177e93be49de90467fdd7a38f5bcca670a87eca001f86bb6eac95e95975deefb",
    "subset_files": len(rows),
    "subset_split_file_counts": dict(Counter(row["split"] for row in rows)),
    "validation_rows": len(reference["val"]),
    "test_rows": len(reference["test"]),
    "counterfactual_rows": len(reference["cf"]),
    "validation_test_idx_overlap": len(reference["val"] & reference["test"]),
    "validation_counterfactual_idx_overlap": len(reference["val"] & reference["cf"]),
    "test_counterfactual_idx_overlap": len(reference["test"] & reference["cf"]),
    "scope_warning": (
        "The prediction dumps contain no procedural tree-seed field. They verify disjoint val/test idx sets, "
        "but cannot independently verify the publisher's claim that closed-loop evaluation used 16 unseen tree seeds. "
        "Counterfactual idx values are not treated as globally comparable because their target arrays differ for shared integers."
    ),
}
(HERE / "audit.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

manifest_rows = []
for path in sorted(HERE.rglob("*")):
    if path.is_file() and path.name != "SHA256SUMS" and "__pycache__" not in path.parts:
        manifest_rows.append(f"{sha256(path)}  {path.relative_to(HERE).as_posix()}\n")
(HERE / "SHA256SUMS").write_text("".join(manifest_rows), encoding="utf-8")
print(json.dumps(summary, indent=2))

