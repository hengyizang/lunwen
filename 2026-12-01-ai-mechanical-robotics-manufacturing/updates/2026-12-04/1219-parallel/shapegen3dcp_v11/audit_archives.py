#!/usr/bin/env python3
"""Verify ShapeGen3DCP v1/v1.1 archives and compare corrected contours."""
from __future__ import annotations

import csv
import hashlib
import re
import sys
import zipfile
from pathlib import Path

import numpy as np

EXPECTED = {
    "v1": (2230500, "3afd06b5420b4c369da336092fef0664"),
    "v1.1": (2232310, "4fdc12ba1dccae8d69797123df913922"),
}
IDS = ("003", "078", "109", "125", "133", "166")


def md5(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def points(blob: bytes) -> np.ndarray:
    rows = []
    for line in blob.decode("utf-8-sig").splitlines():
        values = [float(x) for x in re.split(r"[;\s]+", line.strip()) if x]
        if values:
            rows.append(values)
    return np.asarray(rows, dtype=float)


def area(xy: np.ndarray) -> float:
    return abs(0.5 * np.sum(xy[:, 0] * np.roll(xy[:, 1], -1) - xy[:, 1] * np.roll(xy[:, 0], -1)))


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("usage: audit_archives.py V1.zip V1_1.zip")
    paths = {"v1": Path(sys.argv[1]), "v1.1": Path(sys.argv[2])}
    for version, path in paths.items():
        size, digest = EXPECTED[version]
        assert path.stat().st_size == size, (version, path.stat().st_size)
        assert md5(path) == digest, (version, md5(path))

    rows = []
    with zipfile.ZipFile(paths["v1"]) as za, zipfile.ZipFile(paths["v1.1"]) as zb:
        for layer in ("1LAYER", "2LAYER"):
            for case_id in IDS:
                rel = f"ShapeGen3DCP dataset/{layer}/CROSS_SECTIONS_{layer[0]}L/{case_id}_num.txt"
                a_blob, b_blob = za.read(rel), zb.read(rel)
                a, b = points(a_blob), points(b_blob)
                a_area, b_area = area(a), area(b)
                rows.append({
                    "layer": layer,
                    "id": case_id,
                    "v1_points": len(a),
                    "v11_points": len(b),
                    "same_points": len(a) == len(b),
                    "v1_area_m2": a_area,
                    "v11_area_m2": b_area,
                    "area_pct_change": 100 * (b_area - a_area) / a_area,
                    "v1_sha256": hashlib.sha256(a_blob).hexdigest(),
                    "v11_sha256": hashlib.sha256(b_blob).hexdigest(),
                })
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0])
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
