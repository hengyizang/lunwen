"""Demonstrate leakage-free recording-grouped dataset loading."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from sklearn.model_selection import GroupShuffleSplit


def main() -> None:
    """Create one deterministic split and assert zero recording overlap."""
    root = Path(__file__).resolve().parent.parent
    data = pd.read_csv(root / "data" / "analysis" / "motors_dudu_bldc_1_5.csv")
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=20260312)
    train_index, test_index = next(
        splitter.split(data, data["Class"], groups=data["recording_id"])
    )
    train_groups = set(data.iloc[train_index]["recording_id"])
    test_groups = set(data.iloc[test_index]["recording_id"])
    if train_groups & test_groups:
        raise RuntimeError("Recording leakage detected.")
    print(
        f"Loaded {len(data)} rows; train recordings={len(train_groups)}, "
        f"test recordings={len(test_groups)}, overlap=0."
    )


if __name__ == "__main__":
    main()

