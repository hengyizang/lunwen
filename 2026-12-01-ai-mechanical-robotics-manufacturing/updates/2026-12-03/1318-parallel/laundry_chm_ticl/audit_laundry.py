#!/usr/bin/env python3
"""Independent structure, split, and saved-prediction audit for CHM-TICL data."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import zipfile
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT / "extracted"
ZIP_PATH = ROOT / "source" / "Supplementary_Material.zip"
CASES_PATH = PACKAGE / "Data" / "cases.parquet"
PREDICTOR_PATH = PACKAGE / "Tables" / "S3" / "S3a-predictor-dictionary.csv"
TEMPORAL_PRED_PATH = PACKAGE / "Tables" / "S4" / "temporal-predictions.parquet"
TEMPORAL_METRIC_PATH = PACKAGE / "Tables" / "S4" / "temporal-metrics.csv"
DETAILED_PATH = PACKAGE / "Tables" / "S9" / "surrogate-vs-detailed.parquet"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def metrics(y_true: pd.Series, y_pred: pd.Series) -> dict[str, float]:
    err = y_pred.astype(float) - y_true.astype(float)
    mae = err.abs().mean()
    rmse = math.sqrt((err**2).mean())
    denom = ((y_true.astype(float) - y_true.astype(float).mean()) ** 2).sum()
    r2 = 1 - (err**2).sum() / denom
    return {"MAE_kg": float(mae), "RMSE_kg": float(rmse), "R2": float(r2), "bias_kg": float(err.mean())}


def main() -> None:
    cases = pd.read_parquet(CASES_PATH)
    predictors = pd.read_csv(PREDICTOR_PATH).sort_values("model_order")
    feature_columns = predictors["field"].tolist()
    feature_frame = cases.copy()
    feature_frame["fabric_cotton_blend"] = (feature_frame["fabric"] == "cotton_blend").astype(float)
    feature_hash = pd.util.hash_pandas_object(feature_frame[feature_columns], index=False)

    split_summary = {}
    for split, frame in cases.groupby("split"):
        split_summary[split] = {
            "rows": int(len(frame)),
            "years": sorted(int(v) for v in frame["year"].unique()),
            "candidates": int(frame["candidate_id"].nunique()),
            "patches": int(frame["patch_id"].nunique()),
            "weather_windows": int(frame["window_id"].nunique()),
            "designs": int(frame["design_id"].nunique()),
        }

    sets = {
        split: {
            column: set(frame[column])
            for column in ["candidate_id", "patch_id", "window_id", "design_id"]
        }
        for split, frame in cases.groupby("split")
    }
    overlap = {}
    for left, right in [("train", "validation"), ("train", "test"), ("validation", "test")]:
        overlap[f"{left}_vs_{right}"] = {
            column: len(sets[left][column] & sets[right][column])
            for column in ["candidate_id", "patch_id", "window_id", "design_id"]
        }

    temporal_predictions = pd.read_parquet(TEMPORAL_PRED_PATH)
    temporal_metrics = pd.read_csv(TEMPORAL_METRIC_PATH)
    recomputed = {}
    for (model, evaluation), frame in temporal_predictions.groupby(["model", "evaluation"]):
        recomputed[f"{model}|{evaluation}"] = {
            "n": int(len(frame)),
            **metrics(frame["Q24_kg"], frame["prediction_kg"]),
        }

    metric_differences = {}
    for row in temporal_metrics.to_dict(orient="records"):
        key = f"{row['model']}|{row['evaluation']}"
        metric_differences[key] = {
            name: abs(float(row[name]) - recomputed[key][name])
            for name in ["MAE_kg", "RMSE_kg", "R2", "bias_kg"]
        }

    detailed = pd.read_parquet(DETAILED_PATH)
    detailed_metrics = metrics(detailed["detailed_Q24_kg"], detailed["predicted_Q24_kg"])

    derived_dir = ROOT / "derived"
    derived_dir.mkdir(exist_ok=True)
    test_subset_path = derived_dir / "temporal_test_stratified_312.csv"
    subset_columns = [
        "case_id", "candidate_id", "patch_id", "city", "design_id", "fabric",
        "window_id", "start_utc", "year", "split", *feature_columns, "Q24_kg",
    ]
    # fabric_cotton_blend is a documented model feature derived from the categorical fabric field.
    test_subset = (
        feature_frame.loc[feature_frame["split"] == "test", subset_columns]
        .sort_values(["year", "city", "design_id", "fabric", "case_id"])
        .groupby(["year", "city", "design_id", "fabric"], dropna=False)
        .head(1)
    )
    test_subset.to_csv(test_subset_path, index=False)

    with zipfile.ZipFile(ZIP_PATH) as archive:
        zip_members = archive.infolist()

    result = {
        "deposit": {
            "doi": "10.17632/6c7b7w57dh.1",
            "version": 1,
            "published": "2026-11-27",
            "license": "CC BY 4.0",
            "zip_bytes": ZIP_PATH.stat().st_size,
            "zip_sha256": sha256(ZIP_PATH),
            "official_zip_sha256": "158fb2226b1897fde7c2ab381702a16f2426f3964e56ed57267d93994fabaec3",
            "zip_members": len(zip_members),
            "zip_uncompressed_bytes": sum(member.file_size for member in zip_members),
            "derived_test_subset": {
                "path": "derived/temporal_test_stratified_312.csv",
                "rows": int(len(test_subset)),
                "bytes": test_subset_path.stat().st_size,
                "sha256": sha256(test_subset_path),
                "attribution": "Xin Wei, Pufan Song, Tianbao Wu, Ziyi Wang; DOI 10.17632/6c7b7w57dh.1; CC BY 4.0",
            },
        },
        "core_cases": {
            "rows": int(len(cases)),
            "columns": int(len(cases.columns)),
            "unique_case_ids": int(cases["case_id"].nunique()),
            "candidate_ids_in_cases": int(cases["candidate_id"].nunique()),
            "candidate_ids_in_public_index": int(pd.read_csv(PACKAGE / "Tables" / "S1" / "S1d-candidate-index.csv")["candidate_id"].nunique()),
            "patches": int(cases["patch_id"].nunique()),
            "cities": int(cases["city"].nunique()),
            "weather_windows_in_cases": int(cases["window_id"].nunique()),
            "designs": int(cases["design_id"].nunique()),
            "fabrics": int(cases["fabric"].nunique()),
            "predictors": len(feature_columns),
            "duplicate_complete_feature_vectors": int(feature_hash.duplicated().sum()),
            "feature_vectors_spanning_splits": int(cases.assign(_feature_hash=feature_hash).groupby("_feature_hash")["split"].nunique().gt(1).sum()),
            "split_summary": split_summary,
            "entity_overlap_across_splits": overlap,
        },
        "saved_prediction_audit": {
            "temporal_prediction_rows": int(len(temporal_predictions)),
            "recomputed": recomputed,
            "absolute_differences_from_reported": metric_differences,
            "detailed_physics_option_rows": int(len(detailed)),
            "detailed_physics_metrics_recomputed": detailed_metrics,
        },
        "risk_notes": [
            "The temporal split is genuinely year-disjoint: train 2016-2022, validation 2023, test 2024-2025; no weather-window ID or exact 60-feature vector crosses a split.",
            "The same 64 candidate sites, 64 neighbourhood patches and six facility designs occur in validation and test and are also present in training; the temporal test does not establish unseen-site or unseen-design generalization.",
            "Separate held-out-city and held-out-design experiments are deposited, but they use simulation labels rather than field-measured laundry yield.",
            "The 192-facility 'detailed physical verification' is detailed physics-model replay, not a physical field experiment.",
            "The landing-page statement of 5,616 representative weather windows is not the count of distinct window_id values in cases.parquet, which contains 3,432; this should be reported as a scope distinction pending author clarification.",
            "The public candidate index has 3,744 candidate locations, whereas cases.parquet contains 3,741 candidate IDs; the core ML table therefore does not contain cases for every indexed location.",
        ],
    }

    summary_path = ROOT / "audit_summary.json"
    summary_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    manifest_path = ROOT / "source_manifest.csv"
    delivery_files = [
        (
            ZIP_PATH,
            "complete official package",
            "https://data.mendeley.com/datasets/6c7b7w57dh/1",
            "CC BY 4.0",
            "official Mendeley file created 2026-11-27T12:33:11.415Z",
        ),
        (
            test_subset_path,
            "representative chronological test subset",
            "DOI 10.17632/6c7b7w57dh.1",
            "CC BY 4.0",
            "312 stratified test cases; one per year x city x design x fabric group; identifiers, 60 declared predictors and Q24_kg target",
        ),
        (
            ROOT / "audit_laundry.py",
            "independent audit code",
            "local audit",
            "not separately licensed",
            "verifies package structure, splits and saved metrics",
        ),
        (
            summary_path,
            "independent audit output",
            "local audit",
            "not separately licensed",
            "machine-readable results",
        ),
        (
            ROOT / "README.md",
            "candidate evidence note",
            "primary sources listed in file",
            "not separately licensed",
            "inclusion decision and limitations",
        ),
    ]
    with manifest_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["path", "role", "bytes", "sha256", "source", "license", "notes"])
        for path, role, source, licence, notes in delivery_files:
            writer.writerow(
                [path.relative_to(ROOT).as_posix(), role, path.stat().st_size, sha256(path), source, licence, notes]
            )

    checksum_paths = [path for path, *_ in delivery_files] + [manifest_path]
    (ROOT / "SHA256SUMS.txt").write_text(
        "\n".join(
            sorted(f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}" for path in checksum_paths)
        )
        + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
