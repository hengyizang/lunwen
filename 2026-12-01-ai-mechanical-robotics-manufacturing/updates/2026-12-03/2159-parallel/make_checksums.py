#!/usr/bin/env python3
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
files = sorted(p for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS")
with (root / "SHA256SUMS").open("w", encoding="utf-8") as out:
    for path in files:
        out.write(f"{sha256(path.read_bytes()).hexdigest()}  {path.relative_to(root).as_posix()}\n")
