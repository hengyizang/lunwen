#!/usr/bin/env python3
"""Extract one complete 10-frame segment per process and split from AMVOS."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import zipfile


HERE = Path(__file__).resolve().parent
SOURCE = Path("/tmp/AMVOS.zip")
OUT = HERE / "representative_original"
PROCESSES = ["LHWDED", "PAW", "TIG", "irPOLYMER", "visPOLYMER"]
SPLITS = ["train", "test"]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


with zipfile.ZipFile(SOURCE) as archive:
    names = [name for name in archive.namelist() if not name.startswith("__MACOSX/")]
    payload_files = [name for name in names if not name.endswith("/")]

    with (HERE / "archive_inventory.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["member", "uncompressed_bytes", "crc32"])
        for info in archive.infolist():
            writer.writerow([info.filename, info.file_size, f"{info.CRC:08x}"])

    rows = []
    selected_segments = {}
    for process in PROCESSES:
        selected_segments[process] = {}
        for split in SPLITS:
            image_prefix = f"AMVOS/{process}/JPEGImages/{split}/"
            mask_prefix = f"AMVOS/{process}/Annotations/{split}/"
            image_segments = {
                name[len(image_prefix):].split("/", 1)[0]
                for name in payload_files
                if name.startswith(image_prefix) and "/" in name[len(image_prefix):]
            }
            mask_segments = {
                name[len(mask_prefix):].split("/", 1)[0]
                for name in payload_files
                if name.startswith(mask_prefix) and "/" in name[len(mask_prefix):]
            }
            segment = sorted(image_segments & mask_segments, key=lambda value: (int(value), value))[0]
            selected_segments[process][split] = segment
            prefixes = {
                "image": f"{image_prefix}{segment}/",
                "mask": f"{mask_prefix}{segment}/",
            }
            for kind, prefix in prefixes.items():
                members = sorted(name for name in payload_files if name.startswith(prefix))
                if len(members) != 10:
                    raise RuntimeError(f"expected 10 {kind} frames for {process}/{split}/{segment}, got {len(members)}")
                for member in members:
                    relative = Path(member).relative_to("AMVOS")
                    destination = OUT / relative
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(archive.read(member))
                    rows.append({
                        "process": process,
                        "split": split,
                        "segment": segment,
                        "kind": kind,
                        "source_member": member,
                        "relative_path": destination.relative_to(HERE).as_posix(),
                        "bytes": destination.stat().st_size,
                        "sha256": sha256(destination),
                    })

with (HERE / "representative_manifest.csv").open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

summary = {
    "source": "https://doi.org/10.7910/DVN/5GSQTS",
    "source_version": "1.0",
    "source_file": "AMVOS.zip",
    "source_bytes": SOURCE.stat().st_size,
    "source_md5": hashlib.md5(SOURCE.read_bytes()).hexdigest(),
    "source_sha256": sha256(SOURCE),
    "license": "CC0-1.0",
    "subsetting_rule": "lexicographically/numerically first complete segment for every process and split; all 10 original JPG frames and 10 original PNG masks retained",
    "selected_segments": selected_segments,
    "selected_files": len(rows),
    "selected_bytes": sum(row["bytes"] for row in rows),
    "archive_entries": 4031,
    "payload_files_without_macos_metadata": len(payload_files),
}
(HERE / "extraction_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
