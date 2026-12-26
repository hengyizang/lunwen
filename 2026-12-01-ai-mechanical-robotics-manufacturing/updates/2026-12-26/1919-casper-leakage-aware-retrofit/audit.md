# Candidate audit — Leakage-Aware Retrofit Monitoring for Collaborative Robot Anomaly Detection

Audit date: 2026-12-26 (Asia/Shanghai)
Track: AI × mechatronics / industrial robotics condition monitoring
Status: candidate only; no P/D identifier assigned.

## New paper (do not confuse with dataset date)
Aggogeri, F.; Miatliuk, K.; Pellegrini, N. “Leakage-Aware Retrofit Monitoring for Collaborative Robot Anomaly Detection.” *Sensors* 26(21), 6746. Published 2026-10-25. DOI: 10.3390/s26216746. Publisher article is CC BY (article licence does not automatically license the underlying CASPER files).

## Existing source dataset
CASPER / Industrial Robotic Arm—IMU Data (CASPER 1 & 2), an older public dataset associated with the 2023/2024 CASPER work, not a dataset first released in October 2026.
- Platform: Universal Robots UR3e, external Arduino Nicla Sense ME.
- External IMU: 9 axes (AccX/Y/Z, GyroX/Y/Z, MagX/Y/Z).
- Publisher paper reports 1,751,682 valid raw observations; aligned analysis record 1,728,006 samples after removing 897 initial idle samples and applying the published 11,059-sample correction/truncation.
- Nominal sensor rate 20 Hz; effective cadence not exactly constant.
- Original record: Kaggle “Industrial Robotic Arm - IMU Data (CASPER 1 & 2)”: https://www.kaggle.com/datasets/hkayan/industrial-robotic-arm-imu-data-casper-1-and-2
- Source dataset version/date and a machine-readable dataset-specific redistribution licence were not verified in this audit. Do not mirror until checked. Dataset is publicly accessible through Kaggle; account/access conditions may apply.

## Actual AI experiment
Primary model: Random Forest, 100 trees, max depth 8, Gini, balanced class weights, random_state 42. Input: 31 gyroscope-only features per non-overlapping 200-sample window (~10 s nominally). Same-split comparators: XGBoost, fixed 1D-CNN, nominal-trained autoencoder. Sensor-channel ablations include acceleration, gyroscope, magnetometer and combinations.

Chronological complete-event split:
- Train E1–E4: 6,676 windows.
- Validation E5–E6: 768 windows.
- Untouched test E7–E8: 768 core windows (384 nominal + 384 anomalous).
- 200 samples/window, stride 200; ±120 s transition guard; standardization, channel selection, threshold and persistence chosen without E7–E8.
- Important independent test unit is only TWO complete anomaly episodes from ONE UR3e/acquisition domain, not 768 independent samples.

Reported final test:
- Raw RF: TN 153, FP 231, FN 0, TP 384; accuracy 0.6992, MCC 0.4988.
- Validation-selected 5-of-5 temporal persistence: TN 382, FP 2, FN 8, TP 376; accuracy 0.9870, precision 0.9947, recall 0.9792, F1 0.9869, MCC 0.9741; ~40 s confirmation after first eligible positive window.
- 11-of-11: MCC 0.9492, zero FP, 20 FN, ~100 s confirmation.
- 21-of-21: MCC 0.9007, zero FP, 40 FN, ~200 s confirmation.
- Same-protocol XGBoost after 5-of-5: MCC 0.9767; fixed 1D-CNN and nominal autoencoder produce no persistent final-test event.

## Leakage and validity audit
Strengths:
1. Complete anomaly episodes are held out chronologically, rather than randomly splitting overlapping windows.
2. Windows are generated after the split; stride equals window length.
3. Scaling is fit on training only; channel selection, threshold and persistence are selected on validation only.
4. Raw classifier scores are reported separately from temporal post-processing.
5. Rolling-origin checks expose heterogeneity: E4 detected, E5 missed, E6 weak/late.

Critical limitations:
1. The high post-persistence MCC is not classifier-only performance; persistence changes MCC from 0.4988 to 0.9741.
2. Final test contains only two independent anomaly episodes from one robot and one acquisition domain. Authors explicitly limit claims to later-event recognition within that same domain.
3. The alarm reset policy is annotation-aware/retrospective; continuous label-independent online alarming is not established.
4. Sensor and robot controller logs are separately acquired; alignment correction and transition uncertainty remain. Guard bands reduce but do not eliminate label uncertainty.
5. Challenge recordings (impact, platform impact, added mass, magnetic disturbance, earthquake-like vibration) are qualitative stressors, not a calibrated OOD benchmark.
6. No cross-robot, cross-workcell or component-fault generalization is demonstrated.

## Reproducibility and licensing
The article gives substantial model and protocol detail (RF/XGBoost/CNN/autoencoder settings, window size, split, guards, thresholds, persistence, software versions). The analysis-generated per-window manifest and raw RF probabilities are stated to be available from the corresponding author upon request; an openly downloadable code archive was not verified. CASPER raw data are publicly linked at Kaggle, but the exact dataset version and dataset-specific licence were not verified here. Article CC BY does not extend automatically to third-party dataset content.

## Decision
Retain as a high-value candidate/methodology audit, not a formal main-list P/D entry yet. Before promotion: verify CASPER's source licence and immutable version, obtain the per-window manifest or independent reproduction, and seek additional robots / independently collected anomaly episodes. No raw data copied or redistributed; no checksum claimed; no core index changed.
