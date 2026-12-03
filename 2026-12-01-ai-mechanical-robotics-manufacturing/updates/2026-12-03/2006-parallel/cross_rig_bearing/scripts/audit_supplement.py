#!/usr/bin/env python3
"""Audit the MDPI supplementary result subset for DOI 10.3390/machines14121429.

Uses only the Python standard library.  It verifies the released ZIP inventory,
recomputes the headline ranking-reversal counts, checks the physical-bearing
split manifests, and summarizes the common 576-window test set.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw" / "official_supplement"
ZIP = ROOT / "supplement.zip"
OUT = ROOT / "derived" / "audit_summary.json"
INVENTORY = ROOT / "derived" / "official_zip_inventory.csv"


def rows(name: str) -> list[dict[str, str]]:
    with (RAW / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def truth(value: str) -> bool:
    return value.strip().lower() == "true"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    if not ZIP.exists():
        raise FileNotFoundError(f"missing official supplement: {ZIP}")

    with zipfile.ZipFile(ZIP) as archive:
        infos = archive.infolist()
        total_uncompressed = sum(item.file_size for item in infos)
        inventory_rows = [
            {
                "member": item.filename,
                "uncompressed_bytes": item.file_size,
                "compressed_bytes": item.compress_size,
                "crc32_hex": f"{item.CRC:08x}",
                "zip_timestamp": "%04d-%02d-%02dT%02d:%02d:%02d"
                % item.date_time,
            }
            for item in infos
        ]

    reversals = rows("ranking_reversal_classified.csv")
    direction_counts: dict[str, dict[str, int]] = defaultdict(
        lambda: {"pairs": 0, "sign_reversed": 0, "holm_change_supported": 0, "both_endpoints_supported": 0}
    )
    for row in reversals:
        key = f"{row['source']}->{row['target']}"
        direction_counts[key]["pairs"] += 1
        direction_counts[key]["sign_reversed"] += truth(row["sign_reversed"])
        direction_counts[key]["holm_change_supported"] += truth(row["reversal_supported"])
        direction_counts[key]["both_endpoints_supported"] += truth(row["both_ends_and_change"])

    headline = {
        "pair_comparisons": len(reversals),
        "sign_reversed": sum(truth(row["sign_reversed"]) for row in reversals),
        "holm_change_supported": sum(truth(row["reversal_supported"]) for row in reversals),
        "both_endpoints_supported": sum(truth(row["both_ends_and_change"]) for row in reversals),
    }
    assert headline == {
        "pair_comparisons": 216,
        "sign_reversed": 106,
        "holm_change_supported": 89,
        "both_endpoints_supported": 31,
    }

    manifest = rows("common_test_manifest.csv")
    common_test = {
        "windows": len(manifest),
        "bearings": sorted({row["bearing"] for row in manifest}),
        "measurements": sorted({int(row["measurement"]) for row in manifest}),
        "windows_by_true_group": dict(sorted(Counter(row["y_true"] for row in manifest).items())),
        "unique_files": len({row["file_id"] for row in manifest}),
        "unique_window_indices": len({row["window_index"] for row in manifest}),
    }
    assert common_test["windows"] == 576
    assert common_test["bearings"] == ["K006", "KA30", "KI21"]
    assert common_test["measurements"] == [15, 16, 17, 18, 19, 20]
    assert common_test["unique_window_indices"] == 576

    isolation = {row["protocol"]: row for row in rows("train_test_isolation.csv")}
    assert isolation["bearing_disjoint"]["train_test_bearing_overlap"] == ""
    assert isolation["bearing_disjoint"]["val_test_bearing_overlap"] == ""
    assert isolation["bearing_disjoint"]["train_test_window_overlap"] == "0"
    assert isolation["recording_overlap"]["train_test_window_overlap"] == "0"

    identical = rows("identical_test_check.csv")
    assert len(identical) == 18
    assert all(truth(row["same_window_index"]) and truth(row["same_true_label"]) for row in identical)
    assert {int(row["n"]) for row in identical} == {576}

    performance = rows("common_test_summary.csv")
    by_protocol = defaultdict(list)
    for row in performance:
        by_protocol[row["protocol"]].append(float(row["macro_f1_mean"]))
    performance_ranges = {
        protocol: {"min": min(values), "max": max(values), "models": len(values)}
        for protocol, values in sorted(by_protocol.items())
    }

    transfer = rows("T5_transfer_main.csv")
    transfer_cells = Counter((r["source"], r["target"], r["k"]) for r in transfer)
    assert all(value == 9 for value in transfer_cells.values())

    result = {
        "paper_doi": "10.3390/machines14121429",
        "official_supplement": {
            "path": ZIP.name,
            "bytes": ZIP.stat().st_size,
            "sha256": sha256(ZIP),
            "members": len(infos),
            "total_uncompressed_bytes": total_uncompressed,
        },
        "headline_reversal_audit": headline,
        "by_direction": dict(sorted(direction_counts.items())),
        "common_test_audit": common_test,
        "identical_test_checks": len(identical),
        "performance_macro_f1_ranges": performance_ranges,
        "transfer_table": {
            "rows": len(transfer),
            "source_target_k_cells": len(transfer_cells),
            "models_per_cell": 9,
            "shot_levels_in_this_table": sorted({int(row["k"]) for row in transfer}),
        },
        "interpretation": {
            "main_unit": "1024-sample window; windows from a recording are dependent",
            "physical_entity_check": "one prespecified PU triplet, seeds 42-44, unequal training sizes",
            "not_claimed": "arbitrary-machine, field, or embedded generalization",
        },
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    with INVENTORY.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(inventory_rows[0]))
        writer.writeheader()
        writer.writerows(inventory_rows)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
