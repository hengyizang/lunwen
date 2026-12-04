from __future__ import annotations

import csv
import hashlib
import json
import zipfile
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


datasets = rows(ROOT / "datasets.csv")
papers = rows(ROOT / "papers" / "papers.csv")
assert len(datasets) == 208, len(datasets)
assert len(papers) == 203, len(papers)
assert {r["dataset_id"] for r in datasets} >= {"D213", "D214", "D215"}
assert {r["paper_id"] for r in papers} >= {"P203"}

sp = json.loads((BATCH / "gads_secom" / "profile.json").read_text())
assert (sp["records"], sp["sensor_columns"], sp["fail_label_1"]) == (1567, 590, 104)
assert sp["raw_zip_sha256"] == "eea568baf3c2229096d7d294cf0b096b5502bd96d92c0b80a65b84714059be8e"
clean = pd.read_csv(BATCH / "gads_secom" / "secom_clean_representative_200.csv.gz")
assert clean.shape == (200, 592)
assert clean.label.value_counts().to_dict() == {-1: 187, 1: 13}

data_record = json.loads((BATCH / "microgrid_fault" / "dataset_record_24785173.json").read_text())
software_record = json.loads((BATCH / "microgrid_fault" / "software_record_24785618.json").read_text())
assert data_record["metadata"]["doi"] == "10.5281/zenodo.24785173"
assert data_record["metadata"]["version"] == "1.0"
assert data_record["metadata"]["publication_date"] == "2026-12-03"
assert sum(x["size"] for x in data_record["files"]) == 5_020_348_981
assert software_record["metadata"]["doi"] == "10.5281/zenodo.24785618"
assert software_record["metadata"]["license"]["id"] == "mit-license"
code = BATCH / "microgrid_fault" / "code_v1.0.0.zip"
assert code.stat().st_size == 214_912
assert sha256(code) == "8ac898a74e3739a950c3c55dc14a7564e368df1363b4d2f19010f6a67dac8390"
with zipfile.ZipFile(code) as zf:
    provenance = zf.read("nmg-fault-diagnosis-protection-v1.0.0/docs/CODE_PROVENANCE.md").decode()
assert "detection b = 65, c = 24" in provenance
assert "998 non-converged runs of 192,717" in provenance

lp = json.loads((BATCH / "composite_beam" / "profile.json").read_text())
assert (lp["rows"], lp["columns"], lp["missing_cells"], lp["duplicate_rows"]) == (10000, 24, 0, 0)
assert lp["official_zip_sha256"] == "90c54d29e2385b0e2a6fe5f05fa93a84d30e4b1074e0f6edad555bb725c4452d"
rep = pd.read_csv(BATCH / "composite_beam" / "audit" / "data__representative_200.csv")
assert rep.shape == (200, 24) and rep.material.value_counts().to_dict() == {"GFRP": 100, "CFRP": 100}
results = pd.read_csv(BATCH / "composite_beam" / "audit" / "data__train_and_tune_v2_results.csv")
svr = results[(results["mode"] == "physics") & (results["model"] == "Support Vector Regressor")].iloc[0]
assert abs(svr.test_R2 - 0.99977) < 1e-8 and abs(svr.MAPE_pct - 0.803) < 1e-8
exp = pd.read_csv(BATCH / "composite_beam" / "audit" / "data__experimental_ml_benchmark.csv")
y = exp.P_Southwell_kg
def mape(col: str) -> float:
    return float(((exp[col] - y).abs() / y).mean() * 100)
assert abs(mape("P_RF_Physics_kg") - 13.6609115321) < 1e-8
assert abs(mape("P_FEA_Eigen_kg") - 11.0128747242) < 1e-8

print("PASS: 208 datasets, 203 papers; D213-D215/P203 artifacts, versions, hashes and metrics verified")
