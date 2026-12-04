#!/usr/bin/env python3
"""Refresh batch, core-index and paper-manifest checksums."""
import hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]; manifest=ROOT/"SHA256SUMS"
targets={"README.md":ROOT/"README.md","datasets.csv":ROOT/"datasets.csv","papers/papers.csv":ROOT/"papers"/"papers.csv","papers/reading_notes_zh.md":ROOT/"papers"/"reading_notes_zh.md","papers/references.bib":ROOT/"papers"/"references.bib"}
prefix=HERE.relative_to(ROOT).as_posix()
for p in HERE.rglob("*"):
    if p.is_file() and p.name not in {"SHA256SUMS"}: targets[f"{prefix}/{p.relative_to(HERE).as_posix()}"]=p
old=manifest.read_text(encoding="utf-8").splitlines(); names=set(targets)
keep=[x for x in old if (x.split("  ",1)[1] if "  " in x else "") not in names]
keep += [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}" for rel,p in sorted(targets.items())]
manifest.write_text("\n".join(keep)+"\n",encoding="utf-8")
print(f"updated {len(targets)} root-manifest entries")
