#!/usr/bin/env python3
"""Audit the redistributed ARMBench representative cycle and metadata."""

from __future__ import annotations

import csv
import hashlib
import json
import struct
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def jpeg_size(data: bytes) -> tuple[int, int]:
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("not a JPEG")
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        pos += 2
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            continue
        length = struct.unpack(">H", data[pos : pos + 2])[0]
        if marker in range(0xC0, 0xC4):
            height, width = struct.unpack(">HH", data[pos + 3 : pos + 7])
            return width, height
        pos += length
    raise ValueError("JPEG SOF marker not found")


def main() -> None:
    archive = json.loads((ROOT / "archive_structure.json").read_text())
    assert archive["stow_cycles"] * archive["images_per_cycle"] == archive["jpeg_files"]
    assert archive["central_directory_entries"] == archive["jpeg_files"] + 1 + 6

    with (ROOT / "sample_manifest.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 4
    assert len({row["run_id"] for row in rows}) == 1
    assert {row["stage"] for row in rows} == {"induct", "pre", "mid", "post"}

    for row in rows:
        data = (ROOT / row["local_file"]).read_bytes()
        assert len(data) == int(row["uncompressed_bytes"])
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
        assert f"{zlib.crc32(data) & 0xFFFFFFFF:08x}" == row["crc32_hex"]
        assert jpeg_size(data) == (int(row["width"]), int(row["height"]))

    print("PASS: archive arithmetic and four-image representative cycle verified")


if __name__ == "__main__":
    main()
