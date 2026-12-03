#!/usr/bin/env python3
"""Audit the Kaggle representative archive from a ZIP central-directory range."""

import collections
import csv
import json
import struct
import sys
from pathlib import Path, PurePosixPath


def parse_cd(path: Path):
    data = path.read_bytes()
    offset = 0
    rows = []
    while offset < len(data):
        if data[offset : offset + 4] != b"PK\x01\x02":
            raise ValueError(f"bad central-directory signature at {offset}")
        fields = struct.unpack_from("<4s6H3L5H2L", data, offset)
        (
            _,
            _made,
            _need,
            _flags,
            method,
            _mtime,
            _mdate,
            crc32,
            compressed,
            uncompressed,
            name_len,
            extra_len,
            comment_len,
            _disk,
            _internal,
            _external,
            local_offset,
        ) = fields
        name_start = offset + 46
        name = data[name_start : name_start + name_len].decode("utf-8")
        extra = data[name_start + name_len : name_start + name_len + extra_len]
        p = 0
        while p + 4 <= len(extra):
            tag, size = struct.unpack_from("<HH", extra, p)
            value = extra[p + 4 : p + 4 + size]
            p += 4 + size
            if tag == 1:
                q = 0
                if uncompressed == 0xFFFFFFFF:
                    uncompressed = struct.unpack_from("<Q", value, q)[0]
                    q += 8
                if compressed == 0xFFFFFFFF:
                    compressed = struct.unpack_from("<Q", value, q)[0]
                    q += 8
                if local_offset == 0xFFFFFFFF:
                    local_offset = struct.unpack_from("<Q", value, q)[0]
        rows.append(
            {
                "path": name,
                "uncompressed_bytes": uncompressed,
                "compressed_bytes": compressed,
                "crc32": f"{crc32:08x}",
                "method": method,
                "local_header_offset": local_offset,
            }
        )
        offset += 46 + name_len + extra_len + comment_len
    return rows


def group(rows, depth):
    counts = collections.Counter()
    raw = collections.Counter()
    packed = collections.Counter()
    for row in rows:
        key = "/".join(row["path"].split("/")[:depth])
        counts[key] += 1
        raw[key] += row["uncompressed_bytes"]
        packed[key] += row["compressed_bytes"]
    return [
        {
            "depth": depth,
            "prefix": key,
            "members": counts[key],
            "uncompressed_bytes": raw[key],
            "compressed_bytes": packed[key],
        }
        for key in sorted(counts)
    ]


def main():
    source = Path(sys.argv[1])
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    rows = parse_cd(source)
    summary = {
        "members": len(rows),
        "uncompressed_bytes": sum(row["uncompressed_bytes"] for row in rows),
        "member_compressed_bytes": sum(row["compressed_bytes"] for row in rows),
        "extensions": dict(
            sorted(collections.Counter(PurePosixPath(row["path"]).suffix.lower() for row in rows).items())
        ),
        "top_level": group(rows, 3),
        "part_or_model_groups": group(rows, 4),
    }
    (out / "archive_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    with (out / "inventory_counts.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["depth", "prefix", "members", "uncompressed_bytes", "compressed_bytes"],
        )
        writer.writeheader()
        writer.writerows(group(rows, 4))
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
