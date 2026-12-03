#!/usr/bin/env python3
"""Build a deterministic, attributed 400-row sample of the Mendeley V1 processed package."""

from pathlib import Path
import csv
import hashlib
import re

import numpy as np
from scipy.io import loadmat


ROOT = Path(__file__).resolve().parent
REP = ROOT / "representative"
OUT = ROOT / "turning_representative_400_rows.csv"
LABELS = {"s": "stable", "c": "chatter", "i": "intermediate", "u": "unknown"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


rows = []
for path in sorted(REP.rglob("*.mat")):
    match = re.fullmatch(r"([sciu])_(\d+)_(\w+)\.mat", path.name)
    if not match:
        raise ValueError(f"Unexpected filename: {path.name}")
    prefix, speed_token, depth_token = match.groups()
    values = loadmat(path)["tsDS"]
    indices = np.linspace(0, len(values) - 1, 100, dtype=int)
    for index in indices:
        rows.append(
            {
                "source_file": str(path.relative_to(ROOT)),
                "source_sha256": sha256(path),
                "label_prefix": prefix,
                "label_text": LABELS[prefix],
                "stickout_folder": path.parent.name,
                "speed_token": speed_token,
                "depth_token": depth_token,
                "source_row_index": int(index),
                "time_s": f"{values[index, 0]:.8f}",
                "conditioned_signal": f"{values[index, 1]:.12g}",
            }
        )

with OUT.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

print(f"wrote {len(rows)} rows to {OUT}")
print(f"sha256 {sha256(OUT)}")
