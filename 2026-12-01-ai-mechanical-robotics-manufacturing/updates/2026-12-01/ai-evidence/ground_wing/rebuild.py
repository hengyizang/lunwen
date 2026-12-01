"""Join the published Ground-Wing run table to the union of three benchmark splits."""
import argparse
import csv
import hashlib
import io
import math
import re
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

REV = "d638fc510531cc1ae56c9adb99788b2dbbdbae01"
BASE = f"https://huggingface.co/datasets/andreacenzato/Ground-Wing/resolve/{REV}/dataset_composition/"
SOURCE_BLOBS = {
    "run_db.csv": "d30469518c458741b8c552c9c1010706b22227d7",
    "airfoil_list.csv": "33715b29ad5fb70692f41b2fad8d6938221ede17",
    "split_stratified.yaml": "7e839f933e45ca39db6a1f3c7ec32e60964f9f98",
    "split_interpolated.yaml": "862f1ee3e565a352379fa44b76222809fe1590d6",
    "split_outliers.yaml": "ebda44139fe49c9a56874b08550f61b9139d1b6e",
}
RENAME = {
    "Run #": "geometry_run_id", "P": "profile_id", "CA": "centerline_aoa_deg",
    "OA": "tip_twist_deg", "CS": "centerline_chord_mm", "OS": "tip_chord_mm",
    "AF": "sweep_deg", "FRH": "front_ride_height_mm", "RRH": "rear_ride_height_mm",
    "WIND": "inlet_speed_m_s", "Iteration": "solver_iteration", "SCmy": "SCmy",
    "SCmyav": "SCmyav", "SCx": "SCx", "SCxav": "SCxav", "SCy": "SCy",
    "SCyav": "SCyav", "SCz": "SCz", "SCzav": "SCzav",
}
COUNTS = {"stratified": [547, 72, 71], "interpolated": [547, 72, 80], "outliers": [558, 68, 64]}


def read_file(name, folder):
    if folder:
        data = (folder / name).read_bytes()
    else:
        with urlopen(BASE + name, timeout=90) as response:
            data = response.read()
    git_blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if git_blob != SOURCE_BLOBS[name]:
        raise ValueError(f"Publisher file hash mismatch: {name}")
    return data.decode("utf-8-sig")


def parse_split(content, variant):
    mapping = {}
    subset = None
    for raw in content.splitlines():
        line = raw.strip()
        if line in {"test:", "train:", "validation:"}:
            subset = line[:-1]
        elif line:
            # A generic YAML loader can coerce an unquoted zero-padded ID to a number.
            match = re.fullmatch(r"-\s+['\"]?(\d{4}_\d{4})['\"]?", line)
            if not match or subset is None or match[1] in mapping:
                raise ValueError(f"Invalid or repeated ID in {variant}: {line}")
            mapping[match[1]] = subset
    counts = Counter(mapping.values())
    assert [counts[k] for k in ("train", "validation", "test")] == COUNTS[variant]
    return mapping


def build(folder, output):
    splits = {name: parse_split(read_file(f"split_{name}.yaml", folder), name) for name in COUNTS}
    allowed = set().union(*splits.values())
    profiles = csv.reader(io.StringIO(read_file("airfoil_list.csv", folder)))
    next(profiles)
    names = {idx.strip(): label.strip() for idx, label in profiles}
    source = csv.DictReader(io.StringIO(read_file("run_db.csv", folder)), delimiter=";")
    records = {}
    input_count = 0
    for row in source:
        input_count += 1
        key = row["Run #"] + "_" + row["FRH"] + row["RRH"]
        if key not in allowed:
            continue
        assert key not in records and row["P"] in names and row["P"] != "0"
        assert all(math.isfinite(float(row[k])) for k in RENAME if k != "Run #")
        records[key] = {"case_id": key, "airfoil_name": names[row["P"]],
                        **{name: row[k] for k, name in RENAME.items()},
                        **{f"split_{k}": v.get(key, "") for k, v in splits.items()}}
    assert input_count == 872 and set(records) == allowed and len(records) == 770
    assert len({r["geometry_run_id"] for r in records.values()}) == 194
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(next(iter(records.values())).keys()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records[k] for k in sorted(records))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, help="Directory of unmodified pinned upstream files")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("ground_wing_cases.csv"))
    args = parser.parse_args()
    build(args.inputs, args.output)
