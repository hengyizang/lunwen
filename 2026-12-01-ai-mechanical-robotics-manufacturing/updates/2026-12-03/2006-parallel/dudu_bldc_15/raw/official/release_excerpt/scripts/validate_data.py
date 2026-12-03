"""
Validate analysis datasets against constraints declared in variable-metadata.yaml.

Copy into project scripts/. Run from project root:
    python scripts/validate_data.py [--metadata docs/tier/variable-metadata.yaml]

Blocking failures (type, unique, not_null on identifiers) cause exit code 1.
Advisory findings (range, allowed_values, foreign_key, not_null on non-identifiers)
are printed but do not affect the exit code.

Exit codes:
    0  no blocking failures (advisory warnings may be present)
    1  one or more blocking failures
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd
import yaml


def _load_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _load_data(project_root: Path) -> dict[str, pd.DataFrame]:
    """Load analysis datasets from tier-project.yaml or data/analysis/."""
    tier_path = project_root / "tier-project.yaml"
    if tier_path.exists():
        tp = _load_yaml(tier_path)
        data_dir = tp.get("data", {}).get("analysis_directory", "data/analysis")
    else:
        data_dir = "data/analysis"

    frames: dict[str, pd.DataFrame] = {}
    directory = project_root / data_dir
    if not directory.exists():
        return frames
    for path in sorted(directory.rglob("*.csv")):
        frames[path.name] = pd.read_csv(path, low_memory=False)
    for path in sorted(directory.rglob("*.parquet")):
        frames[path.name] = pd.read_parquet(path)
    return frames


def _check_type(series: pd.Series, declared: str, label: str) -> str | None:
    type_map = {
        "float": ("float64", "float32", "float16"),
        "int": ("int64", "int32", "int16", "int8", "uint64", "uint32"),
        "str": ("object", "string"),
        "bool": ("bool",),
        "date": ("object",),
        "datetime": ("datetime64[ns]",),
    }
    expected = type_map.get(declared, ())
    actual = str(series.dtype)
    if expected and actual not in expected:
        return f"[BLOCKING] {label}: type declared={declared}, actual dtype={actual}"
    return None


def validate(project_root: Path, metadata_path: Path) -> tuple[list[str], list[str]]:
    blocking: list[str] = []
    advisory: list[str] = []

    if not metadata_path.exists():
        print(f"ERROR: {metadata_path} not found")
        sys.exit(1)

    doc = _load_yaml(metadata_path)
    variables = doc.get("variables", [])
    frames = _load_data(project_root)

    for entry in variables:
        var = entry.get("variable", "?")
        dataset = entry.get("dataset", "")
        var_type = entry.get("type", "")
        constraints = entry.get("constraints", {})

        if not constraints:
            continue

        df = frames.get(Path(dataset).name)
        if df is None:
            advisory.append(f"[SKIP] {dataset}: file not loaded (not in analysis directory)")
            continue

        if var not in df.columns:
            blocking.append(f"[BLOCKING] {dataset}.{var}: column not found")
            continue

        series = df[var]
        label = f"{dataset}.{var}"

        # type — blocking
        if "type" in constraints:
            err = _check_type(series, constraints["type"], label)
            if err:
                blocking.append(err)

        # not_null
        null_count = series.isna().sum()
        if constraints.get("not_null") and null_count > 0:
            msg = f"{label}: {null_count} null value(s)"
            if var_type == "identifier":
                blocking.append(f"[BLOCKING] {msg}")
            else:
                advisory.append(f"[ADVISORY] {msg}")

        # unique — blocking for identifiers
        if constraints.get("unique"):
            dup_count = series.dropna().duplicated().sum()
            if dup_count > 0:
                blocking.append(f"[BLOCKING] {label}: {dup_count} duplicate value(s)")

        # range — advisory
        if "range" in constraints:
            r = constraints["range"]
            mn, mx = r.get("min"), r.get("max")
            numeric = pd.to_numeric(series, errors="coerce")
            if mn is not None:
                below = (numeric < mn).sum()
                if below:
                    advisory.append(f"[ADVISORY] {label}: {below} value(s) below min={mn}")
            if mx is not None:
                above = (numeric > mx).sum()
                if above:
                    advisory.append(f"[ADVISORY] {label}: {above} value(s) above max={mx}")

        # allowed_values — advisory
        if "allowed_values" in constraints:
            allowed = set(constraints["allowed_values"])
            unexpected = set(series.dropna().unique()) - allowed
            if unexpected:
                advisory.append(
                    f"[ADVISORY] {label}: unexpected value(s): "
                    + ", ".join(str(v) for v in sorted(unexpected))
                )

        # foreign_key — advisory
        if "foreign_key" in constraints:
            fk = constraints["foreign_key"]
            ref_path = project_root / fk.get("file", "")
            ref_col = fk.get("column", "")
            if not ref_path.exists():
                blocking.append(f"[BLOCKING] {label}: foreign_key file not found: {ref_path}")
            else:
                try:
                    ref_df = pd.read_csv(ref_path) if ref_path.suffix == ".csv" else pd.read_parquet(ref_path)
                    if ref_col not in ref_df.columns:
                        blocking.append(f"[BLOCKING] {label}: foreign_key column '{ref_col}' not in {ref_path.name}")
                    else:
                        ref_vals = set(ref_df[ref_col].dropna())
                        missing = set(series.dropna()) - ref_vals
                        if missing:
                            advisory.append(
                                f"[ADVISORY] {label}: {len(missing)} value(s) not in "
                                f"{ref_path.name}.{ref_col}"
                            )
                except Exception as exc:
                    advisory.append(f"[ADVISORY] {label}: could not read foreign_key file — {exc}")

    return blocking, advisory


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate data against variable-metadata.yaml constraints.")
    parser.add_argument(
        "--metadata",
        default="docs/tier/variable-metadata.yaml",
        help="Path to variable-metadata.yaml",
    )
    args = parser.parse_args()

    root = Path(".")
    blocking, advisory = validate(root, root / args.metadata)

    if advisory:
        print(f"Advisory ({len(advisory)}):")
        for a in advisory:
            print(f"  {a}")
    if blocking:
        print(f"Blocking ({len(blocking)}):")
        for b in blocking:
            print(f"  {b}")
        sys.exit(1)

    total = len(blocking) + len(advisory)
    if total == 0:
        print("Validation passed — no findings.")
    else:
        print(f"Validation passed with {len(advisory)} advisory finding(s).")


if __name__ == "__main__":
    main()
