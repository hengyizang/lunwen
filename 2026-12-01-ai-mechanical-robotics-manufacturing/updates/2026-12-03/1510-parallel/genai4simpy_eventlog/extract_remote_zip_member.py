#!/usr/bin/env python3
"""Audit Figshare v6 remotely and extract one deterministic complete XES member.

The 1.097 GB clean-event-log ZIP is never downloaded in full. HTTP byte ranges
are used to read its end-of-central-directory record, complete central directory,
and the smallest non-empty XES member. The script also snapshots the official
Figshare metadata and downloads the small official README and license files.
"""

from __future__ import annotations

import csv
import hashlib
import json
import struct
import time
import urllib.request
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ARTICLE_API = "https://api.figshare.com/v2/articles/20130794/versions/6"
ZIP_FILE_ID = 46844575
ZIP_URL = f"https://ndownloader.figshare.com/files/{ZIP_FILE_ID}"
README_URL = "https://ndownloader.figshare.com/files/39960181"
LICENSE_URL = "https://ndownloader.figshare.com/files/36015236"


def fetch(url: str, *, byte_range: str | None = None, retries: int = 8) -> bytes:
    headers = {"Range": byte_range} if byte_range else {}
    error: Exception | None = None
    for attempt in range(retries):
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except Exception as exc:  # transient signed-URL expiry/redirect failures
            error = exc
            time.sleep(min(1 + attempt, 5))
    raise RuntimeError(f"failed after {retries} attempts: {url} {byte_range}") from error


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    raw_dir = ROOT / "raw"
    derived_dir = ROOT / "derived"
    raw_dir.mkdir(parents=True, exist_ok=True)
    derived_dir.mkdir(parents=True, exist_ok=True)

    metadata_raw = fetch(ARTICLE_API)
    metadata = json.loads(metadata_raw)
    (raw_dir / "figshare_v6_record.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    official_readme = fetch(README_URL)
    official_license = fetch(LICENSE_URL)
    (raw_dir / "official_README.md").write_bytes(official_readme)
    (raw_dir / "official_LICENSE.txt").write_bytes(official_license)

    total_size = next(file["size"] for file in metadata["files"] if file["id"] == ZIP_FILE_ID)
    tail_start = max(0, total_size - 65536)
    tail = fetch(ZIP_URL, byte_range=f"bytes={tail_start}-{total_size - 1}")
    eocd_at = tail.rfind(b"PK\x05\x06")
    if eocd_at < 0:
        raise ValueError("ZIP EOCD not found")
    _, disk, cd_disk, disk_entries, total_entries, cd_size, cd_offset, comment_len = struct.unpack_from(
        "<4s4H2LH", tail, eocd_at
    )
    if disk or cd_disk or disk_entries != total_entries or comment_len:
        raise ValueError("unexpected multipart or commented ZIP")

    central = fetch(ZIP_URL, byte_range=f"bytes={cd_offset}-{cd_offset + cd_size - 1}")
    entries: list[dict[str, int | str]] = []
    cursor = 0
    while cursor < len(central):
        values = struct.unpack_from("<4s6H3L5H2L", central, cursor)
        signature, *rest = values
        if signature != b"PK\x01\x02":
            raise ValueError(f"bad central directory signature at {cursor}")
        (
            _version_made,
            _version_needed,
            flag,
            compression,
            _mod_time,
            _mod_date,
            crc32,
            compressed_size,
            uncompressed_size,
            name_len,
            extra_len,
            comment_size,
            _disk_start,
            _internal_attr,
            _external_attr,
            local_offset,
        ) = rest
        name_raw = central[cursor + 46 : cursor + 46 + name_len]
        name = name_raw.decode("utf-8" if flag & 0x800 else "cp437")
        entries.append(
            {
                "name": name,
                "uncompressed_bytes": uncompressed_size,
                "compressed_bytes": compressed_size,
                "compression_method": compression,
                "crc32": f"{crc32:08x}",
                "local_header_offset": local_offset,
            }
        )
        cursor += 46 + name_len + extra_len + comment_size
    if cursor != cd_size or len(entries) != total_entries:
        raise ValueError("central directory length/count mismatch")

    inventory_path = derived_dir / "clean_event_log_zip_inventory.csv"
    with inventory_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(entries[0]))
        writer.writeheader()
        writer.writerows(entries)

    xes_entries = [entry for entry in entries if str(entry["name"]).lower().endswith(".xes")]
    representative = min(xes_entries, key=lambda entry: (int(entry["uncompressed_bytes"]), str(entry["name"])))
    offset = int(representative["local_header_offset"])
    compressed_size = int(representative["compressed_bytes"])
    probe = fetch(ZIP_URL, byte_range=f"bytes={offset}-{offset + 65535}")
    local = struct.unpack_from("<4s5H3L2H", probe, 0)
    signature, _ver, _flag, compression, _time, _date, _crc, _cs, _us, name_len, extra_len = local
    if signature != b"PK\x03\x04":
        raise ValueError("bad local header")
    data_start = 30 + name_len + extra_len
    compressed = probe[data_start : data_start + compressed_size]
    if len(compressed) != compressed_size:
        end = offset + data_start + compressed_size - 1
        complete = fetch(ZIP_URL, byte_range=f"bytes={offset}-{end}")
        compressed = complete[data_start : data_start + compressed_size]
    if compression == 8:
        payload = zlib.decompress(compressed, -15)
    elif compression == 0:
        payload = compressed
    else:
        raise ValueError(f"unsupported compression method {compression}")
    if len(payload) != int(representative["uncompressed_bytes"]):
        raise ValueError("representative size mismatch")
    if f"{zlib.crc32(payload) & 0xFFFFFFFF:08x}" != representative["crc32"]:
        raise ValueError("representative CRC mismatch")
    representative_path = raw_dir / Path(str(representative["name"])).name
    representative_path.write_bytes(payload)

    summary = {
        "figshare": {
            "doi": metadata["doi"],
            "version": metadata["version"],
            "first_online": metadata["timeline"]["firstOnline"],
            "version_published": metadata["published_date"],
            "license": metadata["license"]["name"],
            "record_bytes": metadata["size"],
        },
        "clean_event_log_zip": {
            "figshare_file_id": ZIP_FILE_ID,
            "bytes": total_size,
            "platform_md5": next(file["computed_md5"] for file in metadata["files"] if file["id"] == ZIP_FILE_ID),
            "central_directory_offset": cd_offset,
            "central_directory_bytes": cd_size,
            "members": len(entries),
            "xes_members": len(xes_entries),
            "directory_members": sum(str(entry["name"]).endswith("/") for entry in entries),
            "uncompressed_member_bytes": sum(int(entry["uncompressed_bytes"]) for entry in entries),
        },
        "representative_complete_member": {
            **representative,
            "local_path": representative_path.relative_to(ROOT).as_posix(),
            "sha256": sha256_bytes(payload),
            "selection": "smallest non-empty .xes member by uncompressed bytes, then lexical name",
        },
        "small_official_files": {
            "README": {"bytes": len(official_readme), "sha256": sha256_bytes(official_readme)},
            "LICENSE": {"bytes": len(official_license), "sha256": sha256_bytes(official_license)},
        },
    }
    (derived_dir / "remote_zip_audit.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
