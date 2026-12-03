# Major-revision analysis code, data, and results

All code here operates on the real NASA C-MAPSS FD001 dataset (files in `data/`). No synthetic data is used anywhere in this folder.

## Contents

```
data/
  train_FD001.txt        raw training trajectories (NASA C-MAPSS FD001)
  test_FD001.txt         raw test trajectories (NASA C-MAPSS FD001)
  RUL_FD001.txt          ground-truth remaining-useful-life labels for the test trajectories
pipeline.py               LSTM RUL-prediction model: loads data, builds sliding windows,
                           trains a 5-seed ensemble, evaluates on the test split
post_analysis.py          All major-revision statistical analyses (see below)
results/
  rul_predictions.npz      ensemble RUL predictions (rul_true, rul_pred_mean, rul_pred_std,
                            all_preds per seed, n_params) produced by pipeline.py
  post_analysis_results.json  full numeric output of post_analysis.py
  train.log                 console log of the pipeline.py run
  post_analysis.log          console log of the post_analysis.py run
```

## `pipeline.py`

Trains the stacked LSTM architecture described in the manuscript — LSTM(128) → Dropout(0.20) → LSTM(64) → Dropout(0.20) → Dense(32, ReLU, L2=1e-4) → Dense(1, linear) — with Huber loss (δ=1.0), Adam (lr=1e-3), on 5 fixed seeds {42, 7, 123, 2024, 99}, using a 30-cycle sliding window and piecewise RUL capping at 125 cycles. Produces per-seed and ensemble-mean RMSE/R² on the FD001 test split.

## `post_analysis.py`

Computes, using the real ensemble predictions from `pipeline.py` and the TOPSIS scheduling criteria defined in the manuscript:

| Analysis | Addresses reviewer comment |
|---|---|
| Spearman/Pearson correlation matrix across the 5 TOPSIS criteria (C1–C5) | Comment 3 (criteria independence) |
| 4-criteria ablation (C2 dropped, weight redistributed) vs. baseline ranking | Comment 3 (criteria independence / redundancy) |
| Extended sensitivity sweep: β-calibration percentile, RUL failure-threshold, Critical-tier cutoff | Comment 2 (impact of weights/assumptions on ranking) |
| Gaussian sensor-noise robustness experiment (σ = 0 to 0.20, no retraining) | Comment 4 (robustness indicators) |
| Measured training/inference/TOPSIS computational cost (CPU, no GPU) | Comment 5 (computational requirements) |

All numeric results quoted in the revised manuscript and in the response-to-reviewers letter for these five analyses come directly from `results/post_analysis_results.json`, produced by this script.

## Environment

See `../requirements.txt` for the Python package versions used. Training was performed on CPU; no GPU is required to reproduce these results (expect ~40–60 minutes for `pipeline.py` and ~10–15 minutes for `post_analysis.py`, most of which is the single additional model retrained for the noise-robustness experiment).
