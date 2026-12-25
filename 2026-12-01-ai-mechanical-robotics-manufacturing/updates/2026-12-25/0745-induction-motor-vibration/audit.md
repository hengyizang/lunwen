# Candidate audit — synchronized induction-motor vibration dataset

**Audit date:** 2026-12-25 (Asia/Shanghai)  
**Status:** Candidate only; do not assign a permanent P/D identifier yet.  
**Area:** AI × mechatronics / rotating machinery condition monitoring.

## Primary research record

Tuan M. Le et al., “Synchronized Vibration Data Collection for Fault Diagnosis of Induction Motors under Varying Rotating Speeds and Loading Conditions,” *Scientific Data* 13, Article 1922 (published 2026-09-14). DOI: https://doi.org/10.1038/s41597-026-08143-w.

This is a 2026 paper and a newly reported laboratory dataset, not a claim that the underlying induction-motor fault topic is new.

## Dataset and acquisition

- Dataset DOI: https://doi.org/10.6084/m9.figshare.31746343
- Repository: Figshare, record 31746343; the exact file-level version identifier and data-specific reuse licence still require direct metadata confirmation.
- 60 CSV files, 1.72 GB reported by the paper.
- 0.8 kW / 1 HP three-phase induction motor; Siemens S7-1500 PLC, INVT GD20 VFD, Teensy 4.1 acquisition.
- Two ADXL355 triaxial accelerometers at bearing housing and motor frame; six synchronized vibration channels at 4 kHz.
- Each file is approximately 10 seconds / 38,000–39,900 samples.
- Conditions: five drive frequencies (10, 20, 30, 40, 50 Hz), two load states (5 kg and no-load), six physical states (normal, looseness, horizontal misalignment 3/5 mm, vertical misalignment 3/5 mm). The paper combines load × six states into 12 classification labels; speed is represented across files.

## Actual AI experiments reported

Feature-based classifiers on 12 combined fault-load classes:
- Random Forest: 99.79% accuracy; reported ROC-AUC 99.99%.
- XGBoost: 96.73% accuracy; ROC-AUC 99.91%.
- MLP: 92.96% accuracy; ROC-AUC 99.71%.

Raw multichannel signal models:
- ResNet: 96.32% accuracy.
- DenseNet: 95.54%.
- CNN: 93.66%.

Feature pipeline includes time-domain and FFT-window descriptors, cross-axis / cross-sensor summaries and pairwise sensor differences. The paper describes 100-sample rolling windows. The paper says an 80:20 stratified split (random_state=42) was applied after combining the samples.

## Critical evaluation and leakage risk

The headline scores must not be interpreted as cross-speed or cross-session generalization:
1. The split is stratified at the sample/window level, not grouped by the original 60 acquisition files, motor run, speed or load.
2. Adjacent windows from the same 10-second acquisition can therefore enter both train and test. If the rolling windows overlap, near-duplicate signal segments can cross the split.
3. The 12 labels encode load state as well as fault state, so a model can exploit load signatures rather than learn fault-invariant representations.
4. The 0.8 kW controlled laboratory rig does not establish transfer to industrial motors or field noise.
5. No independent motor, acquisition day or hardware-held-out evaluation is reported.

Recommended re-evaluation: group by original CSV/acquisition run; hold out complete speed bands and then load × speed combinations; fit all normalization/outlier rules on training data only; report per-fault macro-F1, balanced accuracy, calibration and false-alarm rates. Use the second sensor location as a sensor-transfer test, not a random channel split.

## Licence and reproducibility gate

The article is open access and the raw dataset is linked from the article to Figshare. However, the data-specific Figshare licence and exact version metadata were not independently retrievable in this audit. Do not mirror or redistribute any raw files until the Figshare record confirms an explicit reusable licence. The paper describes the data files and model families, but reports no dedicated custom processing-code release; thus full pipeline reproduction may require reimplementation from the methods and hyperparameter tables.

## Decision

**Candidate / hold for licence and split-level verification.** It meets the minimum “actual AI experiment + accessible raw data” screen, but does not yet qualify for the permanent main-list or data redistribution because the data-specific licence is not verified and the published random window split creates a serious leakage/generalization concern.

No raw data downloaded, transformed, mirrored, or checksummed in this delivery. No SHA-256 is claimed.
