#!/usr/bin/env python3
"""Build a text-only audit of the RedPhys/REALM Zenodo release."""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
import sys
import zipfile
from collections import defaultdict
from pathlib import Path


def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit("usage: build_audit.py METADATA_JSON EVALUATION_ZIP OUTPUT_DIR")

    metadata_path = Path(sys.argv[1])
    evaluation_path = Path(sys.argv[2])
    output_dir = Path(sys.argv[3])
    output_dir.mkdir(parents=True, exist_ok=True)

    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    shutil.copyfile(metadata_path, output_dir / "zenodo_api_record_23653093.json")

    with (output_dir / "official_file_manifest.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow(["filename", "bytes", "official_checksum", "official_download_url"])
        for item in metadata["files"]:
            writer.writerow([item["key"], item["size"], item["checksum"], item["links"]["self"]])

    counts: dict[tuple[str, str, str], int] = {}
    keys: dict[tuple[str, str], set[tuple[str, str]]] = {}
    with zipfile.ZipFile(evaluation_path) as archive:
        for name in archive.namelist():
            parts = name.split("/")
            if parts[0] != "evaluation" or parts[-1] != "results.jsonl":
                continue
            if len(parts) == 5 and parts[1] == "adversarial":
                mode, method, model = parts[1], parts[2], parts[3]
            elif len(parts) == 4 and parts[1] == "clean":
                mode, method, model = parts[1], "clean", parts[2]
            else:
                continue
            rows = []
            with archive.open(name) as stream:
                for raw in stream:
                    row = json.loads(raw)
                    rows.append(row)
            counts[(mode, method, model)] = len(rows)
            keys[(mode, method)] = {(str(row.get("category")), str(row.get("index"))) for row in rows}

    with (output_dir / "evaluation_row_counts.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow(["mode", "method", "model", "rows"])
        for record, count in sorted(counts.items()):
            writer.writerow([*record, count])

    baseline = keys[("adversarial", "physpatch")]
    missing_by_method: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for (mode, method), method_keys in keys.items():
        if mode == "adversarial":
            missing_by_method[method] = baseline - method_keys

    with (output_dir / "missing_source_keys.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow(["method", "category", "source_index"])
        for method, absent in sorted(missing_by_method.items()):
            for category, source_index in sorted(absent):
                writer.writerow([method, category, source_index])

    adversarial_calls = sum(
        count for (mode, _method, _model), count in counts.items() if mode == "adversarial"
    )
    clean_calls = sum(count for (mode, _method, _model), count in counts.items() if mode == "clean")
    adversarial_case_count = sum(
        len(method_keys) for (mode, _method), method_keys in keys.items() if mode == "adversarial"
    )
    report = {
        "source_record": "https://zenodo.org/records/23653093",
        "source_paper": "https://arxiv.org/abs/2606.23892v2",
        "evaluation_zip_bytes": evaluation_path.stat().st_size,
        "evaluation_zip_md5": digest(evaluation_path, "md5"),
        "evaluation_zip_sha256": digest(evaluation_path, "sha256"),
        "clean_calls": clean_calls,
        "adversarial_calls": adversarial_calls,
        "all_calls": clean_calls + adversarial_calls,
        "actual_adversarial_cases": adversarial_case_count,
        "design_adversarial_cases": 832 * 12,
        "design_adversarial_calls": 832 * 12 * 13,
        "scope_note": "Text-only audit; no source image, adversarial image, question text, option text, or model response is included.",
    }
    (output_dir / "audit_summary.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
