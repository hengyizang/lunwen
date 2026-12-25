# AI × Mechatronics: leakage-aware PMSM inverter fault diagnosis

**Status: high-priority paper–dataset candidate; formal P/D numbering withheld pending dataset-version reconciliation.**

Research first published: 2026-11-23.  
Paper: Ertasgin & Yuksel, *Leakage-Free Evaluation of Machine Learning and Deep Learning Models for Fault Diagnosis of Inverter-Driven PMSM Drives*, Electronics 15(23), 5458.  
DOI: https://doi.org/10.3390/electronics15235458

## Why this is important
The paper performs an unusually explicit leakage audit on a public inverter-driven permanent-magnet synchronous motor (PMSM) fault dataset. It shows that overlapping-window random splits materially inflate scores, and then traces remaining high accuracy to temperature baselines correlated with the recording sequence.

## Actual AI experiments
- 9 classes: normal, 2 open-circuit, 3 short-circuit, and 3 overheating conditions.
- 18 analytical classifiers and 19 deep architectures, plus two ensembles.
- Inputs include 24 channels; windowed raw-signal models and feature/transform pipelines are evaluated.
- Nested blocked 5-fold cross-validation with chronological inner validation and guard bands.
- CatBoost: 98.99% accuracy, 99.33% balanced accuracy, 98.89% macro-F1, MCC 0.9862.
- Five-Transformer ensemble: 98.78% accuracy, MCC 0.9833.
- A preliminary random split of overlapping windows raises mean accuracy across 18 analytical models from 94.95% to 99.49%; six models reach 100%.
- Removing temperature channels lowers the best accuracy to 74.09%; temperature-only models can still score highly, revealing a session/thermal-history confound.

## Original data
- Dataset: Abdelkabir Bacha, *Comprehensive Dataset for Fault Detection and Diagnosis in Inverter-Driven PMSM Systems*.
- Concept DOI: https://doi.org/10.5281/zenodo.14482932
- Reported data: 10,892 rows, 9 operating conditions, 8 raw sensor channels, 15 derived features in the dataset description; the 2026 paper describes 24 input channels and a processed CSV with 26 columns (including label and timestamp).
- Sampling: 10 Hz.
- License stated by the 2026 paper and Zenodo record: CC BY 4.0.
- Original dataset predates the 2026 paper (Zenodo record created 2024); do not describe it as a new 2026 dataset.

## Version caveat
The Zenodo concept page currently exposes conflicting version signals: its header/citation says Version 2.0, while the description/file name refers to a reorganized Version 3.0 archive. The paper cites the concept DOI and says it used `converted_dataset.csv` without modification. A version-specific DOI and exact release manifest must be reconciled before assigning a formal dataset identifier or mirroring files.

## Reproducibility and validity caveats
The paper provides the public data DOI and detailed pipeline description, but its full implementation is not confirmed as a public, pinned code release in this audit. The main blocked protocol prevents overlapping-window leakage, but does **not** remove recording-session confounding: each fault class was recorded in a single contiguous session, all on one afternoon, and no fault class was repeated in an independent session. The paper itself says generalization to new sessions, drives, operating points, or ambient temperatures has not been shown. The results therefore characterize discrimination among these nine recordings, not proven deployment generalization.

## Decision
Retain as a high-priority AI × mechatronics paper–dataset candidate. Do not assign P/D IDs or copy the dataset until the Zenodo version discrepancy and exact release manifest are reconciled. No raw data were downloaded or checksummed in this run.
