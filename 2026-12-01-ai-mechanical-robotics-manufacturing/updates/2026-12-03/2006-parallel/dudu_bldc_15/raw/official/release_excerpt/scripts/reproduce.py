"""Reproduce the dataset-only DUDU-BLDC 1.5 workflow."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


PIPELINE = [
    "scripts/processing/preprocess_recordings.py",
    "scripts/generate_metadata.py",
    "scripts/validate_variable_coverage.py",
    "scripts/validate_data.py",
    "scripts/validate_dataset.py",
    "scripts/generate_descriptive_outputs.py",
    "scripts/render_data_appendix.py",
]


def main() -> None:
    """Execute each declared dataset step and stop on the first failure."""
    root = Path(__file__).resolve().parent.parent
    for relative in PIPELINE:
        print(f"\n=== {relative} ===", flush=True)
        subprocess.run([sys.executable, relative], cwd=root, check=True)


if __name__ == "__main__":
    main()
