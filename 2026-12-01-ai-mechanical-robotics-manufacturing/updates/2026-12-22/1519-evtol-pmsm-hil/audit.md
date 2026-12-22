# Technical and reproducibility audit

## Bibliographic identity and chronology
- Authors: Xi Huang, Meiqi Wang, Dong Xie, Xu Peng, Hengcheng Wan.
- Publisher record: *Sensors* 2026, 26(23), 7594.
- First online/publication date: 2026-12-01 (publisher page).
- DOI: https://doi.org/10.3390/s26237594
- Article licence: Creative Commons Attribution (CC BY), as stated by the publisher. This is the article licence, not a blanket licence for simulation data or third-party model inputs.

## What was actually evaluated
The study proposes a hybrid pipeline:
1. speed-adaptive extended-state observer (SA-ESO) for current residual generation;
2. adaptive thresholding and transient suppression;
3. physics-informed, baseline-relative feature fusion (338 dimensions);
4. Bagged-Trees classifier (250 trees, MaxNumSplits 80, MinLeafSize 2).

The classifier distinguishes 46 exact classes: normal, 24 sensor-fault states, six single-switch IGBT open-circuit faults, and 15 double-switch combinations. Comparators include ECOC-SVM, conventional MLP and a multi-task network.

Reported grouped operating-condition evaluation:
- 416 development fault/operating-condition simulation runs.
- 232 mission-derived real-condition subset samples: 99.57% unified exact-class accuracy (231/232); sensor-fault exact accuracy 98.96%; IGBT exact accuracy 100%.
- Six real-condition outer folds: 99.65% ± 0.87%.
- Ten outer folds across all development conditions: 99.79% ± 0.67%.
- Frozen model tested on 184 samples from four independent mission segments: 184/184 correct without retraining or retuning.
- The 184 samples remain within the speed/load envelope represented during development; this is cross-segment validation, not unseen-domain extrapolation.
- Host-side classification averaged 1.17 ms/update and maxed at 7.24 ms in the described HIL setup.

The 99.57% figure is on the 232-sample subset, not 416 independent physical experiments. Each diagnostic sample is a fault–operating-condition simulation run. The paper's "real-condition" means mission-derived operating conditions; it does not mean measurements from a physical eVTOL or motor test bench.

## HIL boundary
A TMS320F28335 DSP executes the field-oriented controller and observer. A TC.RC4610 FPGA real-time simulator runs the virtual battery/inverter/PMSM plant. Faults are injected into the virtual plant. Thus, this is hardware-in-the-loop with a physical controller, not a physical inverter–PMSM powertrain validation. The paper explicitly identifies actual switching behavior, sensor nonidealities, EMI and thermal variation as untested transfer risks.

## Leakage and split audit
- The paper reports operating-condition-group leave-one-out validation, with complete operating-condition groups retained together.
- Feature standardization is fitted on training groups only; classifier and class mapping are frozen per fold.
- Fault-injection commands, prescribed fault time, gate-state truth and injected-fault labels are excluded from classifier inputs and used only for labels/metrics.
- The 184 independent mission-segment samples are evaluated by the frozen model.
- The paper does not establish generalization to an unseen motor, unseen inverter, unseen sensor hardware, or operating conditions outside the covered speed/load envelope.
- Mission profile inputs are mapped from a MathWorks Simscape quadcopter model to a self-built IPMSM simulation. The authors explicitly disclaim direct aerodynamic/propulsion equivalence.

## Data access and licensing
Publisher data statement: “available from the corresponding author upon reasonable request.” No public downloadable raw-data archive, immutable version, independent dataset DOI, file-level checksum, or separate dataset licence was identified in the primary paper. The article's CC BY licence must not be applied to the underlying data by assumption.

## Eligibility decision
Candidate-only. Strong, reproducible methodological detail and an actual HIL/ML evaluation are present, but public raw-data access and data redistribution terms are not. Do not assign a main P/D identifier or mirror any data unless the authors release a public, licensed archive or confirm access terms.
