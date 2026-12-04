#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, hashlib
from pathlib import Path
PAPER_ENERGY_FACTOR = 203.3 / 160.0
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("source",type=Path); ap.add_argument("output",type=Path); a=ap.parse_args()
    with a.source.open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    strata={}
    for source_row,row0 in enumerate(rows,start=2):
        row=dict(row0); phase="phase1_pool" if row["evaluation_type"].startswith("Phase1") else "phase2_search"; valid="valid" if row["is_valid"].lower()=="true" else "invalid"
        row["source_row"]=str(source_row); row["phase"]=phase
        key=f'{row["eval_id"]}|{row["timestamp"]}|{row["evaluation_type"]}'.encode(); row["selection_sha256"]=hashlib.sha256(key).hexdigest()
        row["range_paper_basis_km"]=f'{float(row["range_calm_km"] or 0)*PAPER_ENERGY_FACTOR:.9f}'
        strata.setdefault((phase,valid),[]).append(row)
    selected=[]
    for k in sorted(strata): selected.extend(sorted(strata[k],key=lambda r:r["selection_sha256"])[:50])
    selected.sort(key=lambda r:(r["phase"],r["is_valid"],r["selection_sha256"]))
    fields=["source_row","phase","selection_sha256",*rows[0].keys(),"range_paper_basis_km"]
    with a.output.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n"); w.writeheader(); w.writerows(selected)
    print(f"wrote {len(selected)} rows from {len(rows)} official evaluations")
if __name__=="__main__": main()
