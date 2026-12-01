"""Rebuild both Ti–Ta milling tables with the Python standard library.

Run: python clean_tita.py [out_dir] [--source-dir directory_with_original_CSVs]
Mendeley Data v1, DOI 10.17632/f5hxctdv2z.1. Source and adapted data: CC BY 4.0.
"""
import argparse
import csv
import hashlib
import io
from pathlib import Path
from urllib.request import Request, urlopen

BASE = "https://data.mendeley.com/public-files/datasets/f5hxctdv2z/files/"
FILES = {
    "roughness_summary.csv": ("de6a6ae2-19dc-4492-9cb0-239097d0fcfc", "9b648f3b4ed0f1f97cc68bb951dffa1b205053f3114981e41ceb0076e0752a64"),
    "local_surface_height_summary.csv": ("d8d631c7-e470-4c48-a52d-d6d85e3fb5fe", "221215ea0e606420b08213a532e319a77f59bb5dbcf4f04a60a6445426ae3e45"),
    "amplitude_screening_summary.csv": ("954897f2-71e6-4fbf-8530-be9f94d95391", "99866dd8226d0c1dc77c722bf9ce1bb45a3ec99930535ea1f5539767f6cafe8a"),
}


def read_verified(name, source_dir):
    file_id, expected = FILES[name]
    if source_dir is None:
        request = Request(BASE + file_id + "/file_downloaded", headers={"User-Agent": "milling-data-reproduction/1.0"})
        with urlopen(request, timeout=60) as response:
            data = response.read()
    else:
        data = (source_dir / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Source checksum mismatch for {name}")
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))


def write_table(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def condition_key(row):
    return (row["process"], row["wear_state"], row["nominal_VBavg_mm"])


def build(out_dir, source_dir):
    roughness = read_verified("roughness_summary.csv", source_dir)
    height = read_verified("local_surface_height_summary.csv", source_dir)
    screening = read_verified("amplitude_screening_summary.csv", source_dir)
    height_map = {condition_key(row): row for row in height}
    roughness_keys = {condition_key(row) for row in roughness}
    if not (len(roughness_keys) == len(height_map) == len(roughness) == len(height) == 8 and roughness_keys == set(height_map)):
        raise ValueError("Expected eight unique matching wear conditions")
    if len(screening) != 6 or len({row["test_no"] for row in screening}) != 6:
        raise ValueError("Expected six distinct screening conditions")
    wear_rows = []
    for row in roughness:
        match = height_map[condition_key(row)]
        wear_rows.append({
            "condition_id": row["record_id"], "process": row["process"], "wear_state": row["wear_state"],
            "nominal_flank_wear_mm": row["nominal_VBavg_mm"], "ra_mean_um": row["Ra_mean_um"],
            "ra_sd_um": row["Ra_SD_um"], "n_independent_trials_for_ra": row["n_independent_trials"],
            "illustrated_local_peak_to_valley_um_approx": match["local_peak_to_valley_um"],
        })
    screen_rows = [{
        "test_no": row["test_no"], "process": row["process"], "peak_amplitude_um": row["peak_amplitude_um"],
        "frequency_khz": row["frequency_kHz"], "ra_mean_um": row["Ra_mean_um"], "ra_sd_um": row["Ra_SD_um"],
        "n_independent_trials_for_ra": row["n_independent_trials"], "selection": row["selection"],
    } for row in screening]
    out_dir.mkdir(parents=True, exist_ok=True)
    write_table(out_dir / "wear_conditions.csv", wear_rows)
    write_table(out_dir / "amplitude_screening.csv", screen_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out_dir", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--source-dir", type=Path)
    args = parser.parse_args()
    build(args.out_dir, args.source_dir)
