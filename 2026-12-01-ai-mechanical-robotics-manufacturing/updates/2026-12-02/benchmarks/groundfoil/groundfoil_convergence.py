"""Rebuild the GroundFoil v1.1 convergence table from the original sweep_peaks.zip.

Usage: python groundfoil_convergence.py sweep_peaks.zip groundfoil_sweep_convergence.csv
Data: Muhammad Taimoor Aslam Sial, https://doi.org/10.5281/zenodo.24537289 (CC BY 4.0).
"""
import argparse
import csv
import hashlib
import re
from pathlib import Path
from zipfile import ZipFile

EXPECTED_SHA256 = "a30e7d27a41d62bbed854fb743c1e6210893770e57c2a441f54f1674f4882efb"
HEADER = ("airfoil", "incidence_deg", "freestream_speed_m_s",
          "ride_height_chord_ratio_3dp", "solver_converged", "source_npz_member")
MEMBER = re.compile(
    r"sweep_peaks/(?P<foil>[a-z0-9]+)_a(?P<angle>[0-9]{2})(?:_U(?P<speed>[0-9]+))?/"
    r"h(?P<height>[0-9]{4})/(?P<failed>not_converged/)?"
    r"(?P=foil)_h(?P=height)_a\+(?P<angle_code>[0-9]{4})_U(?P<speed_code>[0-9]{4})\.npz"
)


def convergence_rows(members):
    rows = []
    seen = set()
    for name in sorted(members):
        if not name.startswith("sweep_peaks/") or not name.endswith(".npz"):
            continue
        match = MEMBER.fullmatch(name)
        if match is None:
            raise ValueError(f"Unrecognized NPZ member: {name}")
        foil = match["foil"]
        angle = int(match["angle"])
        speed = int(match["speed"] or 30)
        if (int(match["angle_code"]), int(match["speed_code"])) != (angle * 100, speed * 10):
            raise ValueError(f"Folder and filename disagree: {name}")
        height = int(match["height"])
        key = (foil, angle, speed, height)
        if key in seen:
            raise ValueError(f"Duplicate CFD condition: {key}")
        seen.add(key)
        rows.append((foil, angle, speed, f"{height / 1000:.3f}", int(not match["failed"]), name))
    if len(rows) != 264 or sum(row[4] for row in rows) != 242:
        raise ValueError("Expected 264 runs and 242 converged results in the published sweep.")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original_zip", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()
    with args.original_zip.open("rb") as source:
        digest = hashlib.sha256()
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
        if digest.hexdigest() != EXPECTED_SHA256:
            parser.error("SHA-256 mismatch. Use sweep_peaks.zip from Zenodo record 24537289.")
        source.seek(0)
        with ZipFile(source) as archive:
            rows = convergence_rows(archive.namelist())
    with args.output_csv.open("w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows)


if __name__ == "__main__":
    main()
