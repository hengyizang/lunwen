#!/usr/bin/env python3
from __future__ import annotations

import csv
import gzip
import hashlib
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


files = load("raw_official/mendeley_files.json")
assert len(files) == 5
expected = {
    "code_results.zip": (27584664, "b38e48095b0de8b62c55d45e4f54d4c68f56f2cf140871fef9f5f408efc1153f"),
    "external_hydraulic_validation.zip": (119817766, "08fc2ca103cfc306e99002aa7a97f08321d1c11922e879b2cceb4592a277ebe0"),
    "measured_support.zip": (485139, "7f52e034bb7d512a6887f4e0a4ead5e84f4c3cdd6efb3cfcccb38db3ec926057"),
    "simulation_data_part1.zip": (2078784148, "0047e21110e0b3f7ceb83d0b9d4c7ab573f93eac37a8d40a147f8deebf0dc9f0"),
    "simulation_data_part2.zip": (2118528602, "872fe59bd09660d8f55723483941e72100cc8698ecb0eb2d7d382adb7298ce7a"),
}
for row in files:
    name = row["filename"]
    assert (row["size"], row["content_details"]["sha256_hash"]) == expected[name]
assert sum(size for size, _ in expected.values()) == 4345200319

small = ROOT / "raw_official/measured_support.zip"
assert small.stat().st_size == expected["measured_support.zip"][0]
assert hashlib.sha256(small.read_bytes()).hexdigest() == expected["measured_support.zip"][1]
with zipfile.ZipFile(small) as archive:
    assert archive.testzip() is None
    assert len([x for x in archive.infolist() if not x.is_dir()]) == 22

sim_audit = load("results/main39/dataset_audit.json")
assert sim_audit["all_checks_pass"] is True
assert sim_audit["non_torque_paths_identical"] is True
assert sim_audit["run_sets"] == [[1, 2, 11, 12, 15, 16], [3, 4, 7, 8, 17, 18], [5, 6, 9, 10, 13, 14]]

main = {row["name"]: row for row in load("results/main39/verified_summary.json")}
assert abs(main["concat_actual"]["accuracy_mean"] - 0.9551929551929552) < 1e-15
assert abs(main["canet_actual"]["accuracy_sd"] - 0.15787178555587894) < 1e-15
confirm = {row["model"]: row for row in load("results/main39/independent_realizations/summary.json")}
assert abs(confirm["attention_concat"]["f1_mean"] - 0.9635246126995612) < 1e-15

protocol = load("results/external_hydraulic/protocol.json")
assert protocol["all_cycles"] == 2205
assert protocol["split_rule"].startswith("numpy default_rng")
hydraulic_audit = load("results/external_hydraulic/data_audit.json")
assert [hydraulic_audit["counts"][str(i)]["cycles"] for i in range(3)] == [1330, 317, 558]
assert [len(hydraulic_audit["counts"][str(i)]["groups"]) for i in range(3)] == [21, 7, 8]
results = {row["name"]: row for row in load("results/external_hydraulic/summary.json")}
assert abs(results["joint_cnn"]["macro_f1_mean"] - 0.99368832093311) < 1e-15

subset = ROOT / "derived/representative_test_cycles.csv.gz"
with gzip.open(subset, "rt", encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle))
assert len(rows) == 24000
assert {int(row["valve_class_index"]) for row in rows} == {0, 1, 2, 3}
assert {row["split"] for row in rows} == {"test"}
assert {row["channel"] for row in rows} == {f"PS{i}" for i in range(1, 7)}

summary = {
    "official_files": 5,
    "official_total_bytes": 4345200319,
    "simulated_windows": 15444,
    "simulated_split_windows": [5148, 5148, 5148],
    "simulated_original_runs": 18,
    "independent_confirmation_runs": 6,
    "external_hydraulic_cycles": 2205,
    "external_hydraulic_group_counts": [21, 7, 8],
    "representative_rows": 24000,
}
(ROOT / "derived/audit_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
