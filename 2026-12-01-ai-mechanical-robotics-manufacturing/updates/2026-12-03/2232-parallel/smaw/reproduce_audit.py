#!/usr/bin/env python3
"""Recompute the SMAW file counts and acquisition-level leakage audit."""

from __future__ import annotations

import hashlib
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ACQUISITION = re.compile(r"\d{8}_\d{6}")


def load(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


folders = load(ROOT / "folders.json")
folder_by_id = {item["id"]: item for item in folders}
files = []
with zipfile.ZipFile(ROOT / "official_metadata_and_annotations.zip") as archive:
    inventory_names = sorted(
        name for name in archive.namelist()
        if name.startswith("inventory_all/") and name.endswith(".json")
    )
    for name in inventory_names:
        files.extend(json.loads(archive.read(name)))

jpeg_rows = []
for item in files:
    if not item["filename"].lower().endswith(".jpg"):
        continue
    folder = folder_by_id[item["folder_id"]]
    if folder["name"] == "test":
        split = "test"
    elif folder["name"] == "images":
        split = folder_by_id[folder["parent_id"]]["name"]
    else:
        continue
    match = ACQUISITION.search(item["filename"])
    if not match:
        raise ValueError(f"No acquisition ID in {item['filename']}")
    jpeg_rows.append((split, match.group(0), item))

by_split = defaultdict(list)
source_by_split = defaultdict(set)
sha_by_split = defaultdict(set)
for split, source, item in jpeg_rows:
    by_split[split].append(item)
    source_by_split[split].add(source)
    sha_by_split[split].add(item["content_details"]["sha256_hash"])

non_test_sources = set().union(
    *(sources for split, sources in source_by_split.items() if split != "test")
)
non_test_sha = set().union(
    *(values for split, values in sha_by_split.items() if split != "test")
)
overlap = source_by_split["test"] & non_test_sources

summary = {
    "official_file_count": len(files),
    "official_total_bytes": sum(item["content_details"]["size"] for item in files),
    "jpeg_count": len(jpeg_rows),
    "images_by_split": {key: len(value) for key, value in sorted(by_split.items())},
    "unique_acquisition_ids_overall": len(set().union(*source_by_split.values())),
    "test_unique_acquisition_ids": len(source_by_split["test"]),
    "test_acquisition_ids_seen_outside_test": len(overlap),
    "byte_identical_test_non_test_sha256": len(sha_by_split["test"] & non_test_sha),
    "overlapping_acquisition_ids": sorted(overlap),
}
print(json.dumps(summary, indent=2, ensure_ascii=False))

with zipfile.ZipFile(ROOT / "official_metadata_and_annotations.zip") as archive:
    for name in sorted(
        name for name in archive.namelist()
        if name.startswith("annotations/") and name.endswith(".json")
    ):
        expected = None
        for item in files:
            if item["id"] in Path(name).name:
                expected = item["content_details"]["sha256_hash"]
                break
        actual = hashlib.sha256(archive.read(name)).hexdigest()
        if expected != actual:
            raise SystemExit(f"Checksum mismatch: {name}: {actual} != {expected}")
