#!/usr/bin/env python3
"""Recompute the published chronological split/window arithmetic."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "derived" / "audit_summary.json"
LOOKBACK = 128


def audit(name: str, boundaries: tuple[int, int, int], step_seconds: float) -> dict:
    train, validation, test = boundaries
    result = {
        "timeline_points": sum(boundaries),
        "point_split": {"train": train, "validation": validation, "test": test},
        "horizons": {},
    }
    for horizon in (1, 8, 32):
        counts = {
            "train_windows": train - LOOKBACK - horizon + 1,
            "validation_windows": validation - horizon + 1,
            "test_windows": test - horizon + 1,
            "physical_horizon_seconds": horizon * step_seconds,
        }
        result["horizons"][str(horizon)] = counts
    result["common_test_origins"] = test - 32 + 1
    return result


def main() -> None:
    result = {
        "lookback_steps": LOOKBACK,
        "DB1": audit("DB1", (16799, 3600, 3600), 0.05),
        "DB2": audit("DB2", (688, 148, 148), 600.0),
    }
    expected = {
        "DB1": {
            "1": (16671, 3600, 3600),
            "8": (16664, 3593, 3593),
            "32": (16640, 3569, 3569),
            "common": 3569,
        },
        "DB2": {
            "1": (560, 148, 148),
            "8": (553, 141, 141),
            "32": (529, 117, 117),
            "common": 117,
        },
    }
    checks = {}
    for dataset in ("DB1", "DB2"):
        checks[dataset] = {}
        for horizon in ("1", "8", "32"):
            got = result[dataset]["horizons"][horizon]
            checks[dataset][horizon] = (
                got["train_windows"],
                got["validation_windows"],
                got["test_windows"],
            ) == expected[dataset][horizon]
        checks[dataset]["common"] = result[dataset]["common_test_origins"] == expected[dataset]["common"]
    result["checks"] = checks
    result["status"] = "PASS" if all(all(v.values()) for v in checks.values()) else "FAIL"
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(result["status"])


if __name__ == "__main__":
    main()
