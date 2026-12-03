"""
Checks that every column in data/analysis/ has a variable-metadata.yaml entry
and every entry has a matching column in the analysis datasets.

Copy into project scripts/. Run from project root:
    python scripts/validate_variable_coverage.py

Exit codes:
    0  full coverage — no new or orphaned variables
    1  gaps found (new columns or orphaned entries)
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import yaml


def _load_manifest(root: Path) -> dict | None:
    path = root / "tier-project.yaml"
    if not path.exists():
        print("ERROR: tier-project.yaml not found")
        return None
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _dataset_columns(analysis_dir: Path) -> dict[str, set[str]]:
    """Return {rel_path: {column_names}} for all CSV/Parquet files."""
    result: dict[str, set[str]] = {}
    for path in sorted(p for p in analysis_dir.rglob("*") if p.suffix.lower() in {".csv", ".parquet"}):
        try:
            if path.suffix.lower() == ".csv":
                cols = set(pd.read_csv(path, nrows=0).columns)
            else:
                import pyarrow.parquet as pq
                cols = set(pq.read_schema(path).names)
            result[str(path.relative_to(analysis_dir.parent.parent))] = cols
        except Exception as exc:
            print(f"  WARNING: could not read schema of {path.name}: {exc}")
    return result


def validate(root: Path) -> list[str]:
    manifest = _load_manifest(root)
    if manifest is None:
        return ["tier-project.yaml missing or unreadable"]

    analysis_dir = root / manifest.get("data", {}).get("analysis_directory", "data/analysis")
    if not analysis_dir.exists():
        return [f"analysis directory not found: {analysis_dir.relative_to(root)}"]

    metadata_path = root / "docs/tier/variable-metadata.yaml"
    if not metadata_path.exists():
        return ["docs/tier/variable-metadata.yaml not found — run inspect_analysis_data.py first"]

    doc = yaml.safe_load(metadata_path.read_text(encoding="utf-8")) or {}
    entries = doc.get("variables", [])
    metadata_keys: set[tuple[str, str]] = {
        (e.get("variable", ""), e.get("dataset", "")) for e in entries
    }

    actual = _dataset_columns(analysis_dir)
    actual_keys: set[tuple[str, str]] = {
        (col, dataset) for dataset, cols in actual.items() for col in cols
    }

    issues: list[str] = []

    new_columns = actual_keys - metadata_keys
    for col, dataset in sorted(new_columns):
        issues.append(f"NEW COLUMN (not in metadata): {col} in {dataset}")

    orphaned = metadata_keys - actual_keys
    for col, dataset in sorted(orphaned):
        issues.append(f"ORPHANED ENTRY (not in data): {col} in {dataset}")

    return issues


def main() -> None:
    root = Path(".")
    issues = validate(root)

    if not issues:
        print("Variable coverage check passed — all columns documented.")
        sys.exit(0)

    print(f"Coverage gaps found: {len(issues)} issue(s)")
    for issue in issues:
        print(f"  {issue}")
    sys.exit(1)


if __name__ == "__main__":
    main()
