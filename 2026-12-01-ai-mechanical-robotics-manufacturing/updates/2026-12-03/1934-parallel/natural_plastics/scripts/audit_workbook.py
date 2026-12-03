#!/usr/bin/env python3
"""Extract and audit the CC BY 4.0 Zenodo workbook at record 20807885."""

from __future__ import annotations

import binascii
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw"
DERIVED = ROOT / "derived"

SHEETS = {
    "Design_Space_Train": [
        "sample_id", "mmt_fraction", "cnf_fraction", "gelatin_fraction",
        "glycerol_fraction", "grade",
    ],
    "Design_Space_Test": [
        "sample_id", "mmt_fraction", "cnf_fraction", "gelatin_fraction",
        "glycerol_fraction", "grade",
    ],
    "Active_Learning_Train": [
        "sample_id", "mmt_wt_pct", "cnf_wt_pct", "gelatin_wt_pct",
        "glycerol_wt_pct", "tvis_pct", "tir_pct", "tuv_pct", "rr",
        "sigma_u_mpa", "epsilon_f_pct", "e_mpa", "alpha", "beta",
    ],
    "Active_Learning_Test": [
        "sample_id", "mmt_wt_pct", "cnf_wt_pct", "gelatin_wt_pct",
        "glycerol_wt_pct", "tvis_pct", "tir_pct", "tuv_pct", "rr",
        "sigma_u_mpa", "epsilon_f_fraction", "e_mpa", "alpha", "beta",
    ],
    "DS_Model_Expansion": [
        "sample_id", "mmt_wt_pct", "cnf_wt_pct", "chitosan_wt_pct",
        "gelatin_wt_pct", "glycerol_wt_pct", "grade",
    ],
    "AL_Model_Expansion": [
        "sample_id", "mmt_wt_pct", "cnf_wt_pct", "chitosan_wt_pct",
        "gelatin_wt_pct", "glycerol_wt_pct", "tvis_pct", "tir_pct",
        "tuv_pct", "rr", "sigma_u_mpa", "epsilon_f_pct", "e_mpa",
        "alpha", "beta",
    ],
}

COMPOSITION_FIELDS = {
    "Design_Space_Train": ["mmt_fraction", "cnf_fraction", "gelatin_fraction", "glycerol_fraction"],
    "Design_Space_Test": ["mmt_fraction", "cnf_fraction", "gelatin_fraction", "glycerol_fraction"],
    "Active_Learning_Train": ["mmt_wt_pct", "cnf_wt_pct", "gelatin_wt_pct", "glycerol_wt_pct"],
    "Active_Learning_Test": ["mmt_wt_pct", "cnf_wt_pct", "gelatin_wt_pct", "glycerol_wt_pct"],
    "DS_Model_Expansion": ["mmt_wt_pct", "cnf_wt_pct", "chitosan_wt_pct", "gelatin_wt_pct", "glycerol_wt_pct"],
    "AL_Model_Expansion": ["mmt_wt_pct", "cnf_wt_pct", "chitosan_wt_pct", "gelatin_wt_pct", "glycerol_wt_pct"],
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def composition(row: dict, fields: list[str]) -> tuple[float, ...]:
    return tuple(float(row[field]) for field in fields)


def main() -> None:
    DERIVED.mkdir(exist_ok=True)
    workbook_path = RAW / "Dataset.xlsx"
    workbook = load_workbook(workbook_path, read_only=True, data_only=True)
    extracted: dict[str, list[dict]] = {}
    inventory: list[dict] = []

    for sheet_name, fields in SHEETS.items():
        sheet = workbook[sheet_name]
        rows: list[dict] = []
        for values in sheet.iter_rows(min_row=3, values_only=True):
            values = values[: len(fields)]
            if not values or values[0] is None:
                continue
            rows.append(dict(zip(fields, values)))
        extracted[sheet_name] = rows
        out_path = DERIVED / f"{sheet_name.lower()}.csv"
        with out_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

        comp_fields = COMPOSITION_FIELDS[sheet_name]
        complete_rows = [row for row in rows if all(row[field] is not None for field in comp_fields)]
        comp_counter = Counter(composition(row, comp_fields) for row in complete_rows)
        inventory.append(
            {
                "sheet": sheet_name,
                "data_rows": len(rows),
                "complete_composition_rows": len(complete_rows),
                "incomplete_composition_rows": len(rows) - len(complete_rows),
                "columns": len(fields),
                "composition_fields": len(comp_fields),
                "unique_compositions": len(comp_counter),
                "duplicate_composition_rows": sum(count - 1 for count in comp_counter.values()),
                "max_composition_repeat": max(comp_counter.values()),
            }
        )

    with (DERIVED / "workbook_inventory.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(inventory[0]))
        writer.writeheader()
        writer.writerows(inventory)

    design_train = extracted["Design_Space_Train"]
    design_test = extracted["Design_Space_Test"]
    active_train = extracted["Active_Learning_Train"]
    active_test = extracted["Active_Learning_Test"]
    design_fields = ["mmt_fraction", "cnf_fraction", "gelatin_fraction", "glycerol_fraction"]
    active_fields = ["mmt_wt_pct", "cnf_wt_pct", "gelatin_wt_pct", "glycerol_wt_pct"]

    design_train_comps = {composition(row, design_fields) for row in design_train}
    design_test_comps = {composition(row, design_fields) for row in design_test}
    active_train_by_comp: dict[tuple[float, ...], list[dict]] = {}
    for row in active_train:
        active_train_by_comp.setdefault(composition(row, active_fields), []).append(row)

    test_overlap_rows: list[dict] = []
    transformed_label_matches = 0
    direct_tir_tuv_matches = 0
    swapped_tir_tuv_matches = 0
    for test in active_test:
        comp = composition(test, active_fields)
        matches = active_train_by_comp.get(comp, [])
        matched_train_ids: list[int] = []
        match_modes: list[str] = []
        for train in matches:
            common = (
                train["tvis_pct"] == test["tvis_pct"]
                and train["rr"] == test["rr"]
                and train["sigma_u_mpa"] == test["sigma_u_mpa"]
                and train["e_mpa"] == test["e_mpa"]
                and train["alpha"] == test["alpha"]
                and train["beta"] == test["beta"]
                and round(float(train["epsilon_f_pct"]) / 100, 2) == test["epsilon_f_fraction"]
            )
            direct = common and train["tir_pct"] == test["tir_pct"] and train["tuv_pct"] == test["tuv_pct"]
            swapped = common and train["tir_pct"] == test["tuv_pct"] and train["tuv_pct"] == test["tir_pct"]
            if direct or swapped:
                matched_train_ids.append(int(train["sample_id"]))
                match_modes.append("direct" if direct else "tir_tuv_swapped")
        if matched_train_ids:
            transformed_label_matches += 1
            direct_tir_tuv_matches += "direct" in match_modes
            swapped_tir_tuv_matches += "tir_tuv_swapped" in match_modes
        test_overlap_rows.append(
            {
                "test_sample_id": test["sample_id"],
                "exact_composition_in_train": bool(matches),
                "train_rows_same_composition": len(matches),
                "transformed_label_match": bool(matched_train_ids),
                "matching_train_sample_ids": ";".join(map(str, matched_train_ids)),
                "match_modes": ";".join(match_modes),
            }
        )

    with (DERIVED / "active_test_overlap.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(test_overlap_rows[0]))
        writer.writeheader()
        writer.writerows(test_overlap_rows)

    raw_bytes = workbook_path.read_bytes()
    audit = {
        "record": {
            "doi": "10.5281/zenodo.20807885",
            "record_created": "2026-06-23T16:17:49.223561+00:00",
            "record_updated": "2026-11-24T16:41:17.313366+00:00",
            "metadata_publication_date": "2026-11-16",
            "explicit_version": None,
            "license": "CC BY 4.0",
            "resource_type": "publication",
        },
        "workbook": {
            "bytes": len(raw_bytes),
            "md5": hashlib.md5(raw_bytes).hexdigest(),
            "sha256": hashlib.sha256(raw_bytes).hexdigest(),
            "crc32": f"{binascii.crc32(raw_bytes) & 0xFFFFFFFF:08x}",
            "sheets": inventory,
            "total_data_rows_across_sheets": sum(item["data_rows"] for item in inventory),
        },
        "design_space_split": {
            "train_rows": len(design_train),
            "test_rows": len(design_test),
            "exact_composition_overlap": len(design_train_comps & design_test_comps),
            "train_grade_counts": dict(Counter(row["grade"] for row in design_train)),
            "test_grade_counts": dict(Counter(row["grade"] for row in design_test)),
        },
        "active_learning_split": {
            "train_rows": len(active_train),
            "train_unique_compositions": len(active_train_by_comp),
            "test_rows": len(active_test),
            "test_rows_with_exact_train_composition": sum(bool(active_train_by_comp.get(composition(row, active_fields))) for row in active_test),
            "test_rows_matching_a_train_row_after_documented_column_transform": transformed_label_matches,
            "direct_tir_tuv_matches": direct_tir_tuv_matches,
            "swapped_tir_tuv_matches": swapped_tir_tuv_matches,
            "interpretation": "The published workbook's active-learning test sheet is not composition-disjoint. Every test composition occurs in train; 15/15 rows reproduce a train row's labels after epsilon percent-to-fraction conversion, with TIR/TUV swapped in 14/15 rows. Do not use these two sheets as a leakage-free benchmark without a corrected manifest from the authors.",
        },
        "paper_experiment": {
            "original_paper_doi": "10.1038/s41565-024-01635-z",
            "protocol_doi": "10.1038/s41596-026-01449-4",
            "svm_robot_fabricated_library": 286,
            "reported_svm_suggested_a_grade_success": ">94%",
            "reported_active_learning_loops": 14,
            "reported_robot_fabricated_active_learning_samples": 135,
            "reported_champion_ann_mre": "about 17%",
            "reported_cross_validation": "fivefold on real plus augmented training points",
        },
        "reproducibility_boundary": {
            "zenodo_file_count": 1,
            "zenodo_contains_code": False,
            "note": "The 2026 protocol states that model-training data and Python code are archived at this DOI, but the fixed record currently exposes only Dataset.xlsx. A repository URL is metadata, not a versioned code file in the record.",
        },
    }
    assert audit["workbook"]["md5"] == "01e6668f7076129fe7bf13ab79482267"
    assert audit["design_space_split"]["exact_composition_overlap"] == 0
    assert audit["active_learning_split"]["test_rows_with_exact_train_composition"] == 15
    assert transformed_label_matches == 15
    with (DERIVED / "audit_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")

    source_rows = []
    for path in sorted(RAW.iterdir()):
        if path.is_file():
            source_rows.append({"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size, "sha256": sha256(path)})
    with (DERIVED / "source_manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "bytes", "sha256"])
        writer.writeheader()
        writer.writerows(source_rows)
    print(json.dumps({"status": "PASS", "sheets": len(inventory), "rows": audit["workbook"]["total_data_rows_across_sheets"], "active_test_exact_overlap": 15}))


if __name__ == "__main__":
    main()
