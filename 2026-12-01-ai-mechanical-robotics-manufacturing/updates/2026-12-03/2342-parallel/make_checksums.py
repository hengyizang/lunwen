#!/usr/bin/env python3
"""Write deterministic SHA-256 hashes for every batch file except itself."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[2]
OUTPUT = ROOT / "SHA256SUMS"


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


lines = []
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path == OUTPUT or "__pycache__" in path.parts:
        continue
    lines.append(f"{digest(path)}  {path.relative_to(ROOT).as_posix()}\n")
OUTPUT.write_text("".join(lines), encoding="utf-8")
print(f"wrote {len(lines)} hashes to {OUTPUT.name}")

project_output = PROJECT / "SHA256SUMS"
project_lines = []
for path in sorted(PROJECT.rglob("*")):
    if not path.is_file() or path == project_output or "__pycache__" in path.parts:
        continue
    project_lines.append(f"{digest(path)}  {path.relative_to(PROJECT).as_posix()}\n")
project_output.write_text("".join(project_lines), encoding="utf-8")
print(f"wrote {len(project_lines)} hashes to project {project_output.name}")
