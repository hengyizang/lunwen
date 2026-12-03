#!/usr/bin/env python3
"""Audit the official PreDist v2 archive and build a small CC BY 4.0 subset."""

from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
import zipfile
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "predist_dataset_v2.zip"
OUT = ROOT / "audit_output"
META = ROOT / "metadata_subset"

SENSOR_MAP = {
    "outdoor_temperature": "outdoor_temperature",
    "p_hc1_return_temperature": "hc1_return_temperature",
    "s_hc1_supply_temperature": "hc1_supply_temperature",
    "s_dhw_supply_temperature": "dhw_supply_temperature",
    "p_net_supply_temperature": "net_supply_temperature",
    "p_net_return_temperature": "net_return_temperature",
    "p_net_meter_heat_power": "net_heat_power",
    "p_net_meter_flow": "net_flow",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def decode_csv(zf: zipfile.ZipFile, name: str):
    return io.TextIOWrapper(zf.open(name), encoding="utf-8-sig", newline="")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    META.mkdir(exist_ok=True)
    inventory = []
    profiles = []
    metadata_counts = {}
    subset_rows = []

    with zipfile.ZipFile(ARCHIVE) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            inventory.append(
                {
                    "path": info.filename,
                    "uncompressed_bytes": info.file_size,
                    "compressed_bytes": info.compress_size,
                    "crc32": f"{info.CRC:08x}",
                }
            )
            if "/operational_data/" not in info.filename:
                target = META / info.filename
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(info.filename))

        operational = [
            i.filename
            for i in zf.infolist()
            if not i.is_dir() and "/operational_data/" in i.filename
        ]
        for name in operational:
            with decode_csv(zf, name) as handle:
                reader = csv.DictReader(handle, delimiter=";")
                count = 0
                first_ts = None
                last_ts = None
                for row in reader:
                    count += 1
                    ts = row.get("timestamp", "")
                    if first_ts is None:
                        first_ts = ts
                    last_ts = ts
                profiles.append(
                    {
                        "path": name,
                        "rows": count,
                        "first_timestamp": first_ts,
                        "last_timestamp": last_ts,
                    }
                )

        for manufacturer in (1, 2):
            for label_file in ("faults.csv", "disturbances.csv", "normal_events.csv", "configuration_types.csv"):
                name = f"manufacturer {manufacturer}/{label_file}"
                with decode_csv(zf, name) as handle:
                    rows = sum(1 for _ in csv.DictReader(handle, delimiter=";"))
                metadata_counts[name] = rows

        # Deterministic two-manufacturer subset: the first seven elapsed days
        # of substation_1 for each manufacturer, normalized to common signals.
        for manufacturer in (1, 2):
            name = f"manufacturer {manufacturer}/operational_data/substation_1.csv"
            with decode_csv(zf, name) as handle:
                reader = csv.DictReader(handle, delimiter=";")
                start = None
                for source_row_number, row in enumerate(reader, start=2):
                    ts = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")
                    if start is None:
                        start = ts
                    if ts >= start + timedelta(days=7):
                        break
                    out = {
                        "manufacturer": manufacturer,
                        "substation_id": 1,
                        "source_path": name,
                        "source_row_number": source_row_number,
                        "timestamp": row["timestamp"],
                    }
                    for source, clean in SENSOR_MAP.items():
                        out[clean] = row.get(source, "")
                    subset_rows.append(out)

    fieldnames = [
        "manufacturer",
        "substation_id",
        "source_path",
        "source_row_number",
        "timestamp",
        *SENSOR_MAP.values(),
    ]
    subset_path = OUT / "representative_subset.csv.gz"
    with subset_path.open("wb") as raw_handle:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw_handle, mtime=0) as gz_handle:
            with io.TextIOWrapper(gz_handle, encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(subset_rows)

    inventory_path = OUT / "archive_inventory.csv"
    with inventory_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=inventory[0])
        writer.writeheader()
        writer.writerows(inventory)

    profile_path = OUT / "operational_profiles.csv"
    with profile_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=profiles[0])
        writer.writeheader()
        writer.writerows(profiles)

    interval_counts = Counter()
    for manufacturer in (1, 2):
        times = [
            datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")
            for row in subset_rows
            if row["manufacturer"] == manufacturer
        ]
        interval_counts[str(manufacturer)] = Counter(
            int((b - a).total_seconds()) for a, b in zip(times, times[1:])
        )

    summary = {
        "source_record": "https://zenodo.org/records/19496480",
        "source_doi_specific_version": "10.5281/zenodo.19496480",
        "concept_doi": "10.5281/zenodo.17522254",
        "version": "v2",
        "version_publication_date": "2026-04-10",
        "license": "CC BY 4.0",
        "archive_bytes": ARCHIVE.stat().st_size,
        "archive_md5": hashlib.md5(ARCHIVE.read_bytes()).hexdigest(),
        "archive_sha256": sha256(ARCHIVE),
        "archive_members": len(inventory),
        "operational_files": len(profiles),
        "operational_rows": sum(item["rows"] for item in profiles),
        "manufacturer_operational_files": {
            str(m): sum(p["path"].startswith(f"manufacturer {m}/") for p in profiles)
            for m in (1, 2)
        },
        "metadata_row_counts": metadata_counts,
        "subset_selection": "substation_1, first seven elapsed days, both manufacturers; normalized common signals; source row retained",
        "subset_rows": len(subset_rows),
        "subset_rows_by_manufacturer": {
            str(m): sum(row["manufacturer"] == m for row in subset_rows)
            for m in (1, 2)
        },
        "subset_interval_seconds_counts": {
            m: dict(sorted(counts.items())) for m, counts in interval_counts.items()
        },
        "subset_sha256": sha256(subset_path),
    }
    (OUT / "audit_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
