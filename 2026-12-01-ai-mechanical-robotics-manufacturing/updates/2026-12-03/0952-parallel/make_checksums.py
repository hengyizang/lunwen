#!/usr/bin/env python3
"""Rebuild package, batch, and project SHA-256 manifests deterministically."""

from __future__ import annotations

import hashlib
from pathlib import Path


BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[2]
PACKAGES = [
    BATCH / "heat_exchanger_cfd",
    BATCH / "recoverbench",
    BATCH / "pmsm_current",
    BATCH / "km_iad",
    BATCH / "robo_swe",
]


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def build_manifest(root: Path, output: Path) -> None:
    rows = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path == output or "__pycache__" in path.parts:
            continue
        rows.append(f"{digest(path)}  {path.relative_to(root).as_posix()}\n")
    output.write_text("".join(rows), encoding="utf-8")


for package in PACKAGES:
    build_manifest(package, package / "SHA256SUMS")

build_manifest(BATCH, BATCH / "SHA256SUMS")
build_manifest(ROOT, ROOT / "SHA256SUMS")

