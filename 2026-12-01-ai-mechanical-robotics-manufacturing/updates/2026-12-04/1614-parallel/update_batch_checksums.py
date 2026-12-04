#!/usr/bin/env python3
"""Write deterministic SHA-256 manifests for each evidence package and the batch."""
import hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
for d in [HERE/"inverse_design",HERE/"robowild",HERE/"dexsuite",HERE/"gearbox",HERE/"tactile",HERE/"mfgnet_closed_loop"]:
    files=sorted(p for p in d.rglob("*") if p.is_file() and p.name!="SHA256SUMS")
    (d/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(d).as_posix()}\n" for p in files),encoding="utf-8")
files=sorted(p for p in HERE.rglob("*") if p.is_file() and p!=HERE/"SHA256SUMS")
(HERE/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(HERE).as_posix()}\n" for p in files),encoding="utf-8")
print(f"wrote {len(files)} batch checksums")
