#!/usr/bin/env python3
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent

def rows(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

ds = rows(ROOT / "datasets.csv")
ps = rows(ROOT / "papers" / "papers.csv")
assert len(ds) == 152 and len(ps) == 153
assert len({r['dataset_id'] for r in ds}) == len(ds)
assert len({r['paper_id'] for r in ps}) == len(ps)
assert [r['dataset_id'] for r in rows(BATCH / 'datasets_added.csv')] == ['D158','D159']
assert [r['paper_id'] for r in rows(BATCH / 'papers_added.csv')] == ['P152','P153']
d88 = next(r for r in ds if r['dataset_id']=='D88')
p79 = next(r for r in ps if r['paper_id']=='P79')
assert d88['dataset_title'] == 'Bi3 Dataset for Social Robot Navigation'
assert p79['identifier'] == '10.1109/ICRA57385.2026.11695969'
assert p79['primary_date'] == '2026-05-07'

sample = BATCH / 'habit' / 'representative_episode_000012_50.csv'
with sample.open(newline='', encoding='utf-8') as f:
    rep = list(csv.DictReader(f))
assert len(rep) == 50 and rep[0]['frame_index'] == '0' and rep[-1]['frame_index'] == '278'
assert 'evaluator_name:' not in (BATCH/'roboarena'/'session_00008df3_metadata_redacted.yaml').read_text(encoding='utf-8')

print('PASS datasets=152 papers=153 unique IDs; D88/P79 corrected; 50-row representative data and PII redaction verified')
