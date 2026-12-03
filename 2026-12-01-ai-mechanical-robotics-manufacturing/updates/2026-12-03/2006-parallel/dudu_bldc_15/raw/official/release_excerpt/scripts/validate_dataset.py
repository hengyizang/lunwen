"""Validate raw, metadata, and processed DUDU-BLDC 1.5 artifacts."""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

import pandas as pd


EXPECTED_CLASSES = {
    "Healthy": 80,
    "Mech_Damage": 80,
    "Elec_Damage": 120,
    "Mech_Elec_Damage": 120,
}
EXPECTED_MOTORS = {"NOWY", "NOWY2", "F1", "F3", "F8"}
ROTO_HARMONICS = [
    "ROTO (RPM) Amp @ 1x RPM",
    "ROTO (RPM) Amp @ 2x RPM",
    "ROTO (RPM) Amp @ 3x RPM",
]


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate(root: Path) -> dict[str, object]:
    """Return declared validation counts or raise on any invariant failure."""
    raw_files = sorted((root / "data" / "input").glob("*.CSV"))
    if len(raw_files) != 50:
        raise ValueError(f"Expected 50 raw files; found {len(raw_files)}.")
    for path in raw_files:
        header = path.read_text(encoding="utf-8", errors="strict")[:1000]
        if "Delta              : 5E-05 sec." not in header:
            raise ValueError(f"Unexpected sampling interval header: {path.name}")
        if "Number of channels : 9" not in header:
            raise ValueError(f"Unexpected channel-count header: {path.name}")

    recordings = pd.read_csv(root / "data" / "metadata" / "recordings.csv")
    motors = pd.read_csv(root / "data" / "metadata" / "motors.csv")
    processed = pd.read_csv(root / "data" / "analysis" / "motors_dudu_bldc_1_5.csv")

    if len(recordings) != 50 or recordings["recording_id"].nunique() != 50:
        raise ValueError("Recording metadata must contain 50 unique recording_id values.")
    if set(motors["motor_id"]) != EXPECTED_MOTORS:
        raise ValueError("Motor metadata does not contain the five declared motors.")
    if len(processed) != 400:
        raise ValueError(f"Expected 400 processed rows; found {len(processed)}.")
    if processed["recording_id"].nunique() != 50:
        raise ValueError("Processed data must preserve 50 recording identifiers.")
    if set(processed["motor_id"]) != EXPECTED_MOTORS:
        raise ValueError("Processed data must preserve all five motor identifiers.")
    windows = processed.groupby("recording_id").size()
    if not windows.eq(8).all():
        raise ValueError(f"Every recording must have 8 windows; found {Counter(windows)}.")
    class_counts = processed["Class"].value_counts().to_dict()
    if class_counts != EXPECTED_CLASSES:
        raise ValueError(f"Unexpected class counts: {class_counts}")
    if processed.isna().any().any():
        raise ValueError("Processed table contains missing values.")
    if not processed[ROTO_HARMONICS].nunique(axis=1).eq(1).all():
        raise ValueError("The three compatibility-only ROTO harmonics must match row-wise.")
    if set(processed["recording_id"]) != set(recordings["recording_id"]):
        raise ValueError("Processed recording identifiers do not match recording metadata.")

    declared_checksums = {}
    for line in (root / "data" / "metadata" / "raw-file-checksums.sha256").read_text(
        encoding="utf-8"
    ).splitlines():
        digest, relative = line.split("  ", maxsplit=1)
        declared_checksums[relative] = digest
    for path in raw_files:
        relative = f"data/input/{path.name}"
        if declared_checksums.get(relative) != _sha256(path):
            raise ValueError(f"Raw-file checksum mismatch: {relative}")

    return {
        "status": "passed",
        "raw_files": 50,
        "recordings": 50,
        "motors": 5,
        "processed_rows": 400,
        "windows_per_recording": 8,
        "class_counts": EXPECTED_CLASSES,
        "raw_checksums_verified": 50,
        "invalid_roto_harmonics_identical_rowwise": True,
    }


def main() -> None:
    """Run validation and write a deterministic JSON result."""
    root = Path(__file__).resolve().parent.parent
    result = validate(root)
    output = root / "outputs" / "results" / "dataset-validation.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

