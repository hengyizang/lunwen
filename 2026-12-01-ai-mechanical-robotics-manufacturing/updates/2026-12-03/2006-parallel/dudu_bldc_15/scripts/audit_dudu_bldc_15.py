#!/usr/bin/env python3
"""Audit the official DUDU-BLDC 1.5 ZIP and build a small raw-data sample.

The sample contains 100 consecutive rows beginning at t=2 s from one raw
recording for every motor x mechanical-condition cell.  It is not a training
split and must not be treated as statistically independent observations.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile


ARCHIVE_MD5 = "833bc40dd564ca9fb7d030a9243b756c"
ARCHIVE_SHA256 = "80dd51ec81e5f338695536c3dfedd1e7aeba17d7b7f5b3f9ce719a124a3e6f3a"
ARCHIVE_BYTES = 121_477_675
SAMPLE_START_ROW = 40_000  # 2 seconds at 20 kHz, zero-based data-row index
SAMPLE_ROWS = 100


def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def parse_checksum_manifest(text: str) -> dict[str, str]:
    rows: dict[str, str] = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        value, name = line.split(maxsplit=1)
        rows[name.lstrip("* ")] = value
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("zip", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    archive = args.zip.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)

    archive_md5 = digest(archive, "md5")
    archive_sha256 = digest(archive, "sha256")
    if archive.stat().st_size != ARCHIVE_BYTES:
        raise SystemExit("unexpected archive size")
    if archive_md5 != ARCHIVE_MD5 or archive_sha256 != ARCHIVE_SHA256:
        raise SystemExit("official archive hash mismatch")

    with ZipFile(archive) as zf:
        members = [entry for entry in zf.infolist() if not entry.is_dir()]
        roots = {entry.filename.split("/", 1)[0] for entry in members}
        if len(roots) != 1:
            raise SystemExit("unexpected archive layout")
        root = roots.pop() + "/"

        checksums = parse_checksum_manifest(
            zf.read(root + "CHECKSUMS.sha256").decode("utf-8")
        )
        checksum_failures: list[str] = []
        for relative, expected in checksums.items():
            actual = hashlib.sha256(zf.read(root + relative)).hexdigest()
            if actual != expected:
                checksum_failures.append(relative)
        if checksum_failures:
            raise SystemExit(f"internal checksum failures: {checksum_failures}")

        analysis_name = root + "data/analysis/motors_dudu_bldc_1_5.csv"
        analysis_text = zf.read(analysis_name).decode("utf-8-sig")
        analysis_rows = list(csv.DictReader(io.StringIO(analysis_text)))
        by_recording: dict[str, int] = Counter(row["recording_id"] for row in analysis_rows)
        class_counts = Counter(row["Class"] for row in analysis_rows)
        motor_counts = Counter(row["motor_id"] for row in analysis_rows)
        class_motor_sets: dict[str, set[str]] = defaultdict(set)
        for row in analysis_rows:
            class_motor_sets[row["Class"]].add(row["motor_id"])

        raw_names = sorted(
            entry.filename
            for entry in members
            if entry.filename.startswith(root + "data/input/")
            and entry.filename.upper().endswith(".CSV")
        )
        selected: list[str] = []
        seen_cells: set[tuple[str, str]] = set()
        for name in raw_names:
            stem = Path(name).stem
            motor, condition_and_repeat = stem.split("-", 1)
            condition = condition_and_repeat.rsplit("-", 1)[0]
            cell = (motor, condition)
            if cell not in seen_cells:
                selected.append(name)
                seen_cells.add(cell)

        sample_dir = output / "representative_raw_subseries"
        sample_dir.mkdir(parents=True, exist_ok=True)
        sample_manifest: list[dict[str, object]] = []
        for name in selected:
            lines = zf.read(name).splitlines(keepends=True)
            header = lines[:7]
            data = lines[7:]
            subset = header + data[SAMPLE_START_ROW:SAMPLE_START_ROW + SAMPLE_ROWS]
            target = sample_dir / Path(name).name
            target.write_bytes(b"".join(subset))
            sample_manifest.append(
                {
                    "source_member": name.removeprefix(root),
                    "source_archive_sha256": archive_sha256,
                    "data_row_start_zero_based": SAMPLE_START_ROW,
                    "data_rows": len(subset) - len(header),
                    "sample_sha256": digest(target, "sha256"),
                    "sample_bytes": target.stat().st_size,
                }
            )

        summary = {
            "candidate": "DUDU-BLDC 1.5",
            "archive": {
                "bytes": archive.stat().st_size,
                "md5": archive_md5,
                "sha256": archive_sha256,
                "zip_members_including_directories": len(zf.infolist()),
                "files": len(members),
                "uncompressed_bytes": sum(entry.file_size for entry in members),
                "internal_checksum_entries_verified": len(checksums),
                "internal_checksum_failures": checksum_failures,
            },
            "experiment_units": {
                "raw_recordings": len(raw_names),
                "physical_motors": len(motor_counts),
                "processed_windows": len(analysis_rows),
                "windows_per_recording": dict(sorted(by_recording.items())),
                "all_recordings_have_eight_windows": set(by_recording.values()) == {8},
                "class_window_counts": dict(sorted(class_counts.items())),
                "motor_window_counts": dict(sorted(motor_counts.items())),
                "class_motor_sets": {
                    key: sorted(value) for key, value in sorted(class_motor_sets.items())
                },
            },
            "risk_flags": {
                "window_pseudoreplication": (
                    "400 windows are nested within 50 recordings; recording_id must be the split group"
                ),
                "device_identity_confounding": (
                    "Healthy/Mech_Damage use NOWY,NOWY2; electrical-fault classes use F1,F3,F8"
                ),
                "unseen_motor_transfer": (
                    "motor-held-out evaluation is required and is much weaker than recording-grouped evaluation"
                ),
            },
            "representative_subseries": sample_manifest,
        }
        (output / "audit_summary.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
