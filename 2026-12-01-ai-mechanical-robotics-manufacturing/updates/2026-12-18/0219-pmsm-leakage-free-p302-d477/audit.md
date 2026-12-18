# P302 — Leakage-Free Evaluation of ML/DL for Inverter-Driven PMSM Fault Diagnosis

## Bibliographic identity
Gurhan Ertasgin and Tolga Yuksel, “Leakage-Free Evaluation of Machine Learning and Deep Learning Models for Fault Diagnosis of Inverter-Driven PMSM Drives,” *Electronics* 15(23), 5458 (2026), DOI: 10.3390/electronics15235458. Publisher page gives publication date 2026-11-23. This is the article publication date, not the dataset release date.

## AI experiment
Nine inverter operating classes: normal, two open-circuit, three short-circuit, and three overheating faults. Public 24-channel data sampled at 10 Hz. The study compares 18 analytical classifiers and 19 deep architectures plus two ensembles, with five signal-transform families, nested feature selection, LIME and SHAP. CatBoost: 98.99 ± 2.01% accuracy, 99.33% balanced accuracy, 98.89% macro-F1, MCC 0.9862. Five-Transformer ensemble: 98.78 ± 2.13%.

## Dataset identity and access
D477 is the *existing* PMSM inverter fault dataset, not newly collected data: Bacha et al., Zenodo DOI 10.5281/zenodo.14482932, cited by the 2026 paper. The paper states CC BY 4.0, 10,892 rows × 26 columns (8 raw sensor channels, class label, timestamp, 16 derived quantities); raw_data contains one contiguous recording per class. Each class has a separate acquisition block; imbalance largest/smallest is 12.6:1. Official Zenodo landing page: https://zenodo.org/records/14482932. Dataset first-release date/version must be read from the Zenodo record itself; do not use 2026-11-23 as the dataset release date. This run could not independently retrieve the Zenodo landing page or download files, so no local copy, extraction, or SHA-256 is claimed.

## Leakage and validity audit
The paper's central contribution is protocol correction, not a new classifier. Random splitting of overlapping windows places near-duplicate neighboring windows across train/test. Authors use blocked, stratified five-fold CV, guard bands equal to the window length, and chronological inner validation for model/feature/window/hyperparameter choices. With the same preliminary feature set, random split raised mean analytical-model accuracy from 94.95% to 99.49% (+4.54 points). Their corrected nested protocol still gives high within-recording discrimination, but explicitly does **not** demonstrate transfer to new sessions: every fault class is a separate recording made on one afternoon.

Critical confound: temperature channels alone reach up to 99.2%, while electrical channels alone reach at most 77.3%. A +1°C common thermistor offset reduces CatBoost from 98.99% to 47.41%. Therefore the high score is strongly associated with recording-specific thermal baselines and sensor calibration, not robust proof of general fault diagnosis. The authors themselves conclude results describe discrimination within these recordings, not transfer to new sessions.

## Reproduction requirements
- Obtain the exact Zenodo v1 record/files and preserve file-level hashes before processing.
- Reproduce the paper's blocked five-fold chronology and guard band; do not randomly split rows/windows.
- Keep all transforms, PCA, feature selection, window length, hyperparameter selection and early stopping inside each training fold.
- Report temperature-only, electrical-only, and temperature-offset robustness separately.
- For a meaningful follow-up, collect independent sessions/days, repeat sensor mounting/calibration, and hold out complete acquisition sessions and preferably a second motor/inverter rig.
- Distinguish row count (10,892), channels (24), derived columns, windows, and folds; they are not interchangeable experimental units.

## Decision
Formal paper entry P302; linked historical dataset entry D477. The paper is eligible because it contains extensive reproducible AI experiments on a public dataset and a substantive leakage audit. Dataset D477 is old data paired with a new 2026 evaluation paper; do not describe it as a new dataset release.
