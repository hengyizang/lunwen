#!/usr/bin/env python3
"""Clean a byte-range sample and audit the complete official label MAT file."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.io import loadmat


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
CLEAN = ROOT / "cleaned"
CLEAN.mkdir(exist_ok=True)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def clean_csv_prefix() -> dict:
    source = RAW / "FILE_1_head_bytes.csv"
    raw = source.read_bytes()
    last_newline = raw.rfind(b"\n")
    if last_newline < 0:
        raise ValueError("No complete line in byte-range sample")
    complete = raw[: last_newline + 1].decode("utf-8")
    rows = list(csv.reader(complete.splitlines()))
    header, body = rows[0], rows[1:]
    expected = ["x", "y", "Z", "I1", "I2", "I3", "V1", "V2", "V3"]
    if header != expected:
        raise ValueError(f"Unexpected header: {header}")

    parsed: list[list[float]] = []
    for idx, row in enumerate(body, start=1):
        if len(row) != 9:
            raise ValueError(f"Row {idx} has {len(row)} columns")
        values = [float(value) for value in row]
        if not np.isfinite(values).all():
            raise ValueError(f"Row {idx} contains a non-finite value")
        parsed.append(values)

    selected = parsed[:1000]
    output = CLEAN / "FILE_1_representative_1000_rows.csv"
    with output.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["source_row_index", *header])
        for idx, values in enumerate(selected, start=1):
            writer.writerow([idx, *[format(value, ".17g") for value in values]])

    tuples = [tuple(values) for values in selected]
    adjacent_equal = sum(a == b for a, b in zip(tuples, tuples[1:]))
    return {
        "source": source.name,
        "source_is_http_range_prefix": True,
        "source_byte_count": len(raw),
        "discarded_trailing_incomplete_bytes": len(raw) - (last_newline + 1),
        "complete_rows_in_prefix": len(parsed),
        "redistributed_rows": len(selected),
        "columns": header,
        "finite_values": True,
        "unique_rows_in_subset": len(set(tuples)),
        "adjacent_exact_duplicate_pairs_in_subset": adjacent_equal,
        "output": output.name,
        "output_sha256": sha256(output),
    }


def audit_labels() -> dict:
    source = RAW / "LABEL_DATASET.mat"
    mat = loadmat(source)
    labels = np.asarray(mat["data"]["label"][0, 0]).ravel()
    if not np.isfinite(labels).all():
        raise ValueError("Labels contain non-finite values")
    labels = labels.astype(int)
    counts = Counter(labels.tolist())
    output = CLEAN / "label_counts.csv"
    with output.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["label", "window_count"])
        for label in sorted(counts):
            writer.writerow([label, counts[label]])
    return {
        "source": source.name,
        "complete_official_file": True,
        "source_bytes": source.stat().st_size,
        "source_md5": hashlib.md5(source.read_bytes()).hexdigest(),
        "source_sha256": sha256(source),
        "label_count": int(labels.size),
        "classes": sorted(counts),
        "class_count": len(counts),
        "minimum_class_count": min(counts.values()),
        "maximum_class_count": max(counts.values()),
        "output": output.name,
        "output_sha256": sha256(output),
    }


def main() -> None:
    report = {
        "dataset_doi": "10.6084/m9.figshare.27216219.v1",
        "license": "CC BY 4.0",
        "csv_prefix_audit": clean_csv_prefix(),
        "label_audit": audit_labels(),
        "scope_warning": (
            "The 1000-row CSV is a byte-range representative prefix, not a random or "
            "class-balanced sample. The complete label MAT is redistributed unchanged."
        ),
    }
    (CLEAN / "subset_audit.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
