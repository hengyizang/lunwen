# DUDU-BLDC 1.5 / compact diagnostic signatures — candidate audit
Date: 2026-12-25 20:19 Asia/Shanghai
Status: candidate-only; no P/D identifier; no core-index change.

## Research
Piątek & Baranowski, “Stable and Compact Diagnostic Signatures for Demagnetization-Related Faults in BLDC/PMSM Drives: Evidence from Two Measurement Campaigns,” *Machines* 14(9), 1019 (published 2026-09-07; received 2026-07-17, revised 2026-08-31, accepted 2026-09-05). DOI: https://doi.org/10.3390/machines14091019. Article is CC BY (publisher page).

## Data, with paper/data dates kept separate
- DUDU-BLDC v1: Zenodo record 15522163, version v1, published 2025-05-26, 293.6 MB, 8 raw recordings / 184 feature windows used in the paper's quantization comparison; four fault states; 50 kHz acquisition; CC BY 4.0 explicitly stated on Zenodo. DOI https://doi.org/10.5281/zenodo.15522163.
- DUDU-BLDC 1.5: separate new campaign on 2026-03-09, 50 recordings from five physical motors, 400 retained windows, 20 kHz acquisition, approximately 0.08 A current resolution. Zenodo v1.0.0 published 2026-08-03, record 21776488, 121.5 MB. DOI https://doi.org/10.5281/zenodo.21776488. The record's indexed metadata did not expose an explicit dataset license in this audit; do not infer it from the CC BY article or companion software. Therefore this data component is public-access but redistribution-rights unresolved and is not assigned a D number.
- Companion analysis package: Zenodo record 21785873 v1.1.1, published 2026-08-04, 52.2 MB; separate from the measurement data. https://doi.org/10.5281/zenodo.21785873.

## Actual AI / ML experiments
The paper compares compact feature-selection/diagnostic signatures using ReliefF, mRMR, LASSO and Bayesian ARD logistic ranking across current, speed and combined feature representations. DUDU-BLDC v1 discovery experiments include five binary diagnostic contrasts and repeated CV. For the new DUDU-BLDC 1.5 campaign, two confirmatory within-motor tasks use nested five-fold recording-grouped validation with three deterministic repeats:
- Healthy vs mechanical damage: combined features + ARD, balanced accuracy 0.760, macro-F1 0.756, MCC 0.537.
- Demagnetization vs combined damage: current features + ReliefF, balanced accuracy 0.758, macro-F1 0.755, MCC 0.528.
Feature-budget selection is nested within each outer training fold. The article reports no statistically significant balanced-accuracy winner among the four ranking methods on DUDU-BLDC 1.5 (Friedman p=0.0728).

## Generalization / leakage audit
- The new campaign's recording-grouped nested CV avoids splitting windows from one recording across train/test.
- This is not equivalent to unseen-motor generalization. Explicit motor-held-out results drop to BAcc 0.500 for healthy-vs-mechanical and 0.554 for demagnetization-vs-combined; four of five physical-motor estimates are at chance and one reaches 0.663.
- The exploratory electrical-fault contrasts are confounded because electrical fault state is associated with motor identity; do not present their high BAcc as isolated fault recognition.
- The older v1 discovery feature table did not retain recording identifiers; its stratified window-level repeated CV is weaker evidence against within-recording dependence.
- The paper explicitly cautions that the results support repeated monitoring within represented/calibrated motor populations, not universal transfer to unseen motors.

## Reproducibility and access
The article Data Availability Statement links both Zenodo records and says raw March 2026 recordings, processed feature table, metadata, preprocessing and validation material are in DUDU-BLDC 1.5; article-analysis code/generated results are a separate release. Zenodo v1.5 is 121.5 MB and publicly listed, but its dataset license must be confirmed before mirroring or redistribution. No raw archive was downloaded in this run; no local extraction, cleaning, or SHA-256 is claimed. Zenodo listing MD5 is not a substitute for a locally verified SHA-256.

## Decision
High-value AI/mechatronics research candidate with unusually useful motor-held-out negative results. Keep candidate-only until the v1.5 dataset license is explicitly confirmed and the raw archive/code/split manifests are inspected. Do not assign a formal D number or alter the master index in this batch.
