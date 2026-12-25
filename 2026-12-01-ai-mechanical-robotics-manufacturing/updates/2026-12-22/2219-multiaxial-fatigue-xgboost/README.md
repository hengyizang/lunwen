# Multiaxial fatigue XGBoost — candidate audit (2026-12-22 22:19 Asia/Shanghai)

**Status: candidate only; not assigned a P/D identifier and not added to the core index.**

## New AI study

Seidi, E. & Kaviari, F. (2026), “Artificial intelligence-driven physics-informed feature engineering for multiaxial fatigue life prediction of metallic materials with Bayesian optimization”, *Advanced Modeling and Simulation in Engineering Sciences*, published online 2026-06-24. DOI: [10.1186/s40323-026-00334-9](https://doi.org/10.1186/s40323-026-00334-9).

The paper compares LSBoost, XGBoost and Deep Forest on experimentally derived multiaxial fatigue-life data. It reports XGBoost test R²=0.9357, RMSE=0.2351 log10(cycles), MAE=0.1725; LSBoost R²=0.9225, RMSE=0.2580, MAE=0.1890; Deep Forest R²=0.8967, RMSE=0.2978. The final curated modelling table contains 589 experiments across 25 material types and stress-/strain-controlled constant-amplitude multiaxial loading.

## Raw source data (older than the paper)

Chen et al., “A deep learning dataset for metal multiaxial fatigue life prediction”, Materials Cloud record [materialscloud:2024.119](https://archive.materialscloud.org/records/ed9q1-h0m33), version v2, published 2024-08-07. The landing page reports 1,195 data points, 40 metallic materials and 48 loading paths; archive size 1.7 MiB. It is a separate 2024 data release, not a 2026 dataset. The paper's 589 modelling rows are a filtered subset and must not be reported as the total raw dataset size.

**License:** the accessible Materials Cloud record's Licenses section is blank. Public download availability is not evidence of a redistribution license. No raw data was mirrored.

## Reproducibility and audit concerns

- Raw loading paths: 241 time increments × 2 channels (axial and shear).
- Article's cleaning: 814 paths loaded; 353 removed as invalid/uniaxial; 16 further removed for missing values; 798 remained; sinusoidal-fit filtering yielded 642; excluding materials with fewer than 10 tests yielded 589 across 25 materials.
- Final split: stratified 80/20 by joint material-type × loading-type strata (26 strata), 471 train / 118 test.
- Feature selection was applied to training only. Bayesian optimization used repeated 3-fold CV × 10 repetitions within training; test set excluded from tuning. Feature importance repeated 50 train/test splits.
- Critical limitation: random stratified sample split allows the same material identities in train and test. It measures within-material interpolation, not leave-one-material-out transfer. The authors' use of “generalizable” should not be interpreted as unseen-alloy generalization.
- Another scope limit: the paper states the method applies to constant-amplitude sinusoidal multiaxial loading, not variable-amplitude/random/non-sinusoidal service loading.
- Safety: authors note left-skewed error distributions and occasional fatigue-life overprediction (nonconservative estimates).
- Raw data version lineage: this paper cites the Materials Cloud dataset; the exact version used should be checksum-matched before reproduction. A separate 2026 Zenodo LOMO audit artifact exists but is not this paper's experiment.

## Decision

Keep as a high-value candidate audit, not a formal main-list entry: the raw dataset is downloadable and the AI experiment is verifiable, but the original dataset landing page does not declare a license. Do not redistribute it or assign a D identifier until the license and exact source-version mapping are confirmed. No data files were downloaded, extracted, cleaned, or hashed in this run.
