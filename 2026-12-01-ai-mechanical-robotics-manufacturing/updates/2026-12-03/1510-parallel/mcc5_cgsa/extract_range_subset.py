#!/usr/bin/env python3
"""Audit the fixed author HF mirror by HTTP Range and extract 200 raw CSV rows.

The 6.2 GB ZIP is never downloaded in full.  curl is used because the execution
environment's outbound proxy is already configured for it.  The selected rows
remain headerless exactly as released; no channel names are invented.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
import zipfile
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REVISION = "897bc5d2504980418249f98e733bfd7f61056186"
URL = (
    "https://huggingface.co/datasets/Samlzy/MCC5-THU-Motor/resolve/"
    f"{REVISION}/MCC5-THU%20Motor_speed_circulation.zip"
)
TOTAL_BYTES = 6_202_740_516
PLATFORM_LINKED_ETAG = "b82afc81667b4c08261b22b366020b49c3d312d92eb3256a7af08846020f4bc3"
CACHE_BYTES = 2 * 1024 * 1024


class CurlRangeReader(io.RawIOBase):
    def __init__(self) -> None:
        self.position = 0
        self.cache_start = -1
        self.cache = b""

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def tell(self) -> int:
        return self.position

    def seek(self, offset: int, whence: int = 0) -> int:
        if whence == 0:
            self.position = offset
        elif whence == 1:
            self.position += offset
        elif whence == 2:
            self.position = TOTAL_BYTES + offset
        else:
            raise ValueError(f"unsupported whence: {whence}")
        return self.position

    def _fill(self) -> None:
        self.cache_start = (self.position // CACHE_BYTES) * CACHE_BYTES
        end = min(TOTAL_BYTES - 1, self.cache_start + CACHE_BYTES - 1)
        proc = subprocess.run(
            [
                "curl", "-Ls", "--fail", "--max-time", "180", "--range",
                f"{self.cache_start}-{end}", URL,
            ],
            check=True,
            capture_output=True,
        )
        self.cache = proc.stdout
        expected = end - self.cache_start + 1
        if len(self.cache) != expected:
            raise RuntimeError(f"short range response: {len(self.cache)} != {expected}")

    def read(self, size: int = -1) -> bytes:
        if self.position >= TOTAL_BYTES:
            return b""
        if size < 0:
            size = TOTAL_BYTES - self.position
        result = bytearray()
        while size and self.position < TOTAL_BYTES:
            if not (self.cache_start <= self.position < self.cache_start + len(self.cache)):
                self._fill()
            offset = self.position - self.cache_start
            take = min(size, len(self.cache) - offset)
            result.extend(self.cache[offset : offset + take])
            self.position += take
            size -= take
        return bytes(result)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    reader = CurlRangeReader()
    with zipfile.ZipFile(reader) as archive:
        infos = archive.infolist()
        inventory_path = ROOT / "speed_zip_inventory.csv"
        with inventory_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["filename", "uncompressed_bytes", "compressed_bytes", "crc32", "header_offset"])
            for info in infos:
                writer.writerow([info.filename, info.file_size, info.compress_size, f"{info.CRC:08x}", info.header_offset])

        usable = sorted(
            [
                info for info in infos
                if info.filename.endswith(".csv") and "/._" not in info.filename
            ],
            key=lambda item: item.filename,
        )
        selected = usable[0]
        output_path = ROOT / "bearing_ball_H_20Nm_1000rpm_first200_headerless.csv"
        rows = []
        with archive.open(selected) as source:
            for _ in range(200):
                line = source.readline()
                if not line:
                    break
                rows.append(line)
        output_path.write_bytes(b"".join(rows))

    parsed = list(csv.reader(output_path.open(newline="", encoding="utf-8")))
    column_counts = Counter(len(row) for row in parsed)
    first_column = [float(row[0]) for row in parsed]
    first_column_steps = [right - left for left, right in zip(first_column, first_column[1:])]
    summary = {
        "author_mirror": {
            "fixed_revision": REVISION,
            "archive_url": URL,
            "archive_bytes": TOTAL_BYTES,
            "platform_linked_etag": PLATFORM_LINKED_ETAG,
            "coverage": "HTTP Range: complete ZIP central directory plus the selected member prefix; not a full archive download",
        },
        "inventory": {
            "members": len(infos),
            "usable_csv_members": len(usable),
            "hidden_appledouble_members": sum("/._" in info.filename for info in infos),
            "uncompressed_bytes": sum(info.file_size for info in infos),
            "compressed_bytes": sum(info.compress_size for info in infos),
        },
        "subset": {
            "source_member": selected.filename,
            "source_member_uncompressed_bytes": selected.file_size,
            "source_member_compressed_bytes": selected.compress_size,
            "source_member_crc32": f"{selected.CRC:08x}",
            "rows": len(parsed),
            "column_count_distribution": dict(sorted(column_counts.items())),
            "first_column_start": first_column[0],
            "first_column_step_seconds": first_column_steps[0],
            "first_column_all_steps_match_1_over_12800_within_1e_12": all(
                abs(step - 1 / 12_800) <= 1e-12 for step in first_column_steps
            ),
            "bytes": output_path.stat().st_size,
            "sha256": sha256(output_path),
            "note": "Raw headerless prefix. It has one uniform time column plus eight synchronous signal columns; no header was inserted.",
        },
    }
    (ROOT / "range_audit_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
