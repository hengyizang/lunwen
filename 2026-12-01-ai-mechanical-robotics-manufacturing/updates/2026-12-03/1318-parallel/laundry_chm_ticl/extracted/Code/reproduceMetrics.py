"""Recalculate the temporal test metrics in section 3.3 of the manuscript."""
from pathlib import Path

import numpy as np
import pandas as pd

root = Path(__file__).resolve().parents[1]
cases = pd.read_parquet(root / "Data" / "cases.parquet", columns=["case_id", "split"])
print("Simulated cases by temporal partition")
print(cases.groupby("split").size().to_string())
pred = pd.read_parquet(root / "Tables" / "S4" / "temporal-predictions.parquet")
test = pred.loc[pred["evaluation"].eq("test_2024_2025")]
rows = []
for model, group in test.groupby("model"):
    y = group["Q24_kg"].to_numpy()
    error = group["prediction_kg"].to_numpy() - y
    rows.append((model, len(y), np.mean(abs(error)), np.sqrt(np.mean(error**2)),
                 1 - np.sum(error**2) / np.sum((y - y.mean())**2)))
results = pd.DataFrame(rows, columns=["Model", "Cases", "MAE (kg)", "RMSE (kg)", "R squared"]).set_index("Model")
print("\nTemporal test performance in 2024–2025")
print(results.round(3).to_string())
mae = results["MAE (kg)"]
print(f"\nTabICLv2 reduction in MAE relative to full-training LightGBM: {100*(1-mae['TabICLv2']/mae['LightGBM_full']):.2f}%")
