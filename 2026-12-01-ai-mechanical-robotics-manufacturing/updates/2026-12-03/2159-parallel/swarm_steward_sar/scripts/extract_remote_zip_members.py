#!/usr/bin/env python3
"""Range-extract selected members from the official Zenodo A_detector.zip."""

from __future__ import annotations

import binascii
import pathlib
import struct
import urllib.request
import zlib


URL = "https://zenodo.org/api/records/23391026/files/A_detector.zip/content"
SIZE = 1_161_090_907
OUT = pathlib.Path(__file__).resolve().parent.parent / "A_selected"
WANTED = {
    "A_detector/README.md",
    "A_detector/evaluations/full_source_val/full_source_dataset_availability.csv",
    "A_detector/evaluations/full_source_val/full_source_metrics.csv",
    "A_detector/evaluations/per_source_balanced_val/per_source_metrics.csv",
    "A_detector/evaluations/per_source_balanced_val/source_subset_summary.csv",
    "A_detector/reports/model_comparison.csv",
    "A_detector/reports/model_sweep_report.md",
    "A_detector/source_training_comparison/README.md",
    "A_detector/source_training_comparison/reconstruction_fidelity.csv",
    "A_detector/source_training_comparison/retraining_reproducibility.csv",
    "A_detector/source_training_comparison/source_specialist_sweep_report.md",
    "A_detector/source_training_comparison/source_subset_summary.csv",
    "A_detector/source_training_comparison/specialist_sweep_metrics.csv",
    "A_detector/source_training_comparison/specialist_sweep_metrics_early_stopped.csv",
    "A_detector/source_training_comparison/training_budgets.csv",
    "A_detector/threshold_analysis/operating_points.csv",
    "A_detector/threshold_analysis/threshold_analysis_report.md",
    "A_detector/threshold_analysis/threshold_sweep.csv",
}


def fetch(start: int, end: int) -> bytes:
    req = urllib.request.Request(URL, headers={"Range": f"bytes={start}-{end}"})
    with urllib.request.urlopen(req) as response:
        body = response.read()
    expected = end - start + 1
    if len(body) != expected:
        raise RuntimeError(f"short range {start}-{end}: {len(body)} != {expected}")
    return body


def central_directory() -> dict[str, tuple[int, int, int, int, int]]:
    tail_start = SIZE - 65_557
    tail = fetch(tail_start, SIZE - 1)
    pos = tail.rfind(b"PK\x05\x06")
    if pos < 0:
        raise RuntimeError("EOCD not found")
    _, _, _, _, total, cd_size, cd_offset, _ = struct.unpack(
        "<4s4H2LH", tail[pos : pos + 22]
    )
    cd = fetch(cd_offset, cd_offset + cd_size - 1)
    entries: dict[str, tuple[int, int, int, int, int]] = {}
    cursor = 0
    for _ in range(total):
        header = struct.unpack("<4s6H3L5H2L", cd[cursor : cursor + 46])
        if header[0] != b"PK\x01\x02":
            raise RuntimeError(f"bad central header at {cursor}")
        filename_len, extra_len, comment_len = header[10], header[11], header[12]
        name = cd[cursor + 46 : cursor + 46 + filename_len].decode("utf-8")
        entries[name] = (header[16], header[8], header[9], header[4], header[7])
        cursor += 46 + filename_len + extra_len + comment_len
    return entries


def extract(name: str, entry: tuple[int, int, int, int, int]) -> None:
    offset, compressed_size, uncompressed_size, method, crc32 = entry
    local = fetch(offset, offset + 29)
    fields = struct.unpack("<4s5H3L2H", local)
    if fields[0] != b"PK\x03\x04":
        raise RuntimeError(f"bad local header for {name}")
    filename_len, extra_len = fields[-2], fields[-1]
    data_start = offset + 30 + filename_len + extra_len
    compressed = fetch(data_start, data_start + compressed_size - 1)
    if method == 0:
        data = compressed
    elif method == 8:
        data = zlib.decompress(compressed, -zlib.MAX_WBITS)
    else:
        raise RuntimeError(f"unsupported compression method {method} for {name}")
    if len(data) != uncompressed_size:
        raise RuntimeError(f"size mismatch for {name}")
    if binascii.crc32(data) & 0xFFFFFFFF != crc32:
        raise RuntimeError(f"CRC mismatch for {name}")
    target = OUT / name.removeprefix("A_detector/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    print(f"{name}\t{len(data)}\t{crc32:08x}")


def main() -> None:
    entries = central_directory()
    missing = WANTED - entries.keys()
    if missing:
        raise RuntimeError(f"missing entries: {sorted(missing)}")
    for name in sorted(WANTED):
        extract(name, entries[name])


if __name__ == "__main__":
    main()
