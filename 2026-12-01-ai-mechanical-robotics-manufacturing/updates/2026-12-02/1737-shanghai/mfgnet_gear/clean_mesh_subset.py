#!/usr/bin/env python3
"""Audit binary little-endian MFGNet-Gear PLY meshes and emit a fixed vertex subset.

The released PLY schema stores float32 XYZ vertices followed by per-face RGBA and a
list of int32 vertex indices.  This script intentionally preserves millimetre units.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import math
import struct
from pathlib import Path


def parse_header(blob: bytes):
    marker = b"end_header\r\n" if b"end_header\r\n" in blob[:1024] else b"end_header\n"
    end = blob.index(marker) + len(marker)
    header = blob[:end].decode("ascii")
    if "format binary_little_endian 1.0" not in header:
        raise ValueError("expected binary_little_endian PLY")
    counts = {}
    for line in header.splitlines():
        if line.startswith("element "):
            _, name, count = line.split()
            counts[name] = int(count)
    return end, header, counts["vertex"], counts["face"]


def audit(path: Path, sample_n: int):
    blob = path.read_bytes()
    offset, header, n_vertex, n_face = parse_header(blob)
    vertices = [struct.unpack_from("<fff", blob, offset + 12 * i) for i in range(n_vertex)]
    offset += 12 * n_vertex
    bad_index = 0
    degenerate = 0
    polygon_sizes = {}
    for _ in range(n_face):
        offset += 4  # released schema: face RGBA
        n = blob[offset]
        offset += 1
        idx = struct.unpack_from("<" + "i" * n, blob, offset)
        offset += 4 * n
        polygon_sizes[n] = polygon_sizes.get(n, 0) + 1
        if any(i < 0 or i >= n_vertex for i in idx):
            bad_index += 1
        if len(set(idx)) < 3:
            degenerate += 1
    if offset != len(blob):
        raise ValueError(f"unparsed trailing bytes: {len(blob)-offset}")

    xs, ys, zs = zip(*vertices)
    finite = sum(math.isfinite(v) for xyz in vertices for v in xyz)
    unique = len(set(vertices))
    if sample_n >= n_vertex:
        selected = list(range(n_vertex))
    else:
        selected = sorted({round(i * (n_vertex - 1) / (sample_n - 1)) for i in range(sample_n)})
    label = path.stem.split("_")[0][-2:]
    rows = [(path.name, label, i, *vertices[i]) for i in selected]
    result = {
        "source_file": path.name,
        "quality_class": label,
        "bytes": len(blob),
        "sha256": hashlib.sha256(blob).hexdigest(),
        "vertex_count": n_vertex,
        "unique_vertex_count": unique,
        "finite_coordinate_fraction": finite / (3 * n_vertex),
        "face_count": n_face,
        "polygon_size_counts": ";".join(f"{k}:{v}" for k, v in sorted(polygon_sizes.items())),
        "faces_with_bad_index": bad_index,
        "faces_with_fewer_than_3_unique_vertices": degenerate,
        "min_x_mm": min(xs), "max_x_mm": max(xs),
        "min_y_mm": min(ys), "max_y_mm": max(ys),
        "min_z_mm": min(zs), "max_z_mm": max(zs),
        "subset_vertices": len(rows),
    }
    return result, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+", type=Path)
    ap.add_argument("--sample-n", type=int, default=64)
    ap.add_argument("--audit", type=Path, required=True)
    ap.add_argument("--subset", type=Path, required=True)
    args = ap.parse_args()
    audits, rows = [], []
    for path in sorted(args.inputs):
        a, r = audit(path, args.sample_n)
        audits.append(a)
        rows.extend(r)
    with args.audit.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=audits[0].keys())
        w.writeheader(); w.writerows(audits)
    with args.subset.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["source_file", "quality_class", "source_vertex_index", "x_mm", "y_mm", "z_mm"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
