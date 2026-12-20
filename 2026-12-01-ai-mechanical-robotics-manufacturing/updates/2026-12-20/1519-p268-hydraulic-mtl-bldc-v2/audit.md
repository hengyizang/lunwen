# P268 / D166 cross-reference + D190 v2 update audit

Checked: 2026-12-20 (Asia/Shanghai).

## P268 — Composite Fault Diagnosis of Hydraulic Systems Based on Multi-Task Learning

- Authors: Da Zhang, Beili Li, Liwen Wang, Zhenhao Guo, Jingmin Mu.
- Sensors 2026, 26(23), 7715; first published 2026-12-06.
- DOI: 10.3390/s26237715. Article license: Creative Commons Attribution (CC BY).
- Publisher full text: https://www.mdpi.com/1424-8220/26/23/7715

### Actual AI experiment

A four-output hard-parameter-sharing multi-task model diagnoses plunger pump, cooler, throttle valve and accumulator states. The architecture combines multi-rate parallel 1D-CNN/GRU branches, four-head multi-head attention and IWAA hyperparameter optimization. Ten selected sensor signals are grouped into 100 Hz (4), 10 Hz (2) and 1 Hz (4) branches. Training uses Adam, batch size 80, 100 epochs and early stopping.

- 2,205 complete 60-second operating cycles.
- Main split: random 80/20 by complete cycle (1,764 train / 441 test).
- Baseline MTL average accuracy across four component tasks: 98.75%.
- IWAA-optimized model: five independent optimizer runs; Table 6 reports 99.55% pump, 99.77% cooler, 100.00% throttle valve and 99.09% accumulator, unweighted mean 99.60%.
- Separate combination-held-out evaluation excludes ten full component-state combinations from each 2-, 3- and 4-component fault group; only cycles belonging to the held-out combinations contribute to the reported metrics. Average fault decoupling accuracy is 98.36%; exact combination identification is 95.82%. “Unseen” means the complete combination is absent from training, not that every individual component severity state is unseen.

### Leakage and reporting cautions

The main split is by operating cycle, not by machine, recording session or acquisition day. All 2,205 cycles come from one hydraulic test rig and a finite set of predefined fault conditions. It does not establish transfer to a new rig or independently collected session. Random cycle splitting can place cycles from the same repeated experimental condition in both partitions.

The paper describes correlation-based sensor screening before the split but does not make fully clear whether every data-dependent screening choice was recomputed inside training folds. The held-out-combination test is more informative for unseen compound combinations, but component severity states may still occur in training in other combinations.

There is an internal reporting difference: the confusion-matrix prose gives accumulator accuracy as 98.87%, whereas Table 6 gives 99.09% for the IWAA result. Preserve the discrepancy. Also keep the baseline 98.75% separate from the IWAA-optimized five-run 99.60%.

### Dataset lineage

The source is the older ZeMA/UCI “Condition monitoring of hydraulic systems” dataset:
- Dataset citation year 2015; UCI donation date 2018-04-25.
- DOI 10.24432/C5CW21; UCI download 73.1 MB; CC BY 4.0.
- 2,205 cycles; 43,680 raw feature values per cycle; each cycle lasts 60 seconds.
- Raw sensor matrices are organized as cycle rows × within-cycle samples, with multiple sampling rates (100 Hz, 10 Hz and 1 Hz).
- Official UCI page: https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems
- This source was already registered as D166, including a separate 2026-10-31 CC BY 4.0 reproducibility bundle. No duplicate D ID is created.

### Reproducibility status

The article specifies architecture, selected channels, split ratio, optimizer settings, batch size and epochs, and reports five independent optimizer runs. No public training-code repository or frozen split manifest was identified in the article. Exact reproduction requires reconstructing preprocessing, multirate synchronization and random seeds.

## D190 — BLDC-LSEC v2 version update

The existing D190 entry already contains a grouped run-level encoder-speed baseline. This update records the separately released v2 dataset and does not attribute the v1 baseline to v2.

- v1: published 2026-12-01, 192 runs.
- v2: published 2026-12-07, DOI 10.17632/gphc6wy6p5.2.
- v2: 244 runs from 255 attempts, +52 runs over v1:
  - 49 uncoupled fixed-duty runs;
  - 135 generator-coupled fixed-duty runs;
  - 60 generator-coupled PI speed-control runs.
- Archive size 7.61 GB; license CC BY 4.0.
- Includes acquisition manifests, controller telemetry, independent quadrature-encoder measurements, timestamped Hall/inverter/synchronization/fault digital transitions, PI packet tables, data dictionary, per-file provenance and SHA-256 manifests.
- Reproduction code v2.0.0: https://doi.org/10.5281/zenodo.24847980; Python 3.11+; includes verify_release.py and analyze_release.py.
- Official v2: https://data.mendeley.com/datasets/gphc6wy6p5/2

One uncoupled repeat has digital coverage only to about 15.716 seconds after scheduled start; the run index flags it. Calibrated shaft torque and simultaneous high-bandwidth analog phase waveforms were outside the measurement design. This is a substantive dataset expansion, but this batch does not claim a new AI benchmark on v2. The prior grouped Ridge/ExtraTrees baseline remains a v1 result.

## Other candidates (not admitted to the main list)

- “Few-Shot fault diagnosis of hydraulic systems via relation–Mahalanobis ensemble metric learning”, IOP, published 2026-12-14, DOI 10.1088/1361-6501/aeca69. It uses the same UCI hydraulic source and a few-shot relation/Mahalanobis model, but the accessible publisher record does not expose numerical benchmark tables and the full text is paywalled in this session. Candidate only.
- “Towards Industrial Application: Differentiable Predictive Current Control for PMSM Drives”, arXiv:2611.36292, first posted 2026-11-26. It reports a real Danfoss PMSM platform, performance comparable to optimized MPC and 3.5 µs execution (79% below MPC), but no public raw experimental dataset was identified. Do not pair it with unrelated BLDC-LSEC data.
- “A Physics-Guided Lightweight Speed Estimator for Embedded Sensorless Control of Ultrasonic Motors”, Sensors, 2026-11-13, DOI 10.3390/s26227188. It reports 1.42 rpm RMSE, R² 0.9961 and STM32F767 deployment at about 160 µs, but the article states its data are not public because they are used in ongoing research. Candidate only.

## Data handling

No new raw data was downloaded, extracted, cleaned or redistributed in this batch. No local SHA-256 was calculated. The UCI hydraulic data and D190 v1 artifacts already exist in the repository history; no duplicate copy was created. The 7.61 GB BLDC-LSEC v2 archive was left at the official source.
