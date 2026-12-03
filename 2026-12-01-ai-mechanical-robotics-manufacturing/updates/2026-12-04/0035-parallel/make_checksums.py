#!/usr/bin/env python3
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = HERE / "SHA256SUMS"
files = sorted(p for p in HERE.rglob("*") if p.is_file() and p != out)
lines = []
for path in files:
    lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(HERE).as_posix()}")
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"wrote {len(lines)} entries to {out}")
