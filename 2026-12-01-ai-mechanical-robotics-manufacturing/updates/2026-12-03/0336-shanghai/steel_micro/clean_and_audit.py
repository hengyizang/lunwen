#!/usr/bin/env python3
"""Clean the official steel-microstructure metadata and extract a tiny audit subset.

The script is deliberately deterministic: it selects the lexicographically first
record in every (microscope, magnification, phase) cell and range-downloads only
those PNG members from the official Zenodo ZIP.
"""

from __future__ import annotations

import argparse
import binascii
import hashlib
import json
import struct
import subprocess
import zlib
from pathlib import Path

import pandas as pd


ZIP_URL = "https://zenodo.org/records/19851246/files/Dataset%20%2B%20Metadata.zip?download=1"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_central_directory(tail_path: Path, zip_size: int) -> dict[str, dict]:
    tail = tail_path.read_bytes()
    eocd = tail.rfind(b"PK\x05\x06")
    if eocd < 0:
        raise ValueError("ZIP end-of-central-directory record not found")
    _, _, _, _, entries, cd_size, cd_offset, _ = struct.unpack_from("<4s4H2LH", tail, eocd)
    tail_start = zip_size - len(tail)
    rel = cd_offset - tail_start
    block = tail[rel : rel + cd_size]
    pos = 0
    result: dict[str, dict] = {}
    while pos < len(block):
        if block[pos : pos + 4] != b"PK\x01\x02":
            raise ValueError(f"bad central-directory signature at {pos}")
        fields = struct.unpack_from("<4s6H3L5H2L", block, pos)
        method = fields[4]
        crc, csize, usize = fields[7], fields[8], fields[9]
        name_len, extra_len, comment_len = fields[10], fields[11], fields[12]
        local_offset = fields[16]
        name_start = pos + 46
        name = block[name_start : name_start + name_len].decode("utf-8")
        result[name] = {
            "path": name,
            "method": method,
            "crc32": f"{crc:08x}",
            "compressed_bytes": csize,
            "uncompressed_bytes": usize,
            "local_offset": local_offset,
        }
        pos = name_start + name_len + extra_len + comment_len
    if len(result) != entries:
        raise ValueError(f"parsed {len(result)} entries, expected {entries}")
    return result


def curl_range(start: int, end: int) -> bytes:
    proc = subprocess.run(
        ["curl", "-L", "--fail", "--silent", "--show-error", "--range", f"{start}-{end}", ZIP_URL],
        check=True,
        capture_output=True,
    )
    return proc.stdout


def extract_member(entry: dict, destination: Path) -> None:
    offset = int(entry["local_offset"])
    header = curl_range(offset, offset + 29)
    if header[:4] != b"PK\x03\x04":
        raise ValueError(f"bad local header at {offset}")
    fields = struct.unpack_from("<4s5H3L2H", header, 0)
    name_len, extra_len = fields[9], fields[10]
    payload_start = offset + 30 + name_len + extra_len
    csize = int(entry["compressed_bytes"])
    payload = curl_range(payload_start, payload_start + csize - 1)
    if entry["method"] == 8:
        data = zlib.decompress(payload, -15)
    elif entry["method"] == 0:
        data = payload
    else:
        raise ValueError(f"unsupported ZIP method {entry['method']}")
    if len(data) != int(entry["uncompressed_bytes"]):
        raise ValueError("uncompressed size mismatch")
    crc = f"{binascii.crc32(data) & 0xffffffff:08x}"
    if crc != entry["crc32"]:
        raise ValueError("CRC32 mismatch")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--xlsx", type=Path, required=True)
    parser.add_argument("--tail", type=Path, required=True)
    parser.add_argument("--zip-size", type=int, default=301_907_090)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    out = args.output
    (out / "cleaned").mkdir(parents=True, exist_ok=True)
    (out / "representative_images").mkdir(parents=True, exist_ok=True)

    df = pd.read_excel(args.xlsx)
    expected = [
        "FileNameHarm", "ID", "SampleIDHarm", "Magnification", "ImageSizePx",
        "MicroscopeID", "EtchingID", "ExposureHarm", "ApertureHarm",
        "ObjectivHarm", "FilterHarm", "Phase", "PatchID",
    ]
    if list(df.columns) != expected or len(df) != 5327:
        raise ValueError("unexpected official metadata schema or row count")
    df = df.sort_values(["SampleIDHarm", "Phase", "PatchID", "MicroscopeID", "Magnification", "ID"])
    df.to_csv(out / "cleaned" / "metadata_clean.csv", index=False)

    group_cols = ["SampleIDHarm", "Phase", "PatchID"]
    groups = df.groupby(group_cols, dropna=False).size().rename("image_variants").reset_index()
    groups.to_csv(out / "cleaned" / "group_multiplicity.csv", index=False)

    audit = {
        "metadata_rows": int(len(df)),
        "material_samples": int(df["SampleIDHarm"].nunique()),
        "physical_patch_groups": int(len(groups)),
        "phase_counts": {str(k): int(v) for k, v in df["Phase"].value_counts().items()},
        "microscope_counts": {str(k): int(v) for k, v in df["MicroscopeID"].value_counts().sort_index().items()},
        "magnification_counts": {str(k): int(v) for k, v in df["Magnification"].value_counts().sort_index().items()},
        "variant_multiplicity_distribution": {
            str(k): int(v) for k, v in groups["image_variants"].value_counts().sort_index().items()
        },
        "all_rows_belong_to_multi_variant_physical_patch_groups": bool((groups["image_variants"] > 1).all()),
        "recommended_primary_split_group": "SampleIDHarm",
        "recommended_correlative_split_group": "SampleIDHarm + Phase + PatchID",
        "risk_note": (
            "An image-level random split can place registered variants of the same physical patch "
            "in both train and test. The paper's exact-file exclusion does not establish specimen- "
            "or physical-patch-group independence."
        ),
    }
    (out / "cleaned" / "audit.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    entries = parse_central_directory(args.tail, args.zip_size)
    by_stem = {Path(name).stem: entry for name, entry in entries.items() if name.lower().endswith(".png")}
    reps = (
        df.sort_values(["MicroscopeID", "Magnification", "Phase", "ID", "PatchID"])
        .groupby(["MicroscopeID", "Magnification", "Phase"], as_index=False)
        .first()
    )
    manifest = []
    for row in reps.itertuples(index=False):
        stem = str(row.FileNameHarm)
        entry = by_stem.get(stem)
        if entry is None:
            raise KeyError(f"no ZIP member for {stem}")
        dest = out / "representative_images" / f"{stem}.png"
        extract_member(entry, dest)
        manifest.append({
            "file": dest.name,
            "official_zip_path": entry["path"],
            "microscope_id": row.MicroscopeID,
            "magnification": row.Magnification,
            "phase": row.Phase,
            "material_sample": row.SampleIDHarm,
            "patch_id": row.PatchID,
            "bytes": dest.stat().st_size,
            "sha256": sha256(dest),
        })
    pd.DataFrame(manifest).to_csv(out / "representative_manifest.csv", index=False)

    inventory = pd.DataFrame(entries.values()).sort_values("path")
    inventory.to_csv(out / "official_file_inventory.csv", index=False)
    print(json.dumps({"audit": audit, "representative_images": len(manifest)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
