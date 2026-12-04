#!/usr/bin/env python3
"""Audit the official 100k Robot40 train/validation/test CSV files."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "official_100k"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


sets = {}
files = {}
for split in ("train", "val", "test"):
    path = DATA / f"{split}_data.csv"
    counts = {"0": 0, "1": 0}
    rows = set()
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6", "isCollision"]:
            raise RuntimeError(f"unexpected schema in {path}: {reader.fieldnames}")
        for row in reader:
            key = tuple(row[name] for name in reader.fieldnames)
            rows.add(key)
            counts[row["isCollision"]] += 1
    sets[split] = rows
    files[split] = {
        "path": path.relative_to(HERE).as_posix(),
        "bytes": path.stat().st_size,
        "rows": sum(counts.values()),
        "unique_rows": len(rows),
        "label_counts": counts,
        "sha256": sha256(path),
    }

overlap = {
    "train_val": len(sets["train"] & sets["val"]),
    "train_test": len(sets["train"] & sets["test"]),
    "val_test": len(sets["val"] & sets["test"]),
}
summary = {
    "source": "https://doi.org/10.17632/5xkxwbc6wr.2",
    "dataset_version": 2,
    "license": "CC-BY-4.0",
    "variant": "Robot40 100k official pre-split files",
    "schema": ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6", "isCollision"],
    "units": {"joint1..joint6": "radians", "isCollision": "binary FCL label"},
    "files": files,
    "exact_row_overlap": overlap,
    "caveat": "row-iid split from one FCL simulator/CAD model; exact overlap=0 does not provide robot-, geometry-, or boundary-region-disjoint evaluation",
}
(HERE / "official_100k_audit.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
