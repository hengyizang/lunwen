#!/usr/bin/env python3
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

datasets = rows(HERE / "datasets_added.csv")
papers = rows(HERE / "papers_added.csv")
core_datasets = rows(ROOT / "datasets.csv")
core_papers = rows(ROOT / "papers" / "papers.csv")
assert [r["dataset_id"] for r in datasets] == ["D139", "D140", "D141"]
assert [r["paper_id"] for r in papers] == [f"P{i}" for i in range(128, 134)]
assert len(core_datasets) == 134 and len({r["dataset_id"] for r in core_datasets}) == 134
assert len(core_papers) == 133 and len({r["paper_id"] for r in core_papers}) == 133

d02 = next(r for r in core_datasets if r["dataset_id"] == "D02")
p01 = next(r for r in core_papers if r["paper_id"] == "P01")
assert d02["version_or_revision"] == "7e44523d7a2c6f1d8cba2aa7fdd0a67218594b3f"
assert "RoboDojo进入训练" in p01["limitation_zh"]

audit = {r["metric"]: r["value"] for r in rows(HERE / "simsure" / "open_index_audit.csv")}
assert int(audit["open_objects"]) == 85879
assert sum(int(audit[k]) for k in ["CC-BY-4.0", "CC-BY-NC-SA-4.0", "CC-BY-NC-4.0", "CC0-1.0"]) == 85879
assert int(audit["open_objects"]) + int(audit["terms_objects"]) == int(audit["release_total"])

expected = {
    "3d_adam/1m1__test__bulge__rgb__000.png": "8772a8aec209216066c01b076b6478405509c0f903d46f5ba16aebff9959eb0f",
    "3d_adam/1m1__test__bulge__xyz__000.tiff": "b71d09b78ddce51c2f2607af9c57112f2510a5b9890b802113b3972fdcfc3fb8",
    "3d_adam/1m1__test__bulge__ground_truth__000.png": "fec2205483fcd1151f57076a44579a1e2618fe1d76127540f9b1a3390a5c7f8c",
    "hidden_adapter/domain-adaption-v1.0.0.zip": "b9c1bc2e943740c6c6c664f137ee05616b18675b180c86bbe73a53c78a061b2d",
    "constitutive_distillation/UQInModelDiscovery_GSM-v1.0.0.zip": "93dd5119b08cc7d11884d8a21884c7c93389559452cfe4f7c5a70e43732438e3",
    "constitutive_distillation/generated_seed42015/manifest.json": "464863461724c8efb44692bdee0a21491969ecb34c517f1de2aec88499fb4f38",
}
for rel, digest in expected.items():
    assert hashlib.sha256((HERE / rel).read_bytes()).hexdigest() == digest, rel

manifest = json.loads((HERE / "constitutive_distillation" / "generated_seed42015" / "manifest.json").read_text())
assert len(manifest["curves"]) == 9
assert sum(x["integration_points"] for x in manifest["curves"]) == 2477
assert sum(x["measurement_points"] for x in manifest["curves"]) == 1394
assert sum(x["gp_training_points"] for x in manifest["curves"]) == 976
assert sum(x["held_out_points"] for x in manifest["curves"]) == 418
print("OK: D139-D141, P128-P133, D02/P01 correction, 134/133 core rows, licensed artifacts verified")
