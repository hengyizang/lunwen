#!/usr/bin/env python3
"""Audit the small raw components of batch-distillation dataset v1.1.2."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import zipfile
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
LABEL_ZIP = RAW / "00_labels.zip"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def experiment_parts(member: str) -> tuple[str, str, str]:
    parts = member.split("/")
    return parts[-3], parts[-2], Path(parts[-1]).stem


records = []
content_hashes: defaultdict[str, list[str]] = defaultdict(list)
with zipfile.ZipFile(LABEL_ZIP) as archive:
    members = sorted(n for n in archive.namelist() if n.endswith(".csv"))
    yaml_members = sorted(n for n in archive.namelist() if n.endswith(".yaml"))
    for member in members:
        data = archive.read(member)
        rows = list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
        labels = Counter(
            int(value) if value in {"0", "1"} else "missing"
            for row in rows
            for value in [row["Label (anomaly)"].strip()]
        )
        system, operating_point, experiment = experiment_parts(member)
        split = "anomalous_test" if experiment.startswith("test_anormal") else "normal_train"
        content_hashes[digest(data)].append(member)
        records.append(
            {
                "system": system,
                "operating_point": operating_point,
                "experiment": experiment,
                "split": split,
                "rows": len(rows),
                "normal_rows": labels[0],
                "anomaly_rows": labels[1],
                "missing_label_rows": labels["missing"],
                "sha256": digest(data),
            }
        )

systems = Counter(row["system"] for row in records)
splits = Counter(row["split"] for row in records)
rows_by_split = Counter()
for row in records:
    rows_by_split[row["split"]] += row["rows"]

normal_ops = {(r["system"], r["operating_point"]) for r in records if r["split"] == "normal_train"}
anomaly_ops = {(r["system"], r["operating_point"]) for r in records if r["split"] == "anomalous_test"}
paper_system = "batch_dist_ternary_butan-1-ol+propan-2-ol+water"
paper_ops = {f"operating_point_{i:03d}" for i in range(1, 4)}
paper_rows = [r for r in records if r["system"] == paper_system and r["operating_point"] in paper_ops]

matrix_rows = list(csv.DictReader((RAW / "modality_matrix.csv").open(encoding="utf-8-sig")))
assert len(matrix_rows) == len(records) == 119
assert len(yaml_members) == 119
assert sum(splits.values()) == 119
label_keys = {f"{r['system']}/{r['operating_point']}/{r['experiment']}" for r in records}
matrix_keys = {r["experiment_key"] for r in matrix_rows}
modality_columns = list(matrix_rows[0])[4:]
modality_coverage = {
    column: sum(row[column] == "1" for row in matrix_rows) for column in modality_columns
}

summary = {
    "version": "1.1.2",
    "dataset_doi": "10.5281/zenodo.21535243",
    "label_csv_experiments": len(records),
    "label_yaml_experiments": len(yaml_members),
    "total_label_timesteps": sum(r["rows"] for r in records),
    "normal_train_experiments": splits["normal_train"],
    "anomalous_test_experiments": splits["anomalous_test"],
    "normal_train_timesteps": rows_by_split["normal_train"],
    "anomalous_test_timesteps": rows_by_split["anomalous_test"],
    "anomaly_positive_timesteps": sum(r["anomaly_rows"] for r in records),
    "missing_label_timesteps": sum(r["missing_label_rows"] for r in records),
    "matrix_label_experiment_keys_match": label_keys == matrix_keys,
    "modality_coverage_experiments": modality_coverage,
    "systems": dict(sorted(systems.items())),
    "unique_operating_points_normal": len(normal_ops),
    "unique_operating_points_anomalous": len(anomaly_ops),
    "operating_points_shared_across_train_test": len(normal_ops & anomaly_ops),
    "paper_validation_subset_experiments": len(paper_rows),
    "paper_validation_subset_normal_train": sum(r["split"] == "normal_train" for r in paper_rows),
    "paper_validation_subset_anomalous_test": sum(r["split"] == "anomalous_test" for r in paper_rows),
    "paper_validation_subset_timesteps": sum(r["rows"] for r in paper_rows),
    "exact_duplicate_label_csv_groups": sum(len(v) > 1 for v in content_hashes.values()),
}

with (ROOT / "experiment_audit.csv").open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)

(ROOT / "audit.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2, ensure_ascii=False))

