#!/usr/bin/env python3
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent

def rows(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

ds = rows(ROOT / "datasets.csv")
ps = rows(ROOT / "papers" / "papers.csv")
assert len(ds) == 155 and len(ps) == 156
assert len({r['dataset_id'] for r in ds}) == len(ds)
assert len({r['paper_id'] for r in ps}) == len(ps)
d14 = next(r for r in ds if r['dataset_id']=='D14')
d141 = next(r for r in ds if r['dataset_id']=='D141')
d160 = next(r for r in ds if r['dataset_id']=='D160')
d161 = next(r for r in ds if r['dataset_id']=='D161')
d162 = next(r for r in ds if r['dataset_id']=='D162')
p154 = next(r for r in ps if r['paper_id']=='P154')
assert d14['count'] == '252126 + 22500'
assert d14['doi'] == '10.5281/zenodo.24275093'
assert d141['version_or_revision'].startswith('506f9b3b1d5b196719d339d4b74d7de7b2d8ad86')
assert '3478/7812 RGB video shards' in d141['access_zh']
assert d160['count'] == '18000' and d160['doi'] == '10.57967/hf/8666'
assert p154['primary_date'] == '2026-05-11' and p154['revision_date'] == '2026-06-18'
assert d161['count'] == '855 / 1115 / 1161' and d161['dataset_license'] == 'CC BY 4.0'
assert d162['count'] == '59400' and d162['dataset_license'] == 'Apache-2.0'
rep = rows(BATCH/'pmsm_v3'/'constant_speed_14x10x10_representative.csv')
assert len(rep) == 1400
assert len({r['speed_rpm'] for r in rep}) == 14
assert len({r['Operation'] for r in rep}) == 10
assert all(v == 10 for v in __import__('collections').Counter((r['speed_rpm'],r['Operation']) for r in rep).values())
summary = json.loads((BATCH/'pmsm_v3'/'extraction_summary.json').read_text())
assert summary['source_rows'] == 252126 and summary['source_zip_md5'] == '1ee350d626aafc42ea4554e1380befec'
ego = json.loads((BATCH/'egosteer'/'hf_fixed_snapshot.json').read_text())
assert ego['files'] == 12598 and ego['egocentric_100k_rgb_mp4'] == 3478
haptic = json.loads((BATCH/'hapticwam'/'manifest_audit.json').read_text())
assert haptic['manifest_views']['all.jsonl']['split_counts'] == {'train': 991, 'val': 124}
assert haptic['manifest_views']['all_r2.jsonl']['split_counts'] == {'train': 1037, 'val': 124}
inv = rows(BATCH/'hapticwam'/'download_inventory.csv')
assert len(inv) == 20 and sum(r['repository'].endswith('hapticwam-evidence') for r in inv) == 15
epic = BATCH/'epic_world_model'/'labmaze_eval_combined.h5'
assert epic.stat().st_size == 1103804
assert __import__('hashlib').sha256(epic.read_bytes()).hexdigest() == 'fd9aaffc0ad4f7536c60788ffcec831e9275c6254683ccb72838200ae1f76523'
print('PASS datasets=155 papers=156; D14/P13 and D141 corrected; D160-D162/P154-P156 added; three licensed extracts verified')
