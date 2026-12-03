#!/usr/bin/env python3
"""Independent integrity/metric audit of the official Zenodo v2 archive."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ZIP = ROOT / "raw" / "zenodo_fatigue_LOMO_v2.0.0.zip"
X = ROOT / "extracted"


def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def rows(rel: str) -> list[dict[str, str]]:
    with (X / rel).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def manifest_ok() -> tuple[int, list[str]]:
    failures = []
    count = 0
    for line in (X / "MANIFEST.sha256").read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        expected, rel = line.split(None, 1)
        rel = rel.strip().lstrip("*")
        p = X / rel
        count += 1
        if not p.is_file() or digest(p, "sha256") != expected:
            failures.append(rel)
    return count, failures


zip_md5 = digest(ZIP, "md5")
zip_sha256 = digest(ZIP, "sha256")
assert zip_md5 == "9921e352308bceb539bd06fd2da5e9b5"
assert zip_sha256 == "bcd06dc7a3eb87ae97830d126cacf562f3be17256aac2a7797d395965b6d286f"

manifest_count, failures = manifest_ok()
assert not failures

headline = rows("results/arms/A1_propcorr/results_final.csv")
def select(model: str, protocol: str) -> dict[str, str]:
    return next(r for r in headline if r["model"] == model and r["protocol"] == protocol and r["subset"] == "all")

xgb_random = select("XGBoost", "random")
xgb_lomo = select("XGBoost", "lomo")
rf_lomo = select("RandomForest", "lomo")
assert int(xgb_lomo["n_eval"]) == 1152
assert abs(float(xgb_random["R2"]) - 0.8677) < 1e-9
assert abs(float(xgb_lomo["R2"]) - 0.6444) < 1e-9

domains = rows("data/domain_map/material_groups.csv")
assert len(domains) == 41
released_domain_map_tests = sum(int(r["n"]) for r in domains)
assert released_domain_map_tests == 1167
audit_manifest = rows("data/audit/audit_manifest.csv")
removed_records = [r for r in audit_manifest if r["kind"] == "removed"]
assert len(removed_records) == 15
assert released_domain_map_tests - len(removed_records) == 1152

external = rows("results/external/primary/metrics_per_alloy.csv")
def ext(model: str) -> dict[str, str]:
    return next(r for r in external if r["model"] == model and r["alloy"] == "pooled (328)")

hybrid_external = ext("hybrid-ens3")
assert int(hybrid_external["n"]) == 328
assert abs(float(hybrid_external["R2"]) - 0.6651547265751425) < 1e-9

source_checksum_lines = [
    line for line in (X / "SOURCE_CHECKSUMS.sha256").read_text().splitlines()
    if line.strip() and not line.startswith("#")
]
assert len(source_checksum_lines) == 1170

audit = {
    "candidate_status": "PASS",
    "record_doi": "10.5281/zenodo.24485312",
    "release_version": "2",
    "published_modified": "2026-11-23",
    "official_zip": {
        "bytes": ZIP.stat().st_size,
        "md5": zip_md5,
        "sha256": zip_sha256,
    },
    "upstream_manifest": {"entries_verified": manifest_count, "failures": failures},
    "source_dataset_checksums": len(source_checksum_lines),
    "benchmark": {
        "tests": 1152,
        "released_domain_map_tests_before_v2_removals": released_domain_map_tests,
        "v2_removed_records": len(removed_records),
        "domains": len(domains),
        "nominal_materials": 40,
        "xgboost_random": {"R2": float(xgb_random["R2"]), "RMSE": float(xgb_random["RMSE"]), "n": int(xgb_random["n_eval"])},
        "xgboost_lomo": {"R2": float(xgb_lomo["R2"]), "RMSE": float(xgb_lomo["RMSE"]), "n": int(xgb_lomo["n_eval"])},
        "random_forest_lomo": {"R2": float(rf_lomo["R2"]), "RMSE": float(rf_lomo["RMSE"]), "n": int(rf_lomo["n_eval"])},
        "external_five_alloys": {"n": 328, "hybrid_ens3_R2": float(hybrid_external["R2"]), "hybrid_ens3_RMSE": float(hybrid_external["RMSE"])},
    },
}
(ROOT / "audit_summary.json").write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
print(json.dumps(audit, indent=2, sort_keys=True))
