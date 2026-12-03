#!/usr/bin/env python3
"""Build a deterministic SHA-256 manifest for this delivery package."""

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "SHA256SUMS"
SKIP = {OUTPUT.name}

rows = []
for path in sorted(p for p in ROOT.rglob("*") if p.is_file()):
    if path.name in SKIP:
        continue
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    rows.append(f"{digest}  {path.relative_to(ROOT).as_posix()}")

OUTPUT.write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"wrote {len(rows)} entries to {OUTPUT}")
