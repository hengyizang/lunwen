#!/usr/bin/env python3
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
excluded = {"SHA256SUMS"}
files = sorted(p for p in HERE.rglob("*") if p.is_file() and p.name not in excluded and "__pycache__" not in p.parts)
with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as out:
    for p in files:
        out.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(HERE).as_posix()}\n")
print(f"wrote {len(files)} checksums")

# Update current entries while preserving historical/stale audit lines.
root_sum = ROOT / "SHA256SUMS"
prefix = HERE.relative_to(ROOT).as_posix()
targets = {
    "README.md": ROOT / "README.md",
    "datasets.csv": ROOT / "datasets.csv",
    "papers/papers.csv": ROOT / "papers" / "papers.csv",
    "papers/reading_notes_zh.md": ROOT / "papers" / "reading_notes_zh.md",
    "papers/references.bib": ROOT / "papers" / "references.bib",
}
for p in sorted(x for x in HERE.rglob("*") if x.is_file()):
    targets[f"{prefix}/{p.relative_to(HERE).as_posix()}"] = p
old = root_sum.read_text(encoding="utf-8").splitlines()
names = set(targets)
keep = [line for line in old if (line.split("  ", 1)[1] if "  " in line else "") not in names]
for rel, p in sorted(targets.items()):
    keep.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}")
root_sum.write_text("\n".join(keep) + "\n", encoding="utf-8")
print(f"updated {len(targets)} root checksum entries without pruning history")
