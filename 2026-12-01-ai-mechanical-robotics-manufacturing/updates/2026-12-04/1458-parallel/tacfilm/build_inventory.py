#!/usr/bin/env python3
import csv,json
from pathlib import Path
H=Path(__file__).resolve().parent; items=json.loads((H/"hf_tree_d2c3c630.json").read_text()); files=[x for x in items if x.get("type")=="file"]
with (H/"file_inventory.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=["path","size","oid","lfs_oid","lfs_size"],lineterminator="\n"); w.writeheader()
    for x in files:
        l=x.get("lfs") or {}; w.writerow({"path":x["path"],"size":x.get("size",""),"oid":x.get("oid",""),"lfs_oid":l.get("oid",""),"lfs_size":l.get("size","")})
print(f"wrote {len(files)} files / {sum(int(x.get('size',0)) for x in files)} bytes")
