#!/usr/bin/env python3
from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "SHA256SUMS"


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


files = sorted(path for path in ROOT.rglob("*") if path.is_file() and path != OUTPUT)
OUTPUT.write_text(
    "".join(f"{digest(path)}  ./{path.relative_to(ROOT).as_posix()}\n" for path in files),
    encoding="utf-8",
)
print(f"wrote {len(files)} checksums")
