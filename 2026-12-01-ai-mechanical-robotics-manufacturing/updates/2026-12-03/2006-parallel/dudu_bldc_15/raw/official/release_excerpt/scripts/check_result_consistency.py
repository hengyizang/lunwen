"""
Checks project outputs against the declarations in tier-audit.yaml.

Copy into project scripts/. Run from project root after a reproduction run:
    python scripts/check_result_consistency.py

Supported check types:
  checksum   — SHA-256 of output file must match the stored value
  numerical  — numeric values in a JSON file must match a reference within tolerance
  exists-only — output file must exist

Exit codes:
    0  all checks passed (or large_dataset_skip: true)
    1  one or more checks failed, or tier-audit.yaml not found
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import yaml


def _load_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _check_numerical(
    actual_path: Path,
    reference_path: Path,
    tolerance: dict,
    label: str,
) -> list[str]:
    """Return list of failure messages (empty = pass)."""
    failures: list[str] = []

    try:
        actual = json.loads(actual_path.read_text(encoding="utf-8"))
        reference = json.loads(reference_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{label}: could not parse JSON — {exc}"]

    abs_tol = float(tolerance.get("absolute", 0.0))
    rel_tol = float(tolerance.get("relative", 0.0))

    def _compare(key: str, a: object, r: object) -> None:
        if isinstance(r, (int, float)) and isinstance(a, (int, float)):
            diff = abs(float(a) - float(r))
            if abs_tol and diff <= abs_tol:
                return
            if rel_tol and abs(float(r)) > 0 and diff / abs(float(r)) <= rel_tol:
                return
            if not abs_tol and not rel_tol:
                if a == r:
                    return
            failures.append(
                f"{label}: key '{key}' differs — actual={a}, reference={r}, diff={diff:.3e}"
            )
        elif isinstance(r, dict) and isinstance(a, dict):
            for k in r:
                _compare(f"{key}.{k}", a.get(k), r[k])
        elif a != r:
            failures.append(f"{label}: key '{key}' differs — actual={a!r}, reference={r!r}")

    if isinstance(reference, dict):
        for k, rv in reference.items():
            _compare(k, actual.get(k) if isinstance(actual, dict) else None, rv)
    else:
        failures.append(f"{label}: expected a JSON object, got {type(reference).__name__}")

    return failures


def run_checks(root: Path) -> tuple[list[str], list[str], list[str]]:
    """Return (passed, failed, skipped) labels."""
    audit_path = root / "tier-audit.yaml"
    if not audit_path.exists():
        print("ERROR: tier-audit.yaml not found")
        sys.exit(1)

    doc = _load_yaml(audit_path)

    if doc.get("large_dataset_skip"):
        reason = doc.get("skip_reason", "(no reason given)")
        print(f"Reproduction run skipped: large_dataset_skip = true\nReason: {reason}")
        sys.exit(0)

    outputs = doc.get("outputs", [])
    passed: list[str] = []
    failed: list[str] = []
    skipped: list[str] = []

    for item in outputs:
        path_str = item.get("path", "")
        check = item.get("check", "")
        label = f"{check}:{path_str}"
        output_path = root / path_str

        if not output_path.exists():
            failed.append(f"{label} — file not found")
            continue

        if check == "exists-only":
            passed.append(label)

        elif check == "checksum":
            stored = item.get("sha256", "")
            if not stored:
                actual_hash = _sha256(output_path)
                skipped.append(f"{label} — no sha256 stored (current: {actual_hash})")
                continue
            actual_hash = _sha256(output_path)
            if actual_hash == stored:
                passed.append(label)
            else:
                failed.append(f"{label} — sha256 mismatch (expected {stored[:12]}…, got {actual_hash[:12]}…)")

        elif check == "numerical":
            ref_str = item.get("reference", "")
            if not ref_str:
                skipped.append(f"{label} — no reference path declared")
                continue
            ref_path = root / ref_str
            if not ref_path.exists():
                failed.append(f"{label} — reference file not found: {ref_str}")
                continue
            tolerance = item.get("tolerance", {})
            failures = _check_numerical(output_path, ref_path, tolerance, label)
            if failures:
                failed.extend(failures)
            else:
                passed.append(label)

        else:
            skipped.append(f"{label} — unknown check type: {check!r}")

    return passed, failed, skipped


def main() -> None:
    root = Path(".")
    passed, failed, skipped = run_checks(root)

    if passed:
        print(f"Passed ({len(passed)}):")
        for p in passed:
            print(f"  [PASS]    {p}")
    if skipped:
        print(f"Skipped ({len(skipped)}):")
        for s in skipped:
            print(f"  [SKIP]    {s}")
    if failed:
        print(f"Failed ({len(failed)}):")
        for f in failed:
            print(f"  [FAIL]    {f}")
        sys.exit(1)

    if not failed:
        print(f"All {len(passed)} check(s) passed.")


if __name__ == "__main__":
    main()
