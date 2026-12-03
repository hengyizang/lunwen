#!/usr/bin/env python3
"""Recompute physical-trial outcomes and extract offline-table previews."""

from __future__ import annotations

import csv
import gzip
import json
import re
import struct
import urllib.request
import zlib
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXTRACTED = ROOT / "extracted"
DERIVED = ROOT / "derived"
ZIP_URL = "https://zenodo.org/api/records/22874375/files/Dataset.zip/content"


def range_get(start: int, end: int) -> bytes:
    request = urllib.request.Request(
        ZIP_URL,
        headers={"Range": f"bytes={start}-{end}", "User-Agent": "lunwen-audit/1.0"},
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        assert response.status == 206
        return response.read()


def offline_previews() -> list[dict[str, str | int]]:
    with gzip.open(DERIVED / "zip_inventory.csv.gz", "rt", newline="", encoding="utf-8") as handle:
        entries = list(csv.DictReader(handle))
    selected = [
        entry
        for entry in entries
        if re.fullmatch(r"Zenodo/Offline_Evaluation/results/[^/]+/results\.csv", entry["name"])
    ]
    manifests: list[dict[str, str | int]] = []
    preview_root = DERIVED / "offline_first100"
    preview_root.mkdir(parents=True, exist_ok=True)
    for entry in selected:
        name = entry["name"]
        method = name.split("/")[-2]
        output = preview_root / f"{method}_first100.csv"
        if not output.exists():
            offset = int(entry["local_offset"])
            # Fetch the local header and the first MiB of the deflate stream only.
            block = range_get(offset, offset + 30 + len(name.encode()) + 512 + 1_048_576)
            signature, _, _, compression, _, _, _, _, _, name_len, extra_len = struct.unpack_from(
                "<4s5H3L2H", block, 0
            )
            assert signature == b"PK\x03\x04" and compression == 8
            payload_start = 30 + name_len + extra_len
            decompressor = zlib.decompressobj(-15)
            text = decompressor.decompress(block[payload_start:]).decode("utf-8")
            lines = text.splitlines()
            assert len(lines) > 101
            output.write_text("\n".join(lines[:101]) + "\n", encoding="utf-8")
        with output.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
            fields = list(rows[0])
        assert len(rows) == 100
        manifests.append(
            {
                "method": method,
                "source_member": name,
                "member_compressed_bytes": int(entry["compressed_size"]),
                "member_uncompressed_bytes": int(entry["uncompressed_size"]),
                "source_crc32_hex": f"{int(entry['crc32']):08x}",
                "preview_rows": len(rows),
                "preview_columns": len(fields),
                "first_scene": rows[0].get("scene_id", ""),
                "last_scene": rows[-1].get("scene_id", ""),
            }
        )
    with (DERIVED / "offline_preview_manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(manifests[0]))
        writer.writeheader()
        writer.writerows(manifests)
    return manifests


def robot_trials() -> dict[str, object]:
    files = sorted(EXTRACTED.rglob("trial_results.json"))
    assert len(files) == 96
    rows: list[dict[str, object]] = []
    for path in files:
        payload = json.loads(path.read_text(encoding="utf-8"))
        relative = path.relative_to(EXTRACTED).as_posix()
        match = re.search(r"/results/(ppf|gmcnet)/([^/]+)/(4D|6D)/(pose_place_run_[^/]+)/", relative)
        assert match
        method, object_id, displacement, run_id = match.groups()
        rows.append(
            {
                "method": method,
                "object_id": object_id,
                "displacement": displacement,
                "run_id": run_id,
                "pose_success": payload.get("pose_success"),
                "grasp_success": payload.get("grasp_success"),
                "placement_success": payload.get("placement_success"),
                "failure_reason": payload.get("failure_reason", ""),
                "score": payload.get("score"),
                "method_time_s": payload.get("method_time_s"),
                "icp_time_s": payload.get("icp_time_s"),
                "total_time_s": payload.get("total_time_s"),
                "pose_estimation_time_s": payload.get("pose_estimation_time_s"),
                "initial_translation_error_mm": payload.get("initial_translation_error_mm"),
                "initial_rotation_error_deg": payload.get("initial_rotation_error_deg"),
                "placement_translation_error_mm": payload.get("placement_translation_error_mm"),
                "placement_rotation_error_deg": payload.get("placement_rotation_error_deg"),
            }
        )
    with (DERIVED / "robot_trials.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary: dict[str, object] = {"trial_rows": len(rows), "methods": {}}
    for method in ["ppf", "gmcnet"]:
        subset = [row for row in rows if row["method"] == method]
        by_reason = Counter(str(row["failure_reason"] or "none") for row in subset)
        summary["methods"][method] = {
            "trials": len(subset),
            "objects": len({row["object_id"] for row in subset}),
            "displacement_counts": dict(Counter(str(row["displacement"]) for row in subset)),
            "pose_success_true": sum(row["pose_success"] is True for row in subset),
            "author_completed_category_grasp_success_true": sum(row["grasp_success"] is True for row in subset),
            "no_feasible_grasp_grasp_success_null": sum(row["grasp_success"] is None for row in subset),
            "grasp_execution_failure_grasp_success_false": sum(row["grasp_success"] is False for row in subset),
            "end_to_end_placement_success_true": sum(row["placement_success"] is True for row in subset),
            "failure_reasons": dict(sorted(by_reason.items())),
        }
    assert summary["methods"]["ppf"]["author_completed_category_grasp_success_true"] == 25
    assert summary["methods"]["ppf"]["no_feasible_grasp_grasp_success_null"] == 8
    assert summary["methods"]["ppf"]["grasp_execution_failure_grasp_success_false"] == 15
    assert summary["methods"]["gmcnet"]["author_completed_category_grasp_success_true"] == 10
    assert summary["methods"]["gmcnet"]["no_feasible_grasp_grasp_success_null"] == 22
    assert summary["methods"]["gmcnet"]["grasp_execution_failure_grasp_success_false"] == 16
    assert summary["methods"]["ppf"]["end_to_end_placement_success_true"] == 18
    assert summary["methods"]["gmcnet"]["end_to_end_placement_success_true"] == 8
    return summary


def main() -> None:
    preview = offline_previews()
    summary = robot_trials()
    summary["offline_previews"] = preview
    summary["interpretation"] = (
        "The landing-page 'Completed' counts match grasp_success=true (25 PPF, 10 GMCNet), "
        "not placement_success=true (18 PPF, 8 GMCNet); placement_retreat_failed accounts "
        "for the difference."
    )
    (DERIVED / "result_audit_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
