#!/usr/bin/env python3
"""Run-level, condition-grouped speed calibration for the At_Load BLDC-LSEC runs."""
from pathlib import Path
import json

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "representative"
OUT = ROOT / "baseline"
OUT.mkdir(exist_ok=True)

idx = pd.read_csv(SRC / "run_index.csv")
met = pd.read_csv(SRC / "run_metrics.csv")
df = idx.merge(met, on="run_id", suffixes=("_index", "_metrics"))
df = df[df["campaign_index"].eq("At_Load")].copy()
df["load_A"] = (df["load_condition"].str.extract(r"(?:cc_)?([0-9.]+)A", expand=False)
                .fillna("0").astype(float))
df["condition_group"] = df["condition"]

num = ["command", "nominal_vdc_V_metrics", "load_A", "feedback_middle_rpm", "duty_middle_counts"]
cat = []
X = df[num]
y = df["encoder_middle_rpm"].to_numpy()
groups = df["condition_group"].to_numpy()

prep = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), num),
])
models = {
    "ridge": make_pipeline(prep, Ridge(alpha=1.0)),
    "extra_trees": make_pipeline(prep, ExtraTreesRegressor(
        n_estimators=500, min_samples_leaf=2, random_state=42, n_jobs=-1
    )),
}

pred_rows = []
gkf = GroupKFold(n_splits=5)
for fold, (tr, te) in enumerate(gkf.split(X, y, groups), 1):
    for name, model in models.items():
        model.fit(X.iloc[tr], y[tr])
        pred = model.predict(X.iloc[te])
        for pos, p in zip(te, pred):
            pred_rows.append({"run_id": df.iloc[pos]["run_id"], "condition_group": groups[pos],
                              "fold": fold, "model": name, "y_true_rpm": y[pos], "y_pred_rpm": p})
    for pos in te:
        pred_rows.append({"run_id": df.iloc[pos]["run_id"], "condition_group": groups[pos],
                          "fold": fold, "model": "identity_feedback", "y_true_rpm": y[pos],
                          "y_pred_rpm": df.iloc[pos]["feedback_middle_rpm"]})

pred = pd.DataFrame(pred_rows)
pred.to_csv(OUT / "oof_predictions.csv", index=False, float_format="%.9g")
metrics = []
for name, part in pred.groupby("model", sort=True):
    yt, yp = part.y_true_rpm, part.y_pred_rpm
    metrics.append({"model": name, "n_runs": len(part), "n_condition_groups": part.condition_group.nunique(),
                    "mae_rpm": mean_absolute_error(yt, yp),
                    "rmse_rpm": mean_squared_error(yt, yp) ** 0.5,
                    "r2": r2_score(yt, yp)})
pd.DataFrame(metrics).to_csv(OUT / "metrics.csv", index=False, float_format="%.9g")
contract = {
    "task": "estimate independent encoder middle-window RPM from controller-side run summaries",
    "cohort": "91 At_Load hardware runs",
    "experimental_unit": "run",
    "group": "condition (all repeats of a condition stay in one fold)",
    "split": "deterministic 5-fold GroupKFold, row order from official run_index.csv",
    "features": num + cat,
    "target": "encoder_middle_rpm",
    "seed": 42,
    "leakage_notes": [
        "No run_id, source path, repeat number, date, or encoder target enters the model.",
        "feedback_middle_rpm is an intended controller-side sensorless estimate and is also reported as an identity baseline.",
        "Neighbouring command/load conditions occur across folds, so this tests interpolation to unseen condition groups, not new hardware or campaigns.",
        "Multiple runs come from one apparatus and are not independent motors."
    ]
}
(OUT / "split_contract.json").write_text(json.dumps(contract, indent=2), encoding="utf-8")
print(pd.DataFrame(metrics).to_string(index=False))
