#!/usr/bin/env python3
"""Regenerate deterministic batch and project SHA-256 manifests."""

from __future__ import annotations

import hashlib
from pathlib import Path


BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def manifest(root: Path, output: Path) -> None:
    files = sorted(path for path in root.rglob("*") if path.is_file() and path != output)
    content = "".join(f"{digest(path)}  ./{path.relative_to(root).as_posix()}\n" for path in files)
    output.write_text(content, encoding="utf-8")


for package in ["vibration_rms_forecasting", "rapidata_robot_video", "natural_plastics", "sparc_lrc"]:
    root = BATCH / package
    manifest(root, root / "SHA256SUMS")
manifest(BATCH, BATCH / "SHA256SUMS")
manifest(PROJECT, PROJECT / "SHA256SUMS")
print("checksums regenerated")
