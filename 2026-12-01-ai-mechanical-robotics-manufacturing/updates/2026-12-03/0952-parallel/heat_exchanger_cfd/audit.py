#!/usr/bin/env python3
"""Audit the fixed Mendeley v1 heat-exchanger manifold release."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pooled_metrics(observed: np.ndarray, predicted: np.ndarray) -> dict[str, float]:
    residual = predicted - observed
    return {
        "rmse": float(np.sqrt(np.mean(residual**2))),
        "mae": float(np.mean(np.abs(residual))),
        "mape_pct": float(np.mean(np.abs(residual / observed)) * 100),
        "max_ape_pct": float(np.max(np.abs(residual / observed)) * 100),
        "r2": float(1 - np.sum(residual**2) / np.sum((observed - observed.mean()) ** 2)),
    }


def additive_features(frame: pd.DataFrame) -> np.ndarray:
    names = [
        "Mass_Flow_In_kg_s",
        "A_mm",
        "D_in_mm",
        "D_collector_mm",
        "L_mm",
        "N_outlets",
    ]
    values = frame[names].to_numpy(float)
    values = values[:, np.ptp(values, axis=0) >= 1e-12]
    return np.column_stack([values, values**2, values[:, [0]] * values[:, 1:]])


def logo_additive_rsm(frame: pd.DataFrame) -> tuple[np.ndarray, dict[str, float]]:
    features = additive_features(frame)
    observed = frame["DeltaP_Pa"].to_numpy(float)
    predicted = np.full(len(frame), np.nan)
    for geometry in frame["Geometry_ID"].drop_duplicates():
        test = frame["Geometry_ID"].eq(geometry).to_numpy()
        train = ~test
        design = np.column_stack([np.ones(train.sum()), features[train]])
        beta = np.linalg.lstsq(design, observed[train], rcond=None)[0]
        predicted[test] = np.column_stack([np.ones(test.sum()), features[test]]) @ beta
    return predicted, pooled_metrics(observed, predicted)


def main() -> None:
    official_files = json.loads((ROOT / "files.json").read_text(encoding="utf-8"))
    source_rows: list[dict[str, object]] = []
    for item in official_files:
        path = RAW / item["filename"]
        expected = item["content_details"]["sha256_hash"]
        assert path.stat().st_size == item["size"]
        assert digest(path) == expected
        source_rows.append(
            {
                "filename": path.name,
                "bytes": path.stat().st_size,
                "sha256": expected,
                "created_date": item["content_details"]["created_date"],
            }
        )

    workbook = RAW / "Kolektor_ML_CFD_Ana_Calisma_Dosyasi.xlsx"
    source = pd.read_excel(workbook, sheet_name="CFD_AnaVeri", skiprows=3)
    prospective = pd.read_excel(workbook, sheet_name="Prospective_6")
    required = [
        "Mass_Flow_Out1_kg_s",
        "Mass_Flow_Out2_kg_s",
        "Mass_Flow_Out3_kg_s",
        "DeltaP_Pa",
    ]
    pilot_flows = source["Mass_Flow_In_kg_s"].isin([0.076, 0.092, 0.106])
    development = source[
        source["N_outlets"].eq(3)
        & pilot_flows
        & source[required].notna().all(axis=1)
    ].copy()
    assert len(source) == 44
    assert len(development) == 36
    assert development["Geometry_ID"].nunique() == 12
    assert development.groupby("Geometry_ID").size().eq(3).all()
    assert set(prospective["D_collector_mm"]).isdisjoint(set(development["D_collector_mm"]))

    logo_predictions, logo_metrics = logo_additive_rsm(development)
    development_output = development[
        ["Run_ID", "Geometry_ID", "Mass_Flow_In_kg_s", "DeltaP_Pa"]
    ].copy()
    development_output["independent_logo_prediction_delta_p_pa"] = logo_predictions
    development_output.to_csv(ROOT / "development_logo_predictions.csv", index=False)

    with zipfile.ZipFile(RAW / "preCFD_blind_predictions.zip") as archive:
        blind_bytes = archive.read("preCFD_blind_predictions.csv")
    blind = pd.read_csv(io.BytesIO(blind_bytes))
    merged = prospective.merge(blind, on="Case_ID", suffixes=("_observed", "_prediction"))
    assert len(merged) == 6
    ideal = merged["Mass_Flow_In_kg_s_observed"].to_numpy(float) / 3
    outlets = merged[
        ["Mass_Flow_Out1_kg_s", "Mass_Flow_Out2_kg_s", "Mass_Flow_Out3_kg_s"]
    ].to_numpy(float)
    observed_md_pct = np.max(np.abs(outlets / ideal[:, None] - 1), axis=1) * 100
    merged["Observed_MD_pct_recalculated"] = observed_md_pct
    merged["DeltaP_Absolute_Error_Pa"] = np.abs(
        merged["Predicted_DeltaP_Pa"] - merged["DeltaP_Pa"]
    )
    merged["MD_Absolute_Error_pp"] = np.abs(
        merged["Predicted_MD_pct"] - merged["Observed_MD_pct_recalculated"]
    )
    merged.to_csv(ROOT / "prospective_confirmation.csv", index=False)

    prospective_pressure = pooled_metrics(
        merged["DeltaP_Pa"].to_numpy(float),
        merged["Predicted_DeltaP_Pa"].to_numpy(float),
    )
    prospective_deviation = pooled_metrics(
        observed_md_pct,
        merged["Predicted_MD_pct"].to_numpy(float),
    )

    with (ROOT / "source_manifest.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(source_rows[0]))
        writer.writeheader()
        writer.writerows(source_rows)

    audit = {
        "official_release": {
            "doi": "10.17632/ckxxmj37v3.1",
            "version": 1,
            "published": "2026-11-18",
            "license": "CC BY 4.0",
            "files": len(source_rows),
            "bytes": sum(int(row["bytes"]) for row in source_rows),
        },
        "source_table": {
            "rows": len(source),
            "geometries": int(source["Geometry_ID"].nunique()),
        },
        "development": {
            "rows": len(development),
            "geometries": int(development["Geometry_ID"].nunique()),
            "runs_per_geometry": sorted(development.groupby("Geometry_ID").size().unique().tolist()),
            "independent_numpy_logo_additive_rsm": logo_metrics,
            "author_manifest_logo_additive_rsm": {
                "rmse_pa": 12.992,
                "mae_pa": 8.848,
                "r2": 0.99812,
            },
        },
        "prospective_confirmation": {
            "rows": len(merged),
            "new_collector_diameters_mm": sorted(prospective["D_collector_mm"].unique().tolist()),
            "pressure_drop": prospective_pressure,
            "maximum_flow_deviation_pct": prospective_deviation,
        },
        "provenance_caveat": (
            "The blind-prediction CSV and manifest state 2026-09-19, but the public repository "
            "file timestamps are 2026-11-17. This audit found no independently trusted pre-CFD "
            "timestamp, so prospective ordering relies on the authors' archived statement."
        ),
    }
    (ROOT / "audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
