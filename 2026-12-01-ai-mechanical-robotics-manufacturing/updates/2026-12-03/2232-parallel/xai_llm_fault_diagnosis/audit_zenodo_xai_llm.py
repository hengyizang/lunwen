#!/usr/bin/env python3
"""Independent, network-free audit of the official Zenodo v1.0 bundle."""

from __future__ import annotations

import csv
import hashlib
import json
import statistics
import zipfile
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ZIP = HERE / "xai_llm_v1.0.zip"
META = HERE / "zenodo_24284077.json"
ROOT = next((HERE / "xai_llm_extracted").iterdir())


def digest(path: Path, name: str) -> str:
    h = hashlib.new(name)
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


meta = json.loads(META.read_text(encoding="utf-8"))
remote_file = meta["files"][0]
with zipfile.ZipFile(ZIP) as zf:
    bad_member = zf.testzip()
    zip_members = len(zf.infolist())
    uncompressed_bytes = sum(i.file_size for i in zf.infolist())

final_rows = csv_rows(ROOT / "results/llm/final_results.csv")
clean_alignment: dict[str, dict[str, dict[str, float | int]]] = {}
for dataset in ("TEP", "CWRU"):
    clean_alignment[dataset] = {}
    clean = [
        r
        for r in final_rows
        if r["dataset"] == dataset and "_clean_" in r["run_block"] and r["final_status"] == "response"
    ]
    for condition in ("plain", "xai_grounded", "xai_uncertainty_grounded"):
        rows = [r for r in clean if r["condition"] == condition]
        clean_alignment[dataset][condition] = {
            "n": len(rows),
            "EA_at_1": sum(float(r["top1_faithfulness"]) for r in rows) / len(rows),
            "recall_faithfulness": sum(float(r["faithfulness"]) for r in rows) / len(rows),
            "rank_correlation": sum(float(r["rank_correlation"]) for r in rows) / len(rows),
            "hallucination_rate": sum(float(r["hallucination_rate"]) for r in rows) / len(rows),
        }

cross_load = json.loads((ROOT / "results/validation/cwru_cross_load.json").read_text(encoding="utf-8"))[
    "DE+FE+BA"
]
cross_load_summary: dict[str, dict[str, float | int]] = {}
for condition in ("same_recording_0hp", "load_1hp", "load_2hp", "load_3hp"):
    f1 = [seed[condition]["macro_f1"] for seed in cross_load.values()]
    accuracy = [seed[condition]["accuracy"] for seed in cross_load.values()]
    cross_load_summary[condition] = {
        "seeds": len(f1),
        "macro_f1_mean": statistics.mean(f1),
        "macro_f1_sample_sd": statistics.stdev(f1),
        "accuracy_mean": statistics.mean(accuracy),
    }

tep_rows = csv_rows(ROOT / "results/classifiers/tep_classifier_comparison.csv")
tep_classifier_summary: dict[str, dict[str, float | int]] = {}
for model in sorted({r["Model"] for r in tep_rows}):
    vals = [float(r["Val_F1"]) for r in tep_rows if r["Model"] == model]
    tep_classifier_summary[model] = {
        "fold_seed_records": len(vals),
        "val_macro_f1_mean": statistics.mean(vals),
        "val_macro_f1_sample_sd": statistics.stdev(vals),
    }

overlap = json.loads((ROOT / "results/validation/cwru_window_overlap.json").read_text(encoding="utf-8"))

audit = {
    "audit_scope": "official Zenodo software/results bundle; no raw TEP or CWRU signals included",
    "zenodo": {
        "concept_doi": meta["conceptdoi"],
        "version_doi": meta["doi"],
        "version": meta["metadata"]["version"],
        "publication_date": meta["metadata"]["publication_date"],
        "created": meta["created"],
        "modified": meta["modified"],
        "license": meta["metadata"]["license"]["id"],
        "record_id": meta["id"],
    },
    "archive": {
        "filename": ZIP.name,
        "bytes": ZIP.stat().st_size,
        "official_md5": remote_file["checksum"].removeprefix("md5:"),
        "computed_md5": digest(ZIP, "md5"),
        "computed_sha256": digest(ZIP, "sha256"),
        "zip_members": zip_members,
        "uncompressed_bytes": uncompressed_bytes,
        "crc_test": "pass" if bad_member is None else f"fail:{bad_member}",
    },
    "llm_records": {
        "rows": len(final_rows),
        "unique_record_ids": len({r["record_id"] for r in final_rows}),
        "by_dataset": dict(Counter(r["dataset"] for r in final_rows)),
        "by_model": dict(Counter(r["model_name"] for r in final_rows)),
        "by_condition": dict(Counter(r["condition"] for r in final_rows)),
        "by_status": dict(Counter(r["final_status"] for r in final_rows)),
        "clean_alignment_recomputed": clean_alignment,
    },
    "tep_classifier_recomputed": tep_classifier_summary,
    "cwru_cross_load_recomputed": cross_load_summary,
    "cwru_reported_window_level_fold_overlap": overlap,
    "interpretation": {
        "tep_split": "run-grouped folds; training/testing simulator seeds are non-overlapping at source",
        "cwru_main_split": "chronological segments from the same 0 hp recordings; separately windowed before evaluation",
        "cwru_original_cv_warning": "the archived diagnostic reports 70 validation windows per fold sharing raw samples with training windows (about 4.8%)",
        "cwru_corrected_cv": "the later raw-segment fold_data implementation generates windows only after disjoint segment slicing",
        "external_generalization": "0 hp training to independent 1/2/3 hp recordings; 3 hp macro-F1 collapses to about 0.515 across five seeds",
    },
}

assert audit["archive"]["official_md5"] == audit["archive"]["computed_md5"]
assert audit["archive"]["bytes"] == remote_file["size"]
assert audit["archive"]["crc_test"] == "pass"
assert audit["llm_records"]["rows"] == 1296
assert audit["llm_records"]["unique_record_ids"] == 1296

out = HERE / "audit_results.json"
out.write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(out)
