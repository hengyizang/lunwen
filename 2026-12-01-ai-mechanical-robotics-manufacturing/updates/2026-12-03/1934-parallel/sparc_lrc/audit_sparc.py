#!/usr/bin/env python3
"""Range-audit the official SPARC LRC dataset without downloading multi-GB bags."""

from __future__ import annotations

import binascii
import csv
import hashlib
import json
import struct
import urllib.request
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OFFICIAL = ROOT / "raw" / "official"
DERIVED = ROOT / "derived"
UA = "lunwen-public-data-audit/1.0"


def fetch_range(url: str, start: int | None = None, end: int | None = None) -> tuple[bytes, dict[str, str]]:
    headers = {"User-Agent": UA}
    if start is None:
        headers["Range"] = "bytes=-262144"
    else:
        headers["Range"] = f"bytes={start}-{end}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as response:
        return response.read(), {key.lower(): value for key, value in response.headers.items()}


def parse_zip(url: str) -> tuple[int, list[dict[str, object]]]:
    tail, headers = fetch_range(url)
    total = int(headers["content-range"].split("/")[-1])
    tail_start = total - len(tail)
    eocd = tail.rfind(b"PK\x05\x06")
    if eocd < 0:
        raise ValueError("EOCD not found")
    values = struct.unpack_from("<4s4H2LH", tail, eocd)
    cd_size, cd_offset = values[5], values[6]
    cd = tail[cd_offset - tail_start : cd_offset - tail_start + cd_size]
    rows: list[dict[str, object]] = []
    cursor = 0
    while cursor + 46 <= len(cd) and cd[cursor : cursor + 4] == b"PK\x01\x02":
        values = struct.unpack_from("<4s6H3L5H2L", cd, cursor)
        method = values[4]
        crc32, compressed, uncompressed = values[7], values[8], values[9]
        name_len, extra_len, comment_len = values[10], values[11], values[12]
        offset = values[16]
        name = cd[cursor + 46 : cursor + 46 + name_len].decode("utf-8")
        extra = cd[cursor + 46 + name_len : cursor + 46 + name_len + extra_len]
        zip64: list[int] = []
        pos = 0
        while pos + 4 <= len(extra):
            tag, length = struct.unpack_from("<HH", extra, pos)
            value = extra[pos + 4 : pos + 4 + length]
            if tag == 1:
                zip64 = [struct.unpack_from("<Q", value, i)[0] for i in range(0, len(value), 8)]
            pos += 4 + length
        zip64_values = iter(zip64)
        if uncompressed == 0xFFFFFFFF:
            uncompressed = next(zip64_values)
        if compressed == 0xFFFFFFFF:
            compressed = next(zip64_values)
        if offset == 0xFFFFFFFF:
            offset = next(zip64_values)
        rows.append(
            {
                "path": name,
                "method": method,
                "crc32": f"{crc32:08x}",
                "compressed_bytes": compressed,
                "uncompressed_bytes": uncompressed,
                "local_header_offset": offset,
            }
        )
        cursor += 46 + name_len + extra_len + comment_len
    return total, rows


def member_prefix(url: str, row: dict[str, object], compressed_limit: int) -> bytes:
    offset = int(row["local_header_offset"])
    header, _ = fetch_range(url, offset, offset + 1023)
    values = struct.unpack_from("<4s5H3L2H", header, 0)
    name_len, extra_len = values[9], values[10]
    data_offset = offset + 30 + name_len + extra_len
    amount = min(int(row["compressed_bytes"]), compressed_limit)
    payload, _ = fetch_range(url, data_offset, data_offset + amount - 1)
    if int(row["method"]) == 8:
        return zlib.decompressobj(-15).decompress(payload)
    return payload


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    DERIVED.mkdir(parents=True, exist_ok=True)
    metadata_dir = ROOT / "raw" / "representative"
    metadata_dir.mkdir(parents=True, exist_ok=True)
    record = json.loads((OFFICIAL / "zenodo_23002951.json").read_text(encoding="utf-8"))
    file_rows: list[dict[str, object]] = []
    archives: dict[str, dict[str, object]] = {}
    for source in record["files"]:
        key = source["key"]
        url = source["links"]["self"]
        total, rows = parse_zip(url)
        if total != source["size"]:
            raise AssertionError(f"size mismatch for {key}")
        for row in rows:
            file_rows.append({"archive": key, **row})
        archives[key] = {
            "archive_bytes": total,
            "platform_checksum": source["checksum"],
            "members": len(rows),
            "sum_uncompressed_member_bytes": sum(int(row["uncompressed_bytes"]) for row in rows),
        }
        for row in rows:
            if str(row["path"]).endswith("metadata.yaml"):
                raw = member_prefix(url, row, int(row["compressed_bytes"]))
                if len(raw) != int(row["uncompressed_bytes"]):
                    raise AssertionError("metadata size mismatch")
                crc = f"{binascii.crc32(raw) & 0xFFFFFFFF:08x}"
                if crc != row["crc32"]:
                    raise AssertionError("metadata CRC mismatch")
                (metadata_dir / f"{key[:-4]}_metadata.yaml").write_bytes(raw)

    cloud_source = next(item for item in record["files"] if item["key"] == "poindcloudofLRC2026arena.zip")
    cloud_row = next(row for row in file_rows if row["archive"] == cloud_source["key"] and row["path"] == "day3_lanes123.pcd")
    prefix = member_prefix(cloud_source["links"]["self"], cloud_row, 1024 * 1024)
    marker = b"DATA binary\n"
    header_end = prefix.index(marker) + len(marker)
    original_header = prefix[:header_end].decode("ascii")
    point_bytes = prefix[header_end : header_end + 100 * 16]
    if len(point_bytes) != 1600:
        raise AssertionError("representative point extraction failed")
    subset_header = original_header.replace("WIDTH 6087452", "WIDTH 100").replace("POINTS 6087452", "POINTS 100")
    subset_path = metadata_dir / "day3_lanes123_first100.pcd"
    subset_path.write_bytes(subset_header.encode("ascii") + point_bytes)

    with (DERIVED / "zip_inventory.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(file_rows[0]))
        writer.writeheader()
        writer.writerows(file_rows)

    summary = {
        "dataset": record["metadata"]["title"],
        "doi": record["doi"],
        "depositor_publication_date": record["metadata"]["publication_date"],
        "zenodo_record_created": record["created"],
        "version_index": record["metadata"]["relations"]["version"][0]["index"],
        "explicit_version_string": None,
        "license": record["metadata"]["license"]["id"],
        "platform_file_total_bytes": sum(item["size"] for item in record["files"]),
        "archives": archives,
        "lrc1_messages": 1083238,
        "lrc2_messages": 1184864,
        "lrc1_duration_seconds": 392.259675564,
        "lrc2_duration_seconds": 428.960430045,
        "continuous_ground_truth_trajectory": False,
        "representative_subset": {
            "source_member": "day3_lanes123.pcd",
            "source_points": 6087452,
            "retained_points": 100,
            "record_bytes_per_point": 16,
            "path": subset_path.relative_to(ROOT).as_posix(),
            "sha256": sha256(subset_path),
        },
    }
    (DERIVED / "audit_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest_rows = []
    for path in sorted((ROOT / "raw").rglob("*")):
        if path.is_file():
            manifest_rows.append({"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size, "sha256": sha256(path)})
    with (DERIVED / "source_manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "bytes", "sha256"])
        writer.writeheader()
        writer.writerows(manifest_rows)
    print(json.dumps({"status": "PASS", **summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
