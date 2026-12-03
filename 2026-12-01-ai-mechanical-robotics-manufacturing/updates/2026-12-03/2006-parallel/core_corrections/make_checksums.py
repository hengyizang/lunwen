#!/usr/bin/env python3
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
output = root / "SHA256SUMS"
lines = []
for path in sorted(p for p in root.iterdir() if p.is_file() and p != output):
    lines.append(f"{sha256(path.read_bytes()).hexdigest()}  ./{path.name}\n")
output.write_text("".join(lines), encoding="utf-8")
