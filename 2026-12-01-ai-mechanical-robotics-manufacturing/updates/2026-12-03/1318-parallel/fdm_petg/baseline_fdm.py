#!/usr/bin/env python3
"""Fresh fixed point-prediction baseline with leakage-safe grouped CV.

This smoke test is deliberately much simpler than the paper's probabilistic
models.  Hyperparameters are fixed before evaluation and every Exp group is
held out intact, so no same-condition replicate enters training.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw" / "Raw-Data-Set.xlsx"


def evaluate(data: pd.DataFrame, include_fl: bool) -> dict:
    features = [
        "OR", "SP", "IP", "NT", "LH", "LW", "WL", "SL", "ID", "VW", "VI", "VS"
    ]
    if include_fl:
        features.append("FL")
    categorical = ["OR", "SP", "IP"]
    numeric = [c for c in features if c not in categorical]
    x = data[features]
    y = data["UTS"].to_numpy(dtype=float)
    groups = data["Exp"].to_numpy()
    pred = np.full(len(data), np.nan)
    logo = LeaveOneGroupOut()
    for fold, (train, test) in enumerate(logo.split(x, y, groups=groups)):
        pre = ColumnTransformer(
            [("categorical", OneHotEncoder(handle_unknown="ignore"), categorical)],
            remainder="passthrough",
        )
        model = RandomForestRegressor(
            n_estimators=200,
            min_samples_leaf=2,
            max_features=0.8,
            random_state=20261203 + fold,
            n_jobs=-1,
        )
        pipeline = make_pipeline(pre, model)
        pipeline.fit(x.iloc[train], y[train])
        pred[test] = pipeline.predict(x.iloc[test])
    if np.isnan(pred).any():
        raise RuntimeError("missing OOF prediction")

    def metrics(mask: np.ndarray) -> dict:
        return {
            "n_rows": int(mask.sum()),
            "n_Exp_groups": int(data.loc[mask, "Exp"].nunique()),
            "RMSE_MPa": float(mean_squared_error(y[mask], pred[mask]) ** 0.5),
            "MAE_MPa": float(mean_absolute_error(y[mask], pred[mask])),
            "R2": float(r2_score(y[mask], pred[mask])),
        }

    return {
        "include_FL": include_fl,
        "overall": metrics(np.ones(len(data), dtype=bool)),
        "by_orientation": {
            orientation: metrics(data["OR"].eq(orientation).to_numpy())
            for orientation in sorted(data["OR"].unique())
        },
    }


def main() -> None:
    data = pd.read_excel(RAW, sheet_name="Sheet1")
    result = {
        "status": "fresh independent grouped smoke-test baseline",
        "model": "fixed RandomForestRegressor; no hyperparameter tuning",
        "outer_split": "LeaveOneGroupOut by Exp (111 folds); all 3 same-plate replicates held out together",
        "evaluation_unit": "333 specimen rows; pooled OOF metrics",
        "with_FL": evaluate(data, include_fl=True),
        "without_FL": evaluate(data, include_fl=False),
        "caution": (
            "This is a point-prediction loading check, not a reproduction of the paper's "
            "probabilistic intervals or model-selection procedure."
        ),
    }
    (ROOT / "independent_baseline.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
