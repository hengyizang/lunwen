#!/usr/bin/env python3
"""Extract one complete held-out 60 s hydraulic cycle per valve class."""

from __future__ import annotations

import argparse
import csv
import gzip
from pathlib import Path

import numpy as np


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("prepared_npz", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    z = np.load(args.prepared_npz, allow_pickle=False)
    x, y, split, group, profile = (z[k] for k in ("x", "y", "split", "group", "profile"))
    assert x.shape == (2205, 6, 1000)
    assert set(np.unique(y)) == {0, 1, 2, 3}
    chosen = [int(np.flatnonzero((y == klass) & (split == 2))[0]) for klass in range(4)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.output, "wt", encoding="utf-8", newline="") as handle:
        fields = [
            "source_cycle_1based", "split", "nuisance_group", "valve_class_index",
            "valve_percent", "cooler_percent", "pump_leakage", "accumulator_bar",
            "stable_flag", "channel", "sample_index_100Hz_block_average", "pressure_value",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for idx in chosen:
            valve, cooler, pump, accumulator, stable = map(int, profile[idx])
            for channel in range(6):
                for sample, value in enumerate(x[idx, channel]):
                    writer.writerow({
                        "source_cycle_1based": idx + 1,
                        "split": "test",
                        "nuisance_group": int(group[idx]),
                        "valve_class_index": int(y[idx]),
                        "valve_percent": valve,
                        "cooler_percent": cooler,
                        "pump_leakage": pump,
                        "accumulator_bar": accumulator,
                        "stable_flag": stable,
                        "channel": f"PS{channel + 1}",
                        "sample_index_100Hz_block_average": sample,
                        "pressure_value": format(float(value), ".9g"),
                    })
    print({"chosen_zero_based": chosen, "rows": len(chosen) * 6 * 1000})


if __name__ == "__main__":
    main()
