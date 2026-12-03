# Retrospective confidence/precision–recall analysis

The June 1 saved study generated low-confidence predictions on the curated
797-image validation split, then matched boxes greedily in confidence order
one-to-one at IoU ≥0.5. Archived records are consistent with the reported
prediction cutoff 0.01; the exact inference CLI/runtime settings were not saved.
The current analysis script's prediction-cutoff default differs, so specify
historical parameters explicitly if rerunning with reconstructed images.

The unchanged threshold CSV contains 95 cutoffs per model/source, including
0.01–0.95, for all five sizes. Pooled-validation operating points:

| Model | Max-F2 cutoff (P, R) | Max-F1 cutoff (P, R) | First P ≥ 0.90 cutoff (R) |
|---|---|---|---|
| YOLO26n | 0.20 (0.710, 0.767) | 0.30 (0.802, 0.716) | 0.51 (0.582) |
| YOLO26s | 0.22 (0.737, 0.820) | 0.32 (0.826, 0.774) | 0.49 (0.680) |
| YOLO26m | 0.23 (0.771, 0.813) | 0.33 (0.839, 0.778) | 0.47 (0.713) |
| YOLO26l | 0.16 (0.758, 0.836) | 0.32 (0.859, 0.786) | 0.43 (0.738) |
| YOLO26x | 0.16 (0.719, 0.830) | 0.32 (0.845, 0.761) | 0.46 (0.696) |

YOLO26l reaches the highest F2 (0.819) and F1 (0.821) of the five. These
diagnostic cutoffs are retrospective; the live architecture separately uses
confidence 0.60 for initialization/position updates (YOLO26l: P≈0.953,
R≈0.646 here) and 0.30 for existing track maintenance, plus temporal
persistence. Live settings were tuned during searches based on experience, not
a measured field false-candidate-rate study.

`matched_predictions.csv`, `threshold_sweep.csv` and `operating_points.csv`
are exact retained inputs. The paper plot draws every cutoff with at least one
prediction (92–95 of 95 per model) and excludes zero-prediction cutoffs, whose
conventional precision=1 is not measured precision; its generator re-derives
the marked points and checks them against `operating_points.csv`. Axes are
cropped to recall 0.45–0.90 and precision 0.62–1.0, the region containing every
marked point. It uses no smoothing or fabricated endpoints. This custom
frame-level P/R curve is not the Ultralytics AP curve, and does not characterize
operator map alerts or temporal track acceptance.
