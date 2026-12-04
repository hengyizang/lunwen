#!/usr/bin/env python3
"""Preserve pre-existing mixed line endings while applying only this batch's CSV rows."""
import csv, io, subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]

def git_head(rel: str) -> bytes:
    return subprocess.check_output(["git","show",f"HEAD:{rel}"],cwd=ROOT.parent)

def encode_rows(header, rows):
    s=io.StringIO(newline=""); w=csv.writer(s,lineterminator="\n"); w.writerows(rows); return s.getvalue().encode("utf-8")

drel="2026-12-01-ai-mechanical-robotics-manufacturing/datasets.csv"
with (ROOT/"datasets.csv").open(encoding="utf-8",newline="") as f:
    rr=csv.reader(f); dh=next(rr); new=[r for r in rr if r and r[0] in {f"D{i}" for i in range(206,211)}]
base=git_head(drel); assert base.endswith(b"\n")
(ROOT/"datasets.csv").write_bytes(base+encode_rows(dh,new))

prel="2026-12-01-ai-mechanical-robotics-manufacturing/papers/papers.csv"
base=git_head(prel)
text=base.decode("utf-8").splitlines(keepends=True)
out=[]; phead=None
for line in text:
    row=next(csv.reader([line.rstrip("\r\n")]))
    if phead is None: phead=row
    if row and row[0]=="P88":
        row[10]="D97|D209"
        row[15]=row[15].rstrip("。")+"；本批补链论文同样使用的Gearbox v1 D209，Motor与Gearbox成绩不互相迁移。"
        out.append(encode_rows(phead,[row]).decode("utf-8"))
    else: out.append(line)
with (ROOT/"papers"/"papers.csv").open(encoding="utf-8",newline="") as f:
    rr=csv.reader(f); ph=next(rr); newp=[r for r in rr if r and r[0] in {f"P{i}" for i in range(195,201)}]
(ROOT/"papers"/"papers.csv").write_bytes("".join(out).encode("utf-8")+encode_rows(ph,newp))
print("repaired core CSV deltas")
