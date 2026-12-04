#!/usr/bin/env python3
"""Freeze the 34 dataset repositories linked by the official DexSuite data page."""
import csv, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
official = {
    "reach_franka_robotiq","reach_franka_allegro","lift_franka_franka_umi_tacticle","lift_franka_allegro",
    "push_franka_franka_umi_tacticle","push_franka_allegro","pick_place_franka_franka_umi_tacticle",
    "pick_place_franka_allegro","stack_franka_franka_umi_tacticle","stack_franka_allegro",
    "pick_place_mug_franka_allegro","pick_place_pan_franka_allegro","drill_to_point_franka_allegro",
    "pick_place_fruit_franka_allegro","lift_franka_franka_umi_tacticle_scripted",
    "push_franka_franka_umi_tacticle_scripted","pick_place_franka_franka_umi_tacticle_scripted",
    "stack_franka_franka_umi_tacticle_scripted","spray_graffiti_floating_sharpa_scripted",
    "put_bread_toaster_floating_sharpa_scripted","reach_franka_robotiq_mg","reach_franka_allegro_mg",
    "lift_franka_franka_umi_tacticle_mg","lift_franka_allegro_mg","push_franka_franka_umi_tacticle_mg",
    "push_franka_allegro_mg","pick_place_franka_franka_umi_tacticle_mg","pick_place_franka_allegro_mg",
    "stack_franka_franka_umi_tacticle_mg","stack_franka_allegro_mg","pick_place_mug_franka_allegro_mg",
    "pick_place_pan_franka_allegro_mg","drill_to_point_franka_allegro_mg","pick_place_fruit_franka_allegro_mg",
}
data = json.loads((HERE / "hf_catalog_snapshot.json").read_text())
rows=[]
for x in data:
    name=x["id"].split("/",1)[1]
    if name in official:
        rows.append([x["id"],x.get("sha",""),x.get("createdAt",""),x.get("lastModified",""),(x.get("cardData") or {}).get("license","")])
assert len(rows)==34, (len(rows), sorted(official-{r[0].split('/',1)[1] for r in rows}))
with (HERE / "official_34_fixed_revisions.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.writer(f); w.writerow(["dataset_id","revision","created_at","last_modified","license"]); w.writerows(sorted(rows))
print("wrote 34 fixed revisions")
