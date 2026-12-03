#!/usr/bin/env python3
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
excluded = {"SHA256SUMS"}
lines = []
for path in sorted(p for p in root.rglob("*") if p.is_file()):
    if path.name in excluded or "raw/WAR_Dataset.zip" in path.as_posix():
        continue
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    lines.append(f"{digest}  {path.relative_to(root).as_posix()}")
(root / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
