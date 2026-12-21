# Hydraulic Actuator Condition Monitoring Dataset — eligibility audit

**Audit date:** 2026-12-21 (Asia/Shanghai)  
**Disposition:** candidate only; no P/D identifier assigned.

## Primary publication

Stephen Adams, Floyd Steele, Nate Brown, Kevin Farinholt, Peter A. Beling, Sherwood Polter, “A Hydraulic Actuator Condition Monitoring Dataset for Machine Learning,” *International Journal of Prognostics and Health Management*, 17(1), published 2026-02-28. DOI: [10.36001/ijphm.2026.v17i1.4337](https://doi.org/10.36001/ijphm.2026.v17i1.4337). Publisher landing page and full PDF are listed in `sources.md`.

The paper states that the dataset and benchmark code are publicly available from the Virginia Tech National Security Institute author-controlled project. The paper gives the access URL directly. The dataset is not assigned a DOI in the paper.

## Physical system and data inventory

- Six Moog Flo-Tork industrial rotary actuators, rated 15,000 in·lbf; 90° rotary motion.
- Three load configurations: 4-inch butterfly valve, 2.5-inch ball valve, and no-load.
- Conditions: baseline, internal gear damage, and internal seal damage.
- 599 actuation-cycle cases total, calculated from the six counts in the paper's Table 1: 105 + 105 + 101 + 105 + 106 + 77.
- Each case is a CW or CCW actuation; actuation is about 1 s, while the acquisition lasts 3 s.
- Sampling: 1 kHz; nine channels: three-axis acceleration, angular position, two temperatures, two pressures, and limit switch.
- Data file format described by the paper: tab-separated text. The first 1,000 samples (first second) are used in the reported ML experiments.

The six-actuator table is not a fully crossed factorial design: actuator identity, load and fault are partly confounded. Four actuators are baseline; only one gear-damaged and one seal-damaged unit are present.

## Actual AI experiments

The paper trains a 1-D CNN classifier with two convolutional layers and three fully connected layers; ReLU/max-pooling follow convolutional layers. A softmax produces class predictions. An LSTM alternative was tried and reported to perform poorly on many tasks.

Reported setup: 100 epochs, batch size 8, learning rate 5e-5; random 60/20/20 train/validation/test observation split. Each actuation cycle is one observation; the input tensor is [N, 1000, 9]. Each observation is standardized by its own time-series mean and standard deviation.

Reported outcomes:
- Binary damage detection: 1.00 test accuracy when examples from each actuator occur in training.
- Three-class damage type (healthy / gear / seal): 1.00 test accuracy under the same actuator-overlap setup.
- Load classification: 1.00.
- Six-way actuator identity: 0.99. This is a useful diagnostic showing that actuator-specific signatures are learnable.
- New-condition transfer: train on actuators 1, 2, 3; test on actuators 4, 5, 6. Accuracy falls to 0.625. Of 115 damaged test observations, 85 are classified as undamaged.

The last experiment is the most decision-relevant result. It demonstrates that the near-perfect random-split results do not establish generalization to a new actuator/fault condition.

## Leakage, confounding and reproducibility assessment

1. The ordinary 60/20/20 split is random at the actuation-observation level, not grouped by physical actuator. The same physical actuator can therefore appear in train, validation and test.
2. The paper itself shows actuator identity can be classified at 99%, confirming a strong identity signature. The random-split damage/load results may exploit that signature.
3. Fault type is confounded with unit identity: only actuator 3 has gear damage and actuator 4 has seal damage. The model cannot separate a general fault signature from a specific specimen's fingerprint using this design alone.
4. The actuator-held-out experiment is a valuable stress test, but it also changes the fault distribution between source and target; the authors explicitly note that marginal and conditional distributions may differ.
5. The PDF describes the architecture and hyperparameters but notes stochastic variation due to random split and initialization. A fixed seed and immutable split manifest were not established in the publication text reviewed for this audit.

## Rights and admission decision

The article itself states it is distributed under **Creative Commons Attribution 3.0 United States**. That statement licenses the article, not automatically the separately hosted raw sensor files. The paper says the dataset is public and points to the Virginia Tech NSI project URL, but the publisher article does not state a separate dataset licence or redistribution permission.

**Therefore this candidate does not yet satisfy the user's formal main-list gate** requiring an independently verified raw-data licence and reproducible data snapshot. Do not mirror, extract or redistribute the raw files until the dataset-specific terms are verified. The institutional project URL is retained solely as the author-indicated access route, not used as the evidentiary basis for dataset facts.

## Recommendation

Keep as a high-value candidate for actuator-domain adaptation / leave-one-physical-actuator-out diagnosis. Before formal registration, verify dataset-specific licence and exact file inventory/version from the rights holder; then freeze an actuator-grouped split and report per-actuator metrics. Do not describe the reported 100% random-split accuracy as cross-actuator performance.
