#!/usr/bin/env python3
import csv
import hashlib
import json
import wave
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[4]
PROJECT = REPO / "2026-12-01-ai-mechanical-robotics-manufacturing"
BATCH = Path(__file__).resolve().parent


def read_rows(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_sum_file(sumfile, base):
    checked = 0
    for line in sumfile.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        path = base / rel
        assert path.is_file(), path
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, path
        checked += 1
    return checked


datasets = read_rows(PROJECT / "datasets.csv")
papers = read_rows(PROJECT / "papers" / "papers.csv")
assert len(datasets) == 174
assert len(papers) == 175
assert len({r["dataset_id"] for r in datasets}) == 174
assert len({r["paper_id"] for r in papers}) == 175
assert [r["dataset_id"] for r in read_rows(BATCH / "datasets_added.csv")] == [f"D{i}" for i in range(176, 182)]
assert [r["paper_id"] for r in read_rows(BATCH / "papers_added.csv")] == [f"P{i}" for i in range(170, 176)]

d01 = next(r for r in datasets if r["dataset_id"] == "D01")
assert "BUGFIX v1.1/v1.2" in d01["version_or_revision"]
assert d01["included_directory"].endswith("0954-parallel/kv950_correction/")

hvi = json.loads((BATCH / "hvi_composite" / "audit_summary.json").read_text())
assert hvi["full_rows"] == 12002
assert hvi["split_counts"] == {"train": 9602, "validation": 1200, "test": 1200}
assert hvi["unique_input_rows"] == 11159
assert hvi["duplicate_input_rows"] == 843
assert hvi["duplicate_groups"] == 281
assert hvi["duplicate_rows_total"] == 1124
assert hvi["cross_split_duplicate_groups"] == 146
assert hvi["cross_split_duplicate_rows"] == 685
assert hvi["shared_unique_hashes_train_validation"] == 84
assert hvi["shared_unique_hashes_train_test"] == 84
assert hvi["shared_unique_hashes_validation_test"] == 24
assert hvi["duplicate_groups_with_conflicting_outputs"] == 0
assert len(read_rows(BATCH / "hvi_composite" / "representative_manifest.csv")) == 242
model = json.loads((BATCH / "hvi_composite" / "model_h5_audit.json").read_text())
assert model["distributed_model_output_units"] == 3 and model["released_label_columns"] == 2

with wave.open(str(BATCH / "dcase2026" / "representative" / "section_00_source_test_anomaly_0000_noAttribute.wav"), "rb") as w:
    assert w.getnchannels() == 2
    assert w.getframerate() == 16000
    assert w.getsampwidth() == 2
    assert w.getnframes() == 160000

assert len(list((BATCH / "tirod" / "representative_original").rglob("*.png"))) == 30
assert len(list((BATCH / "aerostruct" / "representative_original").rglob("*.*"))) == 12
pino = np.load(BATCH / "pino_wall" / "representative_seed0_20.npz")
assert pino["mu"].shape[0] == 20 and pino["T_field"].shape[0] == 20
with (BATCH / "milling_monitor" / "data_selected" / "T01_C0748.csv").open(encoding="utf-8-sig") as f:
    assert sum(1 for _ in f) == 110001

batch_checked = check_sum_file(BATCH / "SHA256SUMS", REPO)
project_checked = check_sum_file(PROJECT / "SHA256SUMS", PROJECT)
assert batch_checked > 150
assert project_checked > 3908
assert max(p.stat().st_size for p in BATCH.rglob("*") if p.is_file()) < 100_000_000

print(f"OK: {len(datasets)} datasets, {len(papers)} research records, 6 additions, D01 corrected; {batch_checked} batch files, {project_checked} project files")
