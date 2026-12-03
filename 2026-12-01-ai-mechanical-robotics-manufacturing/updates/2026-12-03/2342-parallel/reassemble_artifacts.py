#!/usr/bin/env python3
"""Reassemble byte-identical official artifacts split for GitHub transport."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TARGETS = {
    "apro/raw/R1-1.parquet": "9e467a748ea79f3943c74e81ca3f4df9513aa5cce943474840f3db1e3e6f2184",
    "phone_tof/mva_numeric_reproduction.zip": "3c22199eb5a8ac78c8a3b2d204957e9fc7c667e4748ce3f901cfdf52dfff66e0",
}


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


for relative, expected in TARGETS.items():
    target = ROOT / relative
    parts = sorted(target.parent.glob(target.name + ".part*"))
    if not parts:
        raise SystemExit(f"missing split parts for {relative}")
    with target.open("wb") as output:
        for part in parts:
            with part.open("rb") as handle:
                for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                    output.write(chunk)
    actual = digest(target)
    if actual != expected:
        target.unlink(missing_ok=True)
        raise SystemExit(f"SHA-256 mismatch for {relative}: {actual}")
    print(f"PASS {relative} {actual}")
