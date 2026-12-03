#!/usr/bin/env python3
"""Deterministic audit of the Rangpur 11 kV feeder dataset tables.

This script uses only the deposited CSV tables.  It creates a compact JSON
audit and a CC-BY representative subset without modifying source files.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent
TABLES = ROOT / "extracted" / "03_data_tables"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def hash_rows(frame: pd.DataFrame) -> set[str]:
    # Stable exact textual hashes of deposited floating-point values.
    text = frame.to_csv(index=False, header=False, lineterminator="\n")
    return {
        hashlib.sha256(line.encode("utf-8")).hexdigest()
        for line in text.splitlines()
    }


main = pd.read_csv(TABLES / "meta_main.csv")
fresh = pd.read_csv(TABLES / "meta_fresh.csv")
fresh2 = pd.read_csv(TABLES / "meta_fresh2.csv")
metadata = pd.read_csv(TABLES / "metadata.csv")
split = pd.read_csv(TABLES / "split.csv")
features = pd.read_csv(TABLES / "features_base.csv")
features2 = pd.read_csv(TABLES / "features_base_fresh2.csv")

# Verify row order through the two feeder covariates present in both tables.
combined_meta = pd.concat([main, fresh], ignore_index=True)
row_alignment_main_fresh = bool(
    np.allclose(
        combined_meta[["feeder_length_km", "feeder_load_MVA"]].to_numpy(),
        features[["feeder_length_km", "feeder_load_MVA"]].to_numpy(),
        equal_nan=True,
    )
)
row_alignment_fresh2 = bool(
    np.allclose(
        fresh2[["feeder_length_km", "feeder_load_MVA"]].to_numpy(),
        features2[["feeder_length_km", "feeder_load_MVA"]].to_numpy(),
        equal_nan=True,
    )
)

main_with_split = main.merge(split, on="event_id", how="left", validate="one_to_one")

# Deposited groups should never cross train/validation/test.
main_group_split_nunique = main_with_split.groupby("group")["split"].nunique()
split_group_sets = {
    str(k): set(v["group"].dropna().astype(str))
    for k, v in main_with_split.groupby("split")
}

# Location groups for faulted fresh2 examples should come only from held-out
# main-test groups.  Non-fault examples lack a distance and are excluded.
fresh2_fault = fresh2.loc[fresh2["fault_flag"].eq(1)].copy()
fresh2_fault["derived_group"] = (
    fresh2_fault["feeder"].astype(str)
    + "|"
    + np.floor(fresh2_fault["fault_distance_pct"] / 10).astype(int).astype(str)
)
fresh2_groups = set(fresh2_fault["derived_group"])
main_test_groups = set(
    main_with_split.loc[
        main_with_split["split"].eq(2) & main_with_split["fault_flag"].eq(1), "group"
    ].astype(str)
)

# Exact duplicates and exact cross-partition feature overlaps.  Hashes are
# based on the deposited CSV serialization, so this is stricter and more
# reproducible than a floating tolerance comparison.
feature_slices = {
    str(s): features.loc[metadata["split"].eq(s)].reset_index(drop=True)
    for s in sorted(metadata["split"].unique())
}
feature_hashes = {k: hash_rows(v) for k, v in feature_slices.items()}
cross_feature_overlap = {}
keys = sorted(feature_hashes)
for i, a in enumerate(keys):
    for b in keys[i + 1 :]:
        cross_feature_overlap[f"{a}_vs_{b}"] = len(feature_hashes[a] & feature_hashes[b])
fresh2_hashes = hash_rows(features2)
for a in keys:
    cross_feature_overlap[f"{a}_vs_fresh2"] = len(feature_hashes[a] & fresh2_hashes)

# Representative CC-BY subset: one main event per each deposited split group
# (160 physical fault-location groups and 160 seeded no-fault pseudo-groups),
# plus one fault event per fresh2 test-location group and one non-fault event
# per feeder.  Selection is deterministic by event_id.
main_aug = pd.concat(
    [main_with_split.reset_index(drop=True), features.add_prefix("feature_")],
    axis=1,
)
main_subset = (
    main_aug.sort_values("event_id").groupby("group", as_index=False, sort=True).first()
)
fresh2_aug = pd.concat(
    [fresh2.reset_index(drop=True), features2.add_prefix("feature_")], axis=1
)
fresh2_aug["group"] = np.where(
    fresh2_aug["fault_flag"].eq(1),
    fresh2_aug["feeder"].astype(str)
    + "|"
    + np.floor(fresh2_aug["fault_distance_pct"] / 10)
    .fillna(-1)
    .astype(int)
    .astype(str),
    pd.NA,
)
fresh2_aug["split"] = "fresh2_location_disjoint"
f2_fault_subset = (
    fresh2_aug.loc[fresh2_aug["fault_flag"].eq(1)]
    .sort_values("event_id")
    .groupby("group", as_index=False, sort=True)
    .first()
)
f2_nonfault_subset = (
    fresh2_aug.loc[fresh2_aug["fault_flag"].eq(0)]
    .sort_values("event_id")
    .groupby("feeder", as_index=False, sort=True)
    .first()
)
subset = pd.concat([main_subset, f2_fault_subset, f2_nonfault_subset], ignore_index=True)
subset_path = ROOT / "representative_subset.csv"
subset.to_csv(subset_path, index=False)

files = {}
for path in sorted((ROOT / "raw").glob("*")):
    if path.is_file():
        files[path.name] = {"bytes": path.stat().st_size, "sha256": sha256(path)}

summary = {
    "dataset": {
        "title": "Simulated feeder-head fault dataset and code: sixteen 11 kV feeders, Rangpur, Bangladesh",
        "doi": "10.17632/t78rhzbptv.1",
        "version": 1,
        "published": "2026-12-01",
        "license": "CC BY 4.0 (data/results); MIT (code)",
    },
    "downloaded_files": files,
    "table_shapes": {
        "meta_main": list(main.shape),
        "meta_fresh": list(fresh.shape),
        "meta_fresh2": list(fresh2.shape),
        "metadata": list(metadata.shape),
        "split": list(split.shape),
        "features_base": list(features.shape),
        "features_base_fresh2": list(features2.shape),
    },
    "event_id_duplicates": {
        "main": int(main["event_id"].duplicated().sum()),
        "fresh": int(fresh["event_id"].duplicated().sum()),
        "fresh2": int(fresh2["event_id"].duplicated().sum()),
        "metadata": int(metadata["event_id"].duplicated().sum()),
        "split": int(split["event_id"].duplicated().sum()),
    },
    "exact_full_row_duplicates": {
        "main_metadata": int(main.duplicated().sum()),
        "fresh_metadata": int(fresh.duplicated().sum()),
        "fresh2_metadata": int(fresh2.duplicated().sum()),
        "features_base": int(features.duplicated().sum()),
        "features_base_fresh2": int(features2.duplicated().sum()),
    },
    "split_counts": {str(k): int(v) for k, v in metadata["split"].value_counts().sort_index().items()},
    "main_group_counts": {str(k): len(v) for k, v in split_group_sets.items()},
    "main_fault_location_group_counts": {
        str(k): int(v.loc[v["fault_flag"].eq(1), "group"].nunique())
        for k, v in main_with_split.groupby("split")
    },
    "main_no_fault_pseudo_group_counts": {
        str(k): int(v.loc[v["fault_flag"].eq(0), "group"].nunique())
        for k, v in main_with_split.groupby("split")
    },
    "main_groups_total": int(main_with_split["group"].nunique()),
    "main_groups_crossing_splits": int(main_group_split_nunique.gt(1).sum()),
    "main_split_missing": int(main_with_split["split"].isna().sum()),
    "fresh_split_value": sorted(metadata.loc[metadata["set"].eq("fresh"), "split"].unique().tolist()),
    "fresh2_location_audit": {
        "fault_events": int(len(fresh2_fault)),
        "derived_groups": len(fresh2_groups),
        "main_test_groups": len(main_test_groups),
        "groups_not_in_main_test": sorted(fresh2_groups - main_test_groups),
        "main_test_groups_not_covered": sorted(main_test_groups - fresh2_groups),
    },
    "row_alignment_by_feeder_covariates": {
        "main_plus_fresh": row_alignment_main_fresh,
        "fresh2": row_alignment_fresh2,
    },
    "exact_feature_hash_cross_partition_overlap": cross_feature_overlap,
    "class_counts": {
        name: {str(k): int(v) for k, v in frame["fault_type"].value_counts(dropna=False).items()}
        for name, frame in [("main", main), ("fresh", fresh), ("fresh2", fresh2)]
    },
    "subset": {
        "rows": int(len(subset)),
        "columns": int(subset.shape[1]),
        "main_group_rows": int(len(main_subset)),
        "fresh2_fault_group_rows": int(len(f2_fault_subset)),
        "fresh2_nonfault_feeder_rows": int(len(f2_nonfault_subset)),
        "sha256": sha256(subset_path),
    },
}

(ROOT / "audit_summary.json").write_text(
    json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print(json.dumps(summary, indent=2, ensure_ascii=False))

# Checksums for the compact hand-off artifacts (large source/extracted trees are
# already covered independently in source_manifest.csv and downloaded_files).
deliverables = [
    "ATTRIBUTION.md",
    "README.md",
    "SOURCES.md",
    "audit_feeder.py",
    "audit_summary.json",
    "representative_subset.csv",
    "smoke_experiment_results.json",
    "smoke_reproduce.py",
    "source_manifest.csv",
]
(ROOT / "SHA256SUMS").write_text(
    "".join(f"{sha256(ROOT / name)}  {name}\n" for name in deliverables),
    encoding="utf-8",
)
