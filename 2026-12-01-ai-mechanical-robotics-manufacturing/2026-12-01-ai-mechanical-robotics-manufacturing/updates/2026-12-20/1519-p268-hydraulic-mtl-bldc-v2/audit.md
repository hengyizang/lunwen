# P268 / D166 cross-reference + D190 v2 update audit

Checked: 2026-12-20 (Asia/Shanghai)  
Scope: AI × mechatronics — hydraulic multi-component diagnosis and BLDC sensorless dataset version lineage.

## P268 — Composite Fault Diagnosis of Hydraulic Systems Based on Multi-Task Learning

- Authors: Da Zhang, Beili Li, Liwen Wang, Zhenhao Guo, Jingmin Mu.
- Journal: Sensors 2026, 26(23), 7715.
- First online publication: 2026-12-06.
- DOI: 10.3390/s26237715.
- Publisher article license: Creative Commons Attribution (CC BY).
- Full text: https://www.mdpi.com/1424-8220/26/23/7715

### Actual AI experiments

The paper evaluates a four-output hard-parameter-sharing multi-task model for plunger pump, cooler, throttle valve and accumulator diagnosis. Its feature pipeline uses multi-rate parallel 1D-CNN/GRU branches, four-head multi-head attention, and IWAA hyperparameter optimization. Ten selected sensor signals are split into 100 Hz (4), 10 Hz (2) and 1 Hz (4) branches. Adam, batch size 80, 100 epochs and early stopping are reported.

- 2,205 complete 60-second operating cycles.
- Random cycle-level split: 80% train / 20% test (1,764 / 441 cycles).
- Baseline MTL model: average component accuracy 98.75%.
- IWAA-optimized model: five independent optimization runs; Table 6 reports mean task accuracies 99.55% pump, 99.77% cooler, 100.00% throttle valve, 99.09% accumulator, unweighted mean 99.60%.
- Separate combination-held-out evaluation: ten full component-state combinations from each 2-, 3- and 4-component fault group are excluded from training; only those held-out combinations contribute to reported metrics. Overall fault decoupling accuracy 98.36%; exact combination identification 95.82%. The paper defines “unseen” as a complete component-state combination not present in training, not unseen component states.

### Evaluation cautions and internal reporting differences

The primary 80/20 split is by complete operating cycle, not by machine, recording session or acquisition day. All 2,205 cycles originate from one hydraulic test rig and a finite set of preconfigured fault conditions. It therefore does not establish transfer to a new rig, new machine, or independently collected session. The random split can put cycles from the same repeated experimental condition in both partitions.

The authors' correlation-based sensor screening is described before the train/test split; the article does not make clear whether every data-dependent sensor-selection decision was recomputed inside training folds. The combination-held-out test is more informative for unseen compound combinations, but the individual component severity states may already be represented in training.

There is a small internal reporting discrepancy: the prose around the confusion matrices gives accumulator accuracy as 98.87%, whereas Table 6 reports 99.09% for the IWAA result. Preserve the table/prose distinction rather than silently reconciling it. The 98.75% baseline MTL result and 99.60% IWAA-optimized five-run result are different stages and must not be conflated.

### Dataset lineage

The raw source is the older ZeMA/UCI “Condition monitoring of hydraulic systems” dataset:
- Original dataset citation year: 2015; UCI donation date: 2018-04-25.
- UCI dataset DOI: 10.24432/C5CW21.
- 2,205 cycles, 43,680 raw feature values per cycle, 60 seconds per cycle.
- UCI download size: 73.1 MB.
- UCI license: CC BY 4.0.
- Raw matrices are cycle rows × time samples; channel rates include 100 Hz, 10 Hz and 1 Hz.
- Official source: https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems
- The same source was previously registered as D166 with a separate 2026-10-31 CC BY 4.0 reproducibility bundle. No new dataset ID is assigned here.

### Reproducibility status

The paper specifies the architecture, split ratio, selected sensor channels, optimizer population/iteration settings, batch size and epoch count, and reports five independent optimizer runs. It does not provide a public code repository or frozen split manifest in the article. The original raw data is downloadable and permissively licensed, but exact reproduction still requires reconstructing preprocessing, synchronization and random seeds from the paper.

## D190 — BLDC-LSEC version update

The existing D190 v1 entry already includes a grouped run-level encoder-speed baseline. This update records the separately released v2 dataset and does not retroactively attribute the v1 baseline results to v2.

- v1: 2026-12-01, 192 runs.
- v2: published 2026-12-07, DOI 10.17632/gphc6wy6p5.2.
- v2 includes 244 runs from 255 attempts, adding 52 runs relative to v1:
  - 49 uncoupled fixed-duty runs;
  - 135 generator-coupled fixed-duty runs;
  - 60 generator-coupled PI speed-control runs.
- Download archive: 7.61 GB.
- License: CC BY 4.0.
- Includes acquisition manifests, controller telemetry, independent quadrature-encoder measurements, timestamped Hall/inverter/synchronization/fault digital transitions, PI packet tables, data dictionary, per-file provenance and SHA-256 manifests.
- Reproduction code v2.0.0: https://doi.org/10.5281/zenodo.24847980; Python 3.11+; provides verify_release.py and analyze_release.py.
- Official v2: https://data.mendeley.com/datasets/gphc6wy6p5/2

One uncoupled repeat has digital coverage only to about 15.716 s after scheduled start; the release flags this in the run index. The dataset does not include calibrated shaft torque or simultaneous high-bandwidth analog phase waveforms. v2 is a substantive data expansion, but no new AI benchmark has been run on v2 in this audit. The existing D190 grouped Ridge/ExtraTrees baseline remains a v1 result on its documented subset.

## Other current candidates (not admitted to the main list)

- “Few-Shot fault diagnosis of hydraulic systems via relation–Mahalanobis ensemble metric learning”, IOP, published 2026-12-14, DOI 10.1088/1361-6501/aeca69. It uses the same UCI hydraulic source and a few-shot relation/Mahalanobis model, but the accessible publisher record gives no numerical benchmark table and the full text is paywalled in this session. Track as candidate, not a new P entry.
- “Towards Industrial Application: Differentiable Predictive Current Control for PMSM Drives”, arXiv:2611.36292, first posted 2026-11-26. It reports a real Danfoss PMSM platform, performance comparable to optimized MPC and 3.5 µs execution (79% lower than MPC), but no accessible public raw experimental dataset was identified. Do not pair it with unrelated BLDC-LSEC data.
- “A Physics-Guided Lightweight Speed Estimator for Embedded Sensorless Control of Ultrasonic Motors”, Sensors, 2026-11-13, DOI 10.3390/s26227188. It reports 1.42 rpm RMSE, R² 0.9961 and STM32F767 deployment at ~160 µs, but its data availability statement says the data are not public because they are used in ongoing research. Candidate only.

## Data handling performed

No new raw data were downloaded, extracted, cleaned, or redistributed in this batch. No local SHA-256 was calculated. The UCI hydraulic dataset and D190 v1 artifacts already exist in the repository history; no duplicate copy was created. The 7.61 GB BLDC-LSEC v2 archive was left at the official source. This audit does not claim a fresh local integrity check of either archive.
