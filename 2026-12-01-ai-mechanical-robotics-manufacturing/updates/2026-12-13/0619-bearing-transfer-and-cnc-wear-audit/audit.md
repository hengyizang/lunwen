# 2026-12-13 06:19 Shanghai — bearing cross-dataset and CNC tool-wear audit

## Executive decision

No new P/D identifier is assigned in this batch. Two substantial evidence updates are recorded as candidates/methodological audits only:

1. A November 20, 2026 Zenodo v2 reproducibility package describes an 11-model bearing-fault study using MCC5–THU source recordings and University of Ottawa recordings as a no-target-update evaluation set. It provides group-nested source validation and serialized predictions, but the Zenodo files are access-restricted and the linked peer-reviewed/manuscript DOI was not independently resolved. The original raw recordings are not redistributed by this package.
2. A September 19, 2026 Springer paper reports a hybrid CNC tool-condition classifier on the pre-existing Kaggle CNC Milling Process Dataset. It gives both an 80:20 stratified split and leave-one-tool-out evaluation. The headline random-split result must not be mistaken for the tool-held-out result; labels are constructed from a normalized cycle-to-failure variable, not measured wear classes.

The new findings do not justify inventing a dataset entry: the underlying MCC5/THU and Ottawa data already have their own release identities, while the CNC source is a pre-existing Kaggle dataset with no new source data release in this paper.

## A. Bearing fault classification: reproducibility package

### Evidence identity
- Zenodo record: https://zenodo.org/records/24396872
- DOI: 10.5281/zenodo.24396872
- Published: 2026-11-20, Version v2 (Zenodo page also indicates a newer version exists; inspect version history before reproducing).
- Creator: Ramazan Güngüneş, Kırıkkale University.
- Resource type: software documentation / experimental-results package.
- Zenodo license: CC BY 4.0.
- Important access limitation: the record is public but its files are marked Restricted; the package cannot currently be treated as directly downloadable code/data.
- Related original datasets:
  - MCC5–THU three-phase asynchronous motor dataset, Mendeley DOI 10.17632/6s3dggj9mw.1 (V1).
  - University of Ottawa Electric Motor Dataset (UOEMD-VAFCVS), Mendeley DOI 10.17632/msxs4vj48g.2 (V2).

### Actual AI experiment disclosed by the deposit
- 59 source recordings from MCC5–THU.
- 32 target recordings from the University of Ottawa dataset.
- Five predefined feature/temporal configurations.
- Eleven classifiers, including physical-time spiking neural networks, a memoryless SNN comparator, conventional ML classifiers and ensembles.
- Four decision rules.
- Source-only model fitting, calibration and threshold selection using nested stratified group CV: 3 outer folds × 2 inner folds.
- Ottawa recordings evaluated without target-side parameter updates; the deposit describes recording-level exploratory comparisons.
- Package claims complete Python implementation, dependencies, source-CV outputs, record-level predictions, Ottawa scores/calibration/thresholds, group bootstrap, checksums, software environment and independent metric recalculation from serialized predictions.

### Reproducibility and generalization interpretation
This is a potentially valuable source-to-target motor-domain evaluation, but do not describe it as a new dataset. The original 91 raw recordings are not included in the Zenodo package. The package files are restricted, so public metadata alone is insufficient to independently rerun the study. The target set is 32 recordings, not 32 independent motor installations or industrial sites. Recording-level evaluation is stronger than random-window splitting, but it does not establish broad cross-factory generalization. Exact class balance, machine/condition grouping, and per-record target metrics require access to the restricted artifacts and original dataset manifests.

### Admission
Candidate methodological update only; no new P/D. Do not mirror restricted files. Preserve both original dataset DOIs and their own licenses/versions; do not infer the raw datasets' license from the CC BY 4.0 software-results deposit.

## B. CNC milling tool-condition classification

### Paper identity
- Shen, Rundong; Liu, Mei; Shi, Jinyan.
- “Intelligent sensor-based fault diagnosis and tool wear prediction for CNC milling using hybrid machine learning.”
- Journal of Engineering and Applied Science 73, article 370 (2026).
- DOI: https://doi.org/10.1186/s44147-026-01210-4
- Version of record / first publication: 2026-09-19 (received 2026-06-09; accepted 2026-08-29). Do not use volume/issue metadata as a different first-publication date.
- Publisher article: https://link.springer.com/article/10.1186/s44147-026-01210-4
- Article license: CC BY 4.0. This article license does not automatically grant a new license to the upstream Kaggle data.

### Underlying data (older than the paper)
- Source: “CNC Milling Process Dataset”, Kaggle, creator Grzegorz Piecuch; paper says accessed 2026-05-21.
- Official entry: https://www.kaggle.com/datasets/grzegorzpiecuch/cnc-milling
- 14 physical cutting tools; 968 machining cycles/samples.
- 8 vibration channels and 12 current channels; spindle and worktable sensor locations.
- The evaluated FeatureAndMetadata_Milling.csv contains engineered statistics (RMS, mean, kurtosis, skewness), process variables and metadata; this is not raw high-rate waveform data.
- The article does not state a Kaggle dataset version or a dataset DOI. Kaggle data license/redistribution terms must be checked on the actual dataset page before mirroring; no data was copied.

### Labels and AI experiment
- Original data lacks direct categorical labels for Healthy/Slight/Moderate/Severe wear.
- The paper constructs four classes by thresholding CycleToFailureNormalized:
  - Healthy: 0.75–1.00
  - Slight wear: 0.50–<0.75
  - Moderate wear: 0.25–<0.50
  - Severe wear: 0–<0.25
- It states target-derived progression fields (CycleToFailure, NumberOfCycle, CycleToFailureNormalized, Tool Number and Sample/order ID) were excluded from predictors.
- Model: Boruta-Random-Forest feature selection (127 → 80 features), LightGBM + XGBoost weighted probability ensemble (weights 0.3/0.7), Whale Optimization Algorithm hyperparameter search.
- Reported overall headline: accuracy 0.991, precision 0.989, recall 0.986, F1 0.987, ROC-AUC 0.992.
- 80:20 stratified split: 774 train / 194 test.
- Feature selection and hyperparameter protocol: 10 whales, up to 25 WOA iterations; 97 LightGBM estimators and 179 XGBoost estimators. BRF stability across 30 executions: Jaccard 0.884; inference 0.79 ms/sample; model memory 43.7 MB.
- The paper additionally describes leave-one-tool-out evaluation, holding out one complete physical tool and training on the other 13. This is the more relevant tool-identity generalization test; do not conflate its table with the random 80:20 split.

### Methodological cautions
1. The headline 99.1% is not a cross-machine result and is based on 968 engineered rows, not raw signal windows.
2. Labels are operational cycle-progression bins, not direct metrology measurements of flank wear. The paper itself calls them operational definitions because physical wear measurements were unavailable.
3. Tool-held-out validation is more meaningful than row-random validation, but all tools appear to come from one CNC setup/dataset; it is not cross-machine or cross-factory generalization.
4. The article describes both an 80:20 stratified split and leave-one-tool-out evaluation. Reproduction must report these separately and inspect whether feature selection, imputation, scaling and WOA tuning are nested within each held-out-tool fold. The article's accessible description does not make every nesting detail unambiguous.
5. Dataset release date/version/license are not established by the paper. Do not claim CC BY 4.0 for the Kaggle source based on the paper's own CC BY 4.0 article license.

### Admission
Substantive paper/methodology candidate, but no new P/D identifier and no new dataset identifier. The source data pre-exists and is already a Kaggle resource. Add to a formal paper record only after checking existing P/D deduplication and verifying the exact leave-one-tool-out table values and nesting details.

## C. Additional open bearing resource found, not yet AI-qualified

- “Bearing variable conditions testing”, Ignacio Gutierrez Nadal and Nerea Simón Bolado.
- Mendeley Data V1, published 2026-09-24, DOI 10.17632/sp3fbf8d9y.1, CC BY 4.0.
- Official data record: https://data.mendeley.com/datasets/sp3fbf8d9y/1
- Tecnalia institutional record: https://scienceportal.tecnalia.com/es/datasets/bearing-variable-conditions-testing/
- Four 10-second tests: healthy constant 50 Hz; healthy variable-speed 14.2/23.4/17.6 Hz; outer-race-defect bearing at same variable speeds; defect bearing at constant 50 Hz.
- 16 channels include tachometer, motor/inboard/outboard bearing vibration, gearbox, proximity probes and motor current. PCB 608A11 accelerometers; 20,480 Hz sampling; 8 kHz anti-alias filter. The files include a Volts/Unit calibration row; calibrated values = recorded value / Volts/Unit.
- Four TXT files are approximately 37.7–37.9 MB each.
- This is a strong, compact raw electromechanical dataset for variable-speed bearing diagnosis, but the release page itself provides no actual AI model experiment or held-out benchmark. It therefore remains a dataset candidate and is not admitted to the main list under the user's AI-experiment requirement. Do not present it as an already validated AI benchmark.

## Work performed and limits
- Used publisher pages and official Zenodo/Mendeley/Tecnalia records as factual evidence.
- GitHub was used only for delivery-state checking, not as a scientific source.
- No raw data were downloaded, extracted, cleaned or redistributed in this batch; no local SHA-256 is claimed.
- No P/D identifiers assigned, so the core index is intentionally unchanged.
- No independent subagents or Exa-specific endpoint were available in this run; no parallel-agent work is claimed.
