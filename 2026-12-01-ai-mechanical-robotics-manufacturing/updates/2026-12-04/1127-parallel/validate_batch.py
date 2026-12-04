#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]


def rows(path: Path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def verify_manifest(path: Path):
    base = path.parent
    for line in path.read_text(encoding='utf-8').splitlines():
        expected, rel = line.split('  ', 1)
        actual = hashlib.sha256((base / rel).read_bytes()).hexdigest()
        assert actual == expected, (path, rel)


datasets = rows(PROJECT / 'datasets.csv')
papers = rows(PROJECT / 'papers/papers.csv')
added_d = rows(BATCH / 'datasets_added.csv')
added_p = rows(BATCH / 'papers_added.csv')

assert len(datasets) == 181 and len(papers) == 182
assert len(added_d) == 7 and len(added_p) == 7
assert [r['dataset_id'] for r in added_d] == [f'D{i}' for i in range(182, 189)]
assert [r['paper_id'] for r in added_p] == [f'P{i}' for i in range(176, 183)]
assert len({r['dataset_id'] for r in datasets}) == len(datasets)
assert len({r['paper_id'] for r in papers}) == len(papers)
assert all(None not in r for r in datasets + papers)
assert Counter(r['domain_zh'] for r in datasets) == {
    '机械': 40, '机器人': 64, '机电一体化': 35, '智能制造': 42,
}

paper_ids = {r['paper_id'] for r in papers}
for r in added_d:
    assert r['paper_id'] in paper_ids
    assert (PROJECT / r['included_directory']).is_dir()
    assert r['ai_model_zh'] and r['tested_protocol_or_result_zh'] and r['ai_evidence_url']

for manifest in sorted(BATCH.rglob('SHA256SUMS')):
    verify_manifest(manifest)

wind = json.loads((BATCH / 'wind_load_surrogate/split_audit.json').read_text())
assert wind['training_validation_rows'] == 30783
assert wind['cross_split_simulation_cases'] == 4900
assert abs(wind['validation_rows_from_cross_split_cases'] - 0.9541984732824428) < 1e-15
wind_metrics = rows(BATCH / 'wind_load_surrogate/independent_test_metrics.csv')
assert len(wind_metrics) == 8 and sum(r['split'] == 'independent_test' for r in wind_metrics) == 4

robo = json.loads((BATCH / 'roboprocessbench/audit_summary.json').read_text())
assert robo['total_rows'] == 57892
assert robo['cross_split_overlap']['split_group_id'] == 0
assert robo['exact_qa_tuples_shared_across_splits'] == 1372

bio = json.loads((BATCH / 'biohybrid_muscle/audit_summary.json').read_text())
assert bio['txt_experiments'] == 161
assert bio['txt_rows_including_headers'] - bio['txt_experiments'] == 123786

lidar = json.loads((BATCH / 'lidar_geometric_fingerprinting/audit_summary.json').read_text())
assert lidar['official_file_count'] == 339 and lidar['unique_sha256_objects'] == 285
assert lidar['paper_augmented_counts']['Map2'] == 165908
assert lidar['released_preprocessed_y_rows']['Map2'] == 52924

motion_inv = rows(BATCH / 'motiondlo/motiondlo_inventory.csv')
assert motion_inv
assert (BATCH / 'motiondlo/representative_original/frame_000001.jpg').stat().st_size > 0

steel_log = (BATCH / 'steel_uncertainty/reproduction_verify_records.log').read_text(encoding='utf-8')
assert 'runs checked: 109' in steel_log and '1.110e-16' in steel_log

tower_report = (BATCH / 'tower_crane_efficiency/REPORT.md').read_text(encoding='utf-8')
assert '69' in tower_report and 'participant_key_PRIVATE.csv' in tower_report
assert not (BATCH / 'tower_crane_efficiency/data_ml/audit/participant_key_PRIVATE.csv').exists()
assert (BATCH / 'tower_crane_efficiency/processed_data/episode_timeseries.parquet').stat().st_size == 2873655

print('OK: 181 datasets / 182 research records; D182-D188 and P176-P182 validated')
print('OK: all package manifests, primary metrics, split audits and retained originals validated')
