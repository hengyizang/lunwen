#!/usr/bin/env python3
"""Recompute key counts/metrics directly from this small delivery package."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import zipfile
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def csv_rows(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    archives = ROOT / "official_archives"
    with zipfile.ZipFile(archives / "B_aerialperson_mix.zip") as bundle:
        manifest_name = "B_aerialperson_mix/manifests/all_used_images.csv"
        manifest = csv_rows(bundle.read(manifest_name))
        label_counts = {}
        for split in ("train", "val"):
            names = [
                name
                for name in bundle.namelist()
                if name.startswith(f"B_aerialperson_mix/labels/{split}/") and name.endswith(".txt")
            ]
            boxes = sum(
                1
                for name in names
                for line in bundle.read(name).decode("utf-8").splitlines()
                if line.strip()
            )
            label_counts[split] = {"files": len(names), "person_boxes": boxes}

    source_split = Counter((row["source"], row["split"]) for row in manifest)
    overlap = {}
    for source in sorted({row["source"] for row in manifest}):
        train = {
            row["original_id"]
            for row in manifest
            if row["source"] == source and row["split"] == "train"
        }
        valid = {
            row["original_id"]
            for row in manifest
            if row["source"] == source and row["split"] == "val"
        }
        overlap[source] = len(train & valid)
    nomad_train = {
        row["actor"]
        for row in manifest
        if row["source"] == "nomad" and row["split"] == "train"
    }
    nomad_valid = {
        row["actor"]
        for row in manifest
        if row["source"] == "nomad" and row["split"] == "val"
    }

    with zipfile.ZipFile(archives / "C_search_experiments.zip") as bundle:
        field = csv_rows(
            bundle.read("C_search_experiments/data/search_experiment_manifest.csv")
        )
        telemetry = csv_rows(
            bundle.read("C_search_experiments/data/search_experiment_drone_telemetry.csv")
        )

    sweep_path = (
        ROOT
        / "A_selected/source_training_comparison/specialist_sweep_metrics.csv"
    )
    with sweep_path.open(newline="", encoding="utf-8") as handle:
        sweep = list(csv.DictReader(handle))
    mixed = [row for row in sweep if row["target"] == "mixed_val"]
    balanced = {}
    specialist = defaultdict(list)
    for row in mixed:
        value = float(row["map50_95"])
        if row["training"] == "all":
            balanced[row["size"]] = value
        else:
            specialist[row["size"]].append(value)

    result = {
        "manifest_rows": len(manifest),
        "source_split_counts": {
            f"{source}_{split}": count
            for (source, split), count in sorted(source_split.items())
        },
        "original_id_overlap": overlap,
        "nomad_actors_in_both_splits": len(nomad_train & nomad_valid),
        "labels": label_counts,
        "specialist_sweep_rows": len(sweep),
        "mixed_validation_map50_95": {
            size: {
                "all_four_sources": balanced[size],
                "single_source_min": min(specialist[size]),
                "single_source_max": max(specialist[size]),
            }
            for size in sorted(balanced)
        },
        "field_cases": len(field),
        "telemetry_rows": len(telemetry),
        "archive_sha256": {
            path.name: sha256(path) for path in sorted(archives.glob("*.zip"))
        },
    }

    assert result["manifest_rows"] == 3985
    assert result["nomad_actors_in_both_splits"] == 88
    assert result["labels"]["train"] == {"files": 3188, "person_boxes": 7792}
    assert result["labels"]["val"] == {"files": 797, "person_boxes": 2188}
    assert result["specialist_sweep_rows"] == 125
    assert result["field_cases"] == 12 and result["telemetry_rows"] == 46
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
