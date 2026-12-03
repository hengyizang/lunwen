#!/usr/bin/env python3
"""Audit the UMFDD ZIP64 archive without downloading the 8.65 GB payload.

This script reads the final 128 KiB, resolves the ZIP64 EOCD and central
directory, then emits a metadata-only CSV. It deliberately does not extract or
redistribute signal values.
"""

from __future__ import annotations

import argparse
import csv
import io
import struct
import urllib.request


EOCD = b"PK\x05\x06"
ZIP64_LOCATOR = b"PK\x06\x07"
ZIP64_EOCD = b"PK\x06\x06"
CENTRAL_FILE = b"PK\x01\x02"


def request_range(url: str, start: int, end: int) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "Range": f"bytes={start}-{end}",
            "User-Agent": "UMFDD-metadata-audit/1.0",
        },
    )
    with urllib.request.urlopen(request) as response:
        return response.read()


def content_length(url: str) -> int:
    request = urllib.request.Request(
        url,
        headers={"Range": "bytes=0-0", "User-Agent": "UMFDD-metadata-audit/1.0"},
    )
    with urllib.request.urlopen(request) as response:
        content_range = response.headers.get("Content-Range")
        if not content_range:
            return int(response.headers["Content-Length"])
        return int(content_range.rsplit("/", 1)[1])


def parse_zip64(url: str) -> tuple[int, int, int, bytes]:
    size = content_length(url)
    tail_start = max(0, size - 131072)
    tail = request_range(url, tail_start, size - 1)
    eocd_pos = tail.rfind(EOCD)
    if eocd_pos < 0:
        raise RuntimeError("ZIP EOCD not found")
    locator_pos = tail.rfind(ZIP64_LOCATOR, 0, eocd_pos)
    if locator_pos < 0:
        raise RuntimeError("ZIP64 locator not found")
    _, _, zip64_offset, _ = struct.unpack_from("<IIQI", tail, locator_pos)
    record = request_range(url, zip64_offset, zip64_offset + 55)
    if record[:4] != ZIP64_EOCD:
        raise RuntimeError("ZIP64 EOCD signature mismatch")
    fields = struct.unpack_from("<IQHHIIQQQQ", record, 0)
    entries, cd_size, cd_offset = fields[7], fields[8], fields[9]
    central = request_range(url, cd_offset, cd_offset + cd_size - 1)
    return entries, cd_size, cd_offset, central


def extra_zip64(extra: bytes, comp32: int, uncomp32: int, offset32: int) -> tuple[int, int, int]:
    comp, uncomp, offset = comp32, uncomp32, offset32
    pos = 0
    while pos + 4 <= len(extra):
        tag, length = struct.unpack_from("<HH", extra, pos)
        data = extra[pos + 4 : pos + 4 + length]
        pos += 4 + length
        if tag != 0x0001:
            continue
        cursor = 0
        if uncomp32 == 0xFFFFFFFF:
            uncomp = struct.unpack_from("<Q", data, cursor)[0]
            cursor += 8
        if comp32 == 0xFFFFFFFF:
            comp = struct.unpack_from("<Q", data, cursor)[0]
            cursor += 8
        if offset32 == 0xFFFFFFFF:
            offset = struct.unpack_from("<Q", data, cursor)[0]
        break
    return comp, uncomp, offset


def inventory(central: bytes) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    pos = 0
    while pos < len(central):
        if central[pos : pos + 4] != CENTRAL_FILE:
            raise RuntimeError(f"central directory signature mismatch at {pos}")
        values = struct.unpack_from("<IHHHHHHIIIHHHHHII", central, pos)
        flag, method, crc32, comp32, uncomp32 = values[3], values[4], values[7], values[8], values[9]
        name_len, extra_len, comment_len, offset32 = values[10], values[11], values[12], values[16]
        name_start = pos + 46
        name = central[name_start : name_start + name_len].decode("utf-8")
        extra = central[name_start + name_len : name_start + name_len + extra_len]
        comp, uncomp, offset = extra_zip64(extra, comp32, uncomp32, offset32)
        rows.append(
            {
                "name": name,
                "method": method,
                "flag": flag,
                "crc32": f"{crc32:08x}",
                "compressed_size": comp,
                "uncompressed_size": uncomp,
                "local_offset": offset,
            }
        )
        pos += 46 + name_len + extra_len + comment_len
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("output_csv")
    args = parser.parse_args()
    entries, cd_size, cd_offset, central = parse_zip64(args.url)
    rows = inventory(central)
    if len(rows) != entries:
        raise RuntimeError(f"entry count mismatch: expected {entries}, parsed {len(rows)}")
    with open(args.output_csv, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"entries={entries} central_size={cd_size} central_offset={cd_offset}")


if __name__ == "__main__":
    main()
