#!/usr/bin/env python3
"""Independent structural/split audit of the official Zenodo v1.0.0 package."""

from __future__ import annotations

import hashlib
import csv
import json
from pathlib import Path
import zipfile

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor


ROOT = Path(__file__).resolve().parent
RAW_ZIP = ROOT / "raw" / "Data-efficient_ISE_mitigation_ML.zip"
DATA = ROOT / "extracted" / "data"
DERIVED = ROOT / "derived"

FEATURES = [
    "Pmax_mN", "h_max", "Stiffness_mN_nm", "H_GPa", "Er_GPa", "hc_nm", "Ac_um2",
    "Fit_R_Squared", "Fit_A", "Fit_hf_nm", "Fit_m", "Epsilon", "Fit_hf/hmax",
    "H_GPa / Er_GPa", "hc / hmax", "Pmax_mN/(Stiffness_mN_nm**2)",
    "W_tot_pJ", "W_el_pJ", "W_p_pJ", "Plasticity_Index", "Fit_n_load",
]


def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def finite_eligible(df: pd.DataFrame) -> pd.DataFrame:
    h = pd.to_numeric(df["H_GPa"], errors="coerce")
    hc = pd.to_numeric(df["hc_nm"], errors="coerce")
    return df.loc[np.isfinite(h) & np.isfinite(hc)].copy()


def row_stats(path: Path) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(path)
    valid = finite_eligible(df)
    return df, {
        "path": str(path.relative_to(ROOT)),
        "bytes": path.stat().st_size,
        "rows_raw": int(len(df)),
        "rows_finite_H_and_hc": int(len(valid)),
        "columns": int(len(df.columns)),
        "materials": sorted(map(str, df["Material"].dropna().unique())) if "Material" in df else [],
        "target_load_counts_valid": {
            str(float(k)): int(v) for k, v in valid["Target_Load"].value_counts().sort_index().items()
        },
    }


def main() -> None:
    DERIVED.mkdir(exist_ok=True)

    with zipfile.ZipFile(RAW_ZIP) as zf:
        archive = {
            "members": len(zf.infolist()),
            "uncompressed_bytes": sum(i.file_size for i in zf.infolist()),
            "contains_compiled_python": any(i.filename.endswith(".pyc") for i in zf.infolist()),
        }

    train_all, train_stats = row_stats(DATA / "training" / "data_ISE_n.csv")
    validation = {}
    validation_frames = {}
    for path in sorted((DATA / "validation").glob("*_results_n.csv")):
        df, stats = row_stats(path)
        validation[path.stem.removesuffix("_results_n")] = stats
        validation_frames[path.stem.removesuffix("_results_n")] = df

    valid_train = train_all.dropna(subset=FEATURES + ["Perfect_H_GPa"]).copy()
    train, dev = train_test_split(valid_train, test_size=0.10, random_state=42)
    train_keys = set(zip(train["Material"], train["Target_Load"]))
    dev_keys = set(zip(dev["Material"], dev["Target_Load"]))

    manifest = pd.concat([
        train.assign(split="train"),
        dev.assign(split="development"),
    ])[ ["N", "Material", "Target_Load", "File_Path", "split"] ].sort_values("N")
    manifest.to_csv(DERIVED / "split_manifest_seed42.csv", index=False)

    # Independent, deliberately simple no-augmentation smoke test. This is not
    # presented as a reproduction of the paper's augmented five-seed tables.
    external = finite_eligible(validation_frames["steel_spec"])
    external_ref = float(
        external.loc[external["Target_Load"] == external["Target_Load"].max(), "H_GPa"].mean()
    )
    smoke_rows = []
    smoke_models = {
        "ridge_original_rows": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
        "rf_original_rows": RandomForestRegressor(
            n_estimators=100, min_samples_leaf=2, random_state=42, n_jobs=-1
        ),
    }
    for name, model in smoke_models.items():
        model.fit(train[FEATURES], train["Perfect_H_GPa"])
        for subset, frame, target in (
            ("development", dev, dev["Perfect_H_GPa"].to_numpy()),
            ("external_steel", external, np.full(len(external), external_ref)),
        ):
            pred = model.predict(frame[FEATURES])
            smoke_rows.append({
                "model": name,
                "subset": subset,
                "rows": len(frame),
                "rmse_GPa": float(np.sqrt(np.mean((pred - target) ** 2))),
                "mape_percent": float(np.mean(np.abs((pred - target) / target)) * 100),
                "training_augmentation": "none",
                "split_seed": 42,
            })
    pd.DataFrame(smoke_rows).to_csv(DERIVED / "independent_smoke_results.csv", index=False)

    internal_validation = pd.concat(
        [validation_frames[x] for x in ("e212", "e426", "e841")], ignore_index=True
    )
    # The two exports encode the same identifiers with POSIX vs Windows separators.
    normalize_path = lambda x: str(x).replace("\\", "/")
    train_paths = set(train_all["File_Path"].map(normalize_path))
    validation_paths = set(internal_validation["File_Path"].map(normalize_path))
    all_validation_paths = set(pd.concat(list(validation_frames.values()), ignore_index=True)["File_Path"].map(normalize_path))
    published_unique_paths = train_paths | all_validation_paths
    validation_only_training_steel_paths = validation_paths - train_paths

    references = {
        str(material): sorted(map(float, rows["Perfect_H_GPa"].dropna().unique()))
        for material, rows in valid_train.groupby("Material")
    }

    result = {
        "official_package": {
            "bytes": RAW_ZIP.stat().st_size,
            "md5": digest(RAW_ZIP, "md5"),
            "sha256": digest(RAW_ZIP, "sha256"),
            **archive,
        },
        "csvs": {"training": train_stats, "validation": validation},
        "paper_protocol_reproduction": {
            "eligible_training_rows": int(len(valid_train)),
            "split_seed": 42,
            "training_rows": int(len(train)),
            "development_rows": int(len(dev)),
            "feature_count": len(FEATURES),
            "run_seeds": [42, 43, 44, 45, 46],
            "material_load_groups_train": len(train_keys),
            "material_load_groups_development": len(dev_keys),
            "development_groups_also_in_training": len(dev_keys & train_keys),
            "reference_targets_GPa": references,
        },
        "identity_audit": {
            "training_file_paths": len(train_paths),
            "three_training_steel_validation_file_paths": len(validation_paths),
            "training_paths_also_in_validation_files": len(train_paths & validation_paths),
            "training_steel_validation_is_not_independent": train_paths <= validation_paths,
            "training_steel_validation_only_paths": sorted(validation_only_training_steel_paths),
            "published_unique_physical_paths_inventory": len(published_unique_paths),
            "paper_scoring_rows": 1163,
            "external_steel_valid_rows": int(len(finite_eligible(validation_frames["steel_spec"]))),
            "fused_silica_valid_rows": int(len(finite_eligible(validation_frames["glass"]))),
            "physical_material_states": 5,
        },
        "independent_smoke_test": smoke_rows,
        "risk_notes": [
            "The 90/10 development split is row-random within the same three specimens and loads; all 21 material-load groups occur in both partitions.",
            "The E212 and E426 validation CSVs repeat training paths; E841 repeats the training paths except for four 5 mN records (Test4/32/48/51.csv) that are absent from the training export and not part of the paper's reported N=303 scoring set. These exports are not independent specimen experiments.",
            "The fourth steel is a genuine material-level holdout with 346 finite records and an offset load schedule, but it is only one external steel and resembles the hardest training steel.",
            "Each steel supplies one specimen-level target repeated over hundreds of indentations; 782 rows are not 782 independent material states.",
            "The release contains processed per-indentation tables and identifiers, not the raw load-displacement curves named by File_Path.",
            "The official ZIP contains one compiled .pyc file; it is preserved only inside the byte-identical archive and excluded from the extracted delivery tree.",
        ],
    }

    assert result["official_package"]["md5"] == "9f0ec77556417696be7df31061bc0e59"
    assert result["paper_protocol_reproduction"]["eligible_training_rows"] == 782
    assert (result["paper_protocol_reproduction"]["training_rows"], result["paper_protocol_reproduction"]["development_rows"]) == (703, 79)
    assert result["paper_protocol_reproduction"]["development_groups_also_in_training"] == 21
    assert result["identity_audit"]["external_steel_valid_rows"] == 346
    assert result["identity_audit"]["fused_silica_valid_rows"] == 35
    assert result["identity_audit"]["published_unique_physical_paths_inventory"] == 1180
    assert len(result["identity_audit"]["training_steel_validation_only_paths"]) == 4

    (DERIVED / "audit_summary.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    manifest_rows = []
    for path in sorted([*RAW_ZIP.parent.rglob("*"), *(ROOT / "extracted").rglob("*"), *DERIVED.rglob("*")]):
        if not path.is_file():
            continue
        rel = str(path.relative_to(ROOT))
        if rel.startswith("extracted/data/"):
            license_name = "CC BY 4.0"
        elif rel.startswith("extracted/"):
            license_name = "MIT"
        elif rel.startswith("raw/"):
            license_name = "mixed: data CC BY 4.0; code MIT"
        else:
            license_name = "local audit output"
        manifest_rows.append({
            "path": rel,
            "bytes": path.stat().st_size,
            "sha256": digest(path, "sha256"),
            "license_or_status": license_name,
            "source": "https://zenodo.org/records/23472790" if not rel.startswith("derived/") else "derived from official v1.0.0",
        })
    with (ROOT / "source_manifest.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=manifest_rows[0].keys())
        writer.writeheader()
        writer.writerows(manifest_rows)


if __name__ == "__main__":
    main()
