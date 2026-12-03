#!/usr/bin/env python3
"""Range-audit the official Zenodo ZIP and extract compact CC-BY evidence."""

from __future__ import annotations

import concurrent.futures
import csv
import gzip
import hashlib
import json
import struct
import time
import urllib.error
import urllib.request
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
EXTRACTED = ROOT / "extracted"
DERIVED = ROOT / "derived"
API_URL = "https://zenodo.org/api/records/22874375"
DATACITE_URL = "https://api.datacite.org/dois/10.5281/zenodo.22874375"
ZIP_URL = "https://zenodo.org/api/records/22874375/files/Dataset.zip/content"


def get(url: str, start: int | None = None, end: int | None = None, retries: int = 8) -> bytes:
    headers = {"User-Agent": "lunwen-audit/1.0"}
    if start is not None:
        headers["Range"] = f"bytes={start}-{end}"
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=90) as response:
                data = response.read()
                if start is not None and response.status != 206:
                    raise RuntimeError(f"range request returned {response.status}")
                return data
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
            if attempt == retries - 1:
                raise
            retry_after = int(getattr(exc, "headers", {}).get("Retry-After", "0") or 0)
            time.sleep(max(retry_after, 2 ** attempt))
    raise AssertionError("unreachable")


def central_entries(zip_size: int) -> list[dict[str, int | str]]:
    tail_start = max(0, zip_size - 131_072)
    tail = get(ZIP_URL, tail_start, zip_size - 1)
    marker = tail.rfind(b"PK\x05\x06")
    if marker < 0:
        raise RuntimeError("EOCD missing")
    _, _, _, count_disk, count_total, cd_size, cd_offset, comment_len = struct.unpack_from(
        "<4s4H2LH", tail, marker
    )
    assert count_disk == count_total and comment_len == 0
    central = get(ZIP_URL, cd_offset, cd_offset + cd_size - 1)
    rows: list[dict[str, int | str]] = []
    position = 0
    while position < len(central):
        values = struct.unpack_from("<4s6H3L5H2L", central, position)
        (
            signature,
            _,
            _,
            flags,
            method,
            _,
            _,
            crc32,
            compressed_size,
            uncompressed_size,
            name_len,
            extra_len,
            comment_len,
            _,
            _,
            _,
            local_offset,
        ) = values
        assert signature == b"PK\x01\x02"
        name_bytes = central[position + 46 : position + 46 + name_len]
        encoding = "utf-8" if flags & 0x800 else "cp437"
        name = name_bytes.decode(encoding)
        rows.append(
            {
                "name": name,
                "compressed_size": compressed_size,
                "uncompressed_size": uncompressed_size,
                "method": method,
                "crc32": crc32,
                "local_offset": local_offset,
            }
        )
        position += 46 + name_len + extra_len + comment_len
    assert position == len(central) and len(rows) == count_total
    return rows


def extract_member(entry: dict[str, int | str]) -> tuple[str, bytes]:
    name = str(entry["name"])
    offset = int(entry["local_offset"])
    compressed_size = int(entry["compressed_size"])
    # Local extras are small here. Fetch enough to parse the header plus payload.
    block = get(ZIP_URL, offset, offset + 30 + len(name.encode("utf-8")) + 512 + compressed_size)
    signature, _, flags, method, _, _, _, _, _, name_len, extra_len = struct.unpack_from(
        "<4s5H3L2H", block, 0
    )
    assert signature == b"PK\x03\x04" and not flags & 1
    payload_start = 30 + name_len + extra_len
    payload = block[payload_start : payload_start + compressed_size]
    if method == 0:
        data = payload
    elif method == 8:
        data = zlib.decompress(payload, -15)
    else:
        raise RuntimeError(f"unsupported method {method}: {name}")
    assert len(data) == int(entry["uncompressed_size"])
    assert zlib.crc32(data) & 0xFFFFFFFF == int(entry["crc32"])
    return name, data


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    EXTRACTED.mkdir(parents=True, exist_ok=True)
    DERIVED.mkdir(parents=True, exist_ok=True)
    record_bytes = get(API_URL)
    datacite_bytes = get(DATACITE_URL)
    (RAW / "zenodo_record_22874375.json").write_bytes(record_bytes)
    (RAW / "datacite_22874375.json").write_bytes(datacite_bytes)
    record = json.loads(record_bytes)
    file_info = record["files"][0]
    zip_size = int(file_info["size"])
    entries = central_entries(zip_size)
    with gzip.open(DERIVED / "zip_inventory.csv.gz", "wt", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(entries[0]))
        writer.writeheader()
        writer.writerows(entries)
    selected = [
        entry
        for entry in entries
        if str(entry["name"]).endswith("README.md")
        or str(entry["name"]).endswith("trial_results.json")
        or str(entry["name"]).endswith("parameters.txt")
        or str(entry["name"]).endswith("timing_stats.json")
        or str(entry["name"]).endswith("noshelves_scenes.json")
    ]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        extracted = list(pool.map(extract_member, selected))
    for name, data in extracted:
        relative = Path(name).relative_to("Zenodo")
        output = EXTRACTED / relative
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(data)
    summary = {
        "status": "PASS",
        "record_created": record["created"],
        "record_modified": record["modified"],
        "publication_date": record["metadata"]["publication_date"],
        "explicit_version": record["metadata"].get("version"),
        "license": record["metadata"]["license"]["id"],
        "zip_bytes": zip_size,
        "zip_platform_checksum": file_info["checksum"],
        "zip_entries": len(entries),
        "selected_entries": len(selected),
        "trial_results_extracted": sum(name.endswith("trial_results.json") for name, _ in extracted),
        "selected_uncompressed_bytes": sum(len(data) for _, data in extracted),
        "selected_sha256": hashlib.sha256(b"".join(data for _, data in sorted(extracted))).hexdigest(),
    }
    (DERIVED / "range_audit_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
