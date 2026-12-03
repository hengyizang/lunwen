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
assert [r["dataset_id"] for r in datasets] == ["D142", "D143", "D144"]
assert [r["paper_id"] for r in papers] == ["P134", "P135", "P136"]
assert len(core_datasets) == 137 and len({r["dataset_id"] for r in core_datasets}) == 137
assert len(core_papers) == 136 and len({r["paper_id"] for r in core_papers}) == 136

d141 = next(r for r in core_datasets if r["dataset_id"] == "D141")
assert d141["version_or_revision"].startswith("8e436ea7fa25489f")
assert d141["count"] == "3001216"
assert "974544367" in d141["unit_zh"] and "9284" in d141["unit_zh"]

expected = {
    "cphast/SHA256_MANIFEST.json": "1da6eb602070bb7f37028fa6b7bdeeefb8d4256428d78c97df3b26a29b7ccaa7",
    "cphast/splits.json": "0319e912a1e6e27b106a58a859d2a032ba2f8545704b9186057fc020624e8512",
    "cphast/battery_states_16_46_36.parquet": "1414f96b32114b350a4af8a00967ca7678708055350551c8484b0955de3d8f6d",
    "cphast/battery_states_16_46_36_sample50.csv": "ea41114c5babf679b69183e4fc99eff839c390865a0e5255009eca370df8de18",
    "fracture_bench/fracture_bench_dataset2_scripts.zip": "9bf87d6286e036cc2af843d61ba2265bfbc408d162f846b13fbeeccc8556b144",
}
for rel, digest in expected.items():
    assert hashlib.sha256((HERE / rel).read_bytes()).hexdigest() == digest, rel

manifest = json.loads((HERE / "cphast" / "SHA256_MANIFEST.json").read_text())
assert manifest["total_files"] == 1461
splits = json.loads((HERE / "cphast" / "splits.json").read_text())
assert len(splits) == 6
with (HERE / "cphast" / "battery_states_16_46_36_sample50.csv").open(encoding="utf-8", newline="") as f:
    assert len(list(csv.DictReader(f))) == 50

try:
    import pyarrow.parquet as pq
    table = pq.read_table(HERE / "cphast" / "battery_states_16_46_36.parquet")
    assert table.num_rows == 2232 and table.num_columns == 15
except ModuleNotFoundError:
    pass

factory_size = json.loads((HERE / "factorynet" / "factorynet_size.json").read_text())
ds_size = factory_size["size"]["dataset"]
assert ds_size["num_bytes_original_files"] == 13687820412
assert ds_size["num_rows"] == 40592518

ego = json.loads((HERE / "egosteer_correction" / "current_summary.json").read_text())
assert len(ego) == 8
assert sum(v["total_episodes"] for v in ego.values()) == 3001216
assert sum(v["total_frames"] for v in ego.values()) == 974544367

print("OK: D142-D144, P134-P136, D141 correction, 137/136 core rows, artifacts verified")
