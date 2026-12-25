# IntelliMan piezoelectric tactile contact/slip benchmark audit

## Status
Candidate research increment; not assigned a P/D identifier pending split and count clarification. This record is based on the paper and its linked Zenodo dataset, not on repository history.

## Research
Razan Khalifeh, Mohamad Yaacoub, Christian Gianoglio, Maurizio Valle, Yahya Abbass, “Contact Events and Slip Onset Detection Based on a Piezoelectric Sensing System and Embedded Machine Learning,” IEEE Sensors Letters 10(8), Article 5504804 (2026), DOI: 10.1109/LSENS.2026.3714000.

- First online / early access: 2026-07-16 (bibliographic index); issue publication: 2026-08-01. Do not treat the August issue date as the first online date.
- Dataset release: Zenodo v1, published/created 2026-11-04, DOI 10.5281/zenodo.23949914.
- Dataset license: CC BY 4.0. Article full text license: CC BY-NC-ND 4.0; the article license does not override the separately stated dataset license.

## Physical setup and data
A flexible fingertip carries eight screen-printed P(VDF-TrFE) piezoelectric sensing units. Signals are sampled at 2 kHz. The sensorized fingertip is mounted on a three-axis Cartesian robot and contacts a rigid 3D-printed PLA object. A six-axis ATI force/torque sensor provides reference measurements. Slip is induced using a suspended 200 g weight and pulley.

The main experiment repeats the contact–slip–release sequence 300 times. Three event segments are extracted per trial, yielding 900 labelled event records: 300 contact-onset, 300 slip-onset and 300 contact-release. Each record is an 8-channel time series. The Zenodo record lists Dataset.zip at 307.6 MB; its metadata also displays an aggregate “Data volume” of 8.0 GB, so the package size and aggregate record statistic must not be conflated.

The texture robustness experiment uses woven fabric, leather and white paper, with 50 trials per texture. The paper says this gives 150 trials per event in prose, but its displayed dataset definition enumerates only 300 texture samples total. This is internally inconsistent: 3 textures × 50 trials × 3 event segments would imply 450 event records if each trial yields all three events. Do not silently resolve this discrepancy; inspect the archive and ask authors if necessary.

## AI experiment
Two embedded classifiers are compared:
- 1D-CNN on raw 8-channel tactile windows.
- MLP on frequency features (mean frequency, median frequency, spectral entropy per sensor; 24 features).

Window sizes are 16, 32, 48, 64 and 80 samples, corresponding to 8, 16, 24, 32 and 40 ms at 2 kHz. Keras; Adam learning rate 1e-2; batch size 32; up to 1,000 epochs; early stopping on validation loss (patience 5); grid search over CNN filters/kernel and MLP depth/width.

On the main dataset, the 1D-CNN at 48 samples (24 ms) reports 95.5% accuracy and 41 ms end-to-end latency. The MLP reaches 88.64% at 80 samples, with 41.97 ms EEL. On the texture dataset, the CNN reports 97.52% at 48 samples and 41.29 ms EEL. Embedded deployment used an Arm Cortex-M4F with STM32CubeIDE; the selected CNN is reported to require 14 kB RAM and 15 kB Flash.

## Split and leakage audit
The paper states a 70/15/15 train/validation/test split after window segmentation but does not specify whether splitting is grouped by original physical trial. Since three event records come from the same sequence and multiple windows are derived from each event, random window-level splitting could put highly related windows or events from one trial into different partitions. Treat the reported accuracy as provisional until an episode/trial-disjoint split is verified. The texture experiment is a robustness check, but the paper does not clearly establish whether entire textures were held out from training or whether the split was random within each texture. It is not evidence of unseen-material generalization without a texture-held-out protocol.

Other limitations: one rigid PLA object, one constrained slip direction, a single suspended-weight slip mechanism, and no test across object geometries or slip directions. No code repository, fixed split manifest, seed, or model weights were identified in the linked publication record.

## Reproducibility recommendation
1. Download the official Zenodo v1 archive and record its exact byte count and SHA-256 locally before extraction.
2. Map every segment/window back to its parent physical trial.
3. Split by trial ID (and, separately, by texture) before window generation; fit scalers and feature selection on training only.
4. Report macro-F1, per-class recall, confusion matrix, latency distribution and resource use, not accuracy alone.
5. Run leave-one-texture-out and leave-one-object/geometry-out tests; current data may not support the latter.
6. Resolve the 300-versus-450 texture-record discrepancy against the actual archive.

## Redistribution
The Zenodo record declares CC BY 4.0. No files were downloaded, extracted, cleaned, or redistributed in this audit; no local SHA-256 is claimed. The official archive remains the authoritative access point.
