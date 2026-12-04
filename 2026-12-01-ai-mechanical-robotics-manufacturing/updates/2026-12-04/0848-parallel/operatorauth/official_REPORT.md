# Biometric Behavioural Study evaluations: results

Generated 2026-10-04T07:09:47Z by `playbooks/master.ipynb` from the block folders under `runs/`. Dump sha256 `9e59436222b49c1746090425fcc477305366c6fe5b252927d390fa9f5fda03ed`, 320 recordings, 8 operators. 255 primary, ablation and sweep blocks over 15 algorithms and 4 input groups.

## Headline (Train D1-D2, freeze threshold on D3, report on D4-D5, 2000 ms windows)

### Best macro EER per input group (Lane B)

| preset | algo | eer_macro | ci_low | ci_high | eer | eer_median | eer_worst_user |
|---|---|---|---|---|---|---|---|
| both | lof | 0.4063 | 0.3291 | 0.4846 | 0.4415 | 0.4155 | 0.5772 |
| actuator | lof | 0.4080 | 0.3292 | 0.4849 | 0.4399 | 0.4273 | 0.5683 |
| controller | lof | 0.4685 | 0.4481 | 0.4882 | 0.4711 | 0.4788 | 0.5117 |

### Best top-1 per input group (Lane A)

| preset | algo | top1_accuracy | balanced_accuracy | macro_f1 |
|---|---|---|---|---|
| both | random_forest | 0.4016 | 0.4049 | 0.3699 |
| actuator | random_forest | 0.3856 | 0.3875 | 0.3573 |
| controller | hist_gbdt | 0.2958 | 0.2895 | 0.2901 |

### Median macro EER per protocol and input group (Lane B)

| protocol | actuator | actuator_dynamic | both | controller |
|---|---|---|---|---|
| d1d2_val_d3_test_d4d5 | 0.4374 | 0.4576 | 0.4392 | 0.4918 |
| d1d3_val_d4_test_d5 | 0.4113 |  | 0.4133 | 0.4922 |
| d1d4_cv_test_d5 | 0.3987 |  | 0.4021 | 0.4909 |

### Validation-preselected primary configuration

`gaussian_template__actuator__trainD1-D2_valD3_testD4-D5`: selected on the validation day (macro EER 0.4122), holdout macro EER 0.4455 [0.3485, 0.5464], decision-level FAR 0.3521 and FRR 0.5890; best-of-N on the holdout would read 0.4063 (optimism +3.9 pp).

### Recording-level inference for the identification claim

`random_forest__both__d1d2_val_d3_test_d4d5`: top-1 0.4016 (3.2 x chance), recording-clustered 95 % CI [0.3205, 0.4834] over 128 recordings, permutation p = 0.0005 (0 of 2000 at or above).

## Block counts per algorithm

| algorithm | A | A0 | B1 | B2 | B3 | B4 | C | ablation | control | drift | falsification | primary | representation | split | sweep | within_day | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| association_rules_v2 | 4 | 1 | 2 | 6 | 6 | 2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 27 |
| falsification | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 9 |
| gaussian_mahalanobis_shared | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 10 |
| gaussian_oas_shared | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 10 |
| gaussian_template | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 25 | 0 | 9 | 4 | 0 | 21 | 8 | 74 |
| gmm_ubm | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 10 |
| hist_gbdt | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 21 | 0 | 31 |
| hst | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 25 | 0 | 9 | 4 | 0 | 0 | 8 | 53 |
| isolation_forest | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 25 | 0 | 9 | 4 | 0 | 0 | 8 | 53 |
| knn | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 10 |
| lof | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 25 | 0 | 9 | 4 | 3 | 21 | 8 | 77 |
| logreg | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 10 |
| minirocket_multiclass | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 10 |
| ocsvm | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 25 | 0 | 9 | 4 | 3 | 21 | 8 | 77 |
| prototypical_embedding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 10 |
| random_forest | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 9 | 0 | 0 | 21 | 0 | 31 |
| sgd_ocsvm | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 25 | 0 | 9 | 4 | 0 | 0 | 8 | 53 |

## Files written by this run

- `playbooks/results/aggregated_results.json`
- `playbooks/results/tables/runs.csv`
- `playbooks/results/exports/statistical_hardening.json`
- `playbooks/results/exports/decision_length_summary.json`
- `playbooks/results/exports/cohort_telemetry_stats.json`
- `playbooks/results/exports/supplementary/within_day_decomposition.json`
- `playbooks/results/exports/supplementary/representation_test.json`
- `playbooks/results/exports/supplementary/real_controls.json`
- `playbooks/results/exports/supplementary/supplementary_splits.json`
- `playbooks/results/exports/supplementary/drift.json`
- `playbooks/results/exports/supplementary/task_restriction.json`
- `playbooks/results/exports/supplementary/three_cell_falsification.json`
- `results/figures/study2_lane_a_models.png`
- `results/figures/study2_lane_a_models.pdf`
- `results/figures/study2_lane_a_models.svg`
- `results/figures/study2_lane_a_groups.png`
- `results/figures/study2_lane_a_groups.pdf`
- `results/figures/study2_lane_a_groups.svg`
- `results/figures/study2_lane_b_eer.png`
- `results/figures/study2_lane_b_eer.pdf`
- `results/figures/study2_lane_b_eer.svg`
- `results/figures/study2_lane_b_rates.png`
- `results/figures/study2_lane_b_rates.pdf`
- `results/figures/study2_lane_b_rates.svg`
- `results/figures/study2_lane_b_scores.png`
- `results/figures/study2_lane_b_scores.pdf`
- `results/figures/study2_lane_b_scores.svg`
- `results/figures/study2_identification_bar.png`
- `results/figures/study2_identification_bar.pdf`
- `results/figures/study2_identification_bar.svg`
- `results/figures/study2_far_frr_scatter.png`
- `results/figures/study2_far_frr_scatter.pdf`
- `results/figures/study2_far_frr_scatter.svg`
- `results/figures/study2_window_sweep.png`
- `results/figures/study2_window_sweep.pdf`
- `results/figures/study2_window_sweep.svg`
- `results/figures/study2_shift_cost.png`
- `results/figures/study2_shift_cost.pdf`
- `results/figures/study2_shift_cost.svg`
- `results/figures/study2_drift_distance.png`
- `results/figures/study2_drift_distance.pdf`
- `results/figures/study2_drift_distance.svg`
- `results/figures/study2_representation_test.png`
- `results/figures/study2_representation_test.pdf`
- `results/figures/study2_representation_test.svg`
- `results/figures/study2_falsification.png`
- `results/figures/study2_falsification.pdf`
- `results/figures/study2_falsification.svg`

## Summaries skipped for lack of blocks

- none
