#!/usr/bin/env python3
"""Validate IDs, source hashes, representative extraction and fixed release metadata."""
from __future__ import annotations
import csv, hashlib, json, subprocess, zipfile
from pathlib import Path

HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]
def rows(p):
    with p.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))
ds=rows(HERE/"datasets_added.csv"); ps=rows(HERE/"papers_added.csv")
assert [r["dataset_id"] for r in ds]==[f"D{i}" for i in range(206,211)]
assert [r["paper_id"] for r in ps]==[f"P{i}" for i in range(195,201)]
assert len(rows(ROOT/"datasets.csv"))==203 and len(rows(ROOT/"papers"/"papers.csv"))==200
paper={r["paper_id"]:r for r in rows(ROOT/"papers"/"papers.csv")}
assert paper["P88"]["dataset_ids"]=="D97|D209"
checks={
 "inverse_design/danxiangnew.csv":"49dbd634ffc0496766b392488fcc38717653de2d226328620089304f71d4d01f",
 "inverse_design/original_author_script.py":"83d88b6eebc6bb03e56cf0e86b4411bff28096b41046f20a4efefb96f83baeef",
 "robowild/OFFICIAL_README.md":"6b1bc4ee4e65811c0b142be95a8a4c3ff2b2c50ed930da9b91361d7f54d40efb",
 "dexsuite/hf_catalog_snapshot.json":"29c7ae30a6b9e7580c34b40339daaced0fc64719b5ad2e5bccb26823844802db",
 "tactile/raw.zip":"8d168b12b9bd96751428d0daed85d8c8aca1905eabef6ce4112acaa971fbdedf",
}
for rel,want in checks.items(): assert hashlib.sha256((HERE/rel).read_bytes()).hexdigest()==want, rel
with (HERE/"inverse_design/danxiangnew.csv").open(encoding="utf-8-sig",newline="") as f: raw=list(csv.reader(f))
assert len(raw)==6839 and all(len(r)==49 for r in raw) and len({tuple(r[1:]) for r in raw})==6759
subprocess.run(["python",str(HERE/"inverse_design"/"extract_representative_subset.py")],check=True)
assert len(rows(HERE/"inverse_design"/"representative_unique_200.csv"))==200
subprocess.run(["python",str(HERE/"dexsuite"/"build_official_catalog.py")],check=True)
assert len(rows(HERE/"dexsuite"/"official_34_fixed_revisions.csv"))==34
api=json.loads((HERE/"robowild"/"hf_api_40a24c8f.json").read_text())
assert api["sha"]=="40a24c8f22fe567da47de49a8cddba7c51ae5560" and len(api["siblings"])==14012
subprocess.run(["python",str(HERE/"tactile"/"build_raw_inventory.py")],check=True)
with zipfile.ZipFile(HERE/"tactile"/"raw.zip") as z:
    files=[x for x in z.infolist() if not x.is_dir()]
    assert len(z.infolist())==2563 and len(files)==2550 and sum(x.file_size for x in files)==21283584
print("PASS: 5 datasets, 6 papers, P88 linkage, hashes, inventories and independent-unit notes verified")
