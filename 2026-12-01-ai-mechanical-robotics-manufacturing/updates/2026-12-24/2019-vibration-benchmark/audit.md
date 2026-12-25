# Benchmark Dataset of Vibrational Signals — admission audit

Audit date: 2026-12-24 (Asia/Shanghai)

## Decision
High-priority public-data candidate for AI × mechanical systems. Do not assign a formal D-number until the Zenodo record's file-level license, archive size/checksums, and immutable version metadata are independently confirmed. No raw files mirrored in this update.

## Publication and version chronology
- Data descriptor: Luis A. Salazar-Zendeja et al., *Scientific Data* 13, Article 1923 (2026).
- DOI: https://doi.org/10.1038/s41597-026-07435-5
- First journal publication: 2026-09-14.
- Version of record date shown by publisher: 2026-12-22. This is a later version-of-record date, not the first-publication date.
- Dataset DOI: https://doi.org/10.5281/zenodo.18151812
- Dataset is described as deposited in Zenodo. A separately versioned dataset release identifier was not confirmed in this audit.

## Physical data and scale
- 7,000 CSV recordings.
- Modular mechanical transmission test rig; eight configurations (C1–C8).
- Gear, V-belt, and roller-chain faults; 17 fault classes are stated in the descriptor, alongside healthy recordings.
- Up to four synchronized ADXL355 tri-axial accelerometers.
- Sampling rate: 4,000 Hz.
- Each recording: 5 seconds, 20,000 samples per channel.
- Per-file channels vary with configuration: 3 to 12 (x/y/z per active sensor).
- 100 recordings per configuration/state folder as described by the data descriptor.
- 220 V, 50 Hz supply; 90 W motor. Faults are artificially introduced, not naturally aged field failures.

## AI experiments actually reported
- Supervised: RBF-SVM (C=1) and Random Forest (100 trees).
- Preprocessing: detrend and standardize each axis; normalization parameters estimated from training fold only.
- Features: per-axis mean, standard deviation, RMS, skewness, kurtosis, energy and dominant frequency.
- Evaluation: stratified 5-fold CV; reported RF accuracy 0.9926; SVM accuracy 0.1342.
- Unsupervised: K-Means and GMM on statistical features; CNN autoencoder latent representation followed by K-Means/GMM. Reported statistical-feature ARI 0.0732/0.0839 and NMI 0.2721/0.3014; autoencoder latent clustering is poorer (ARI around 0.0085/0.0088).
- Software reported: scikit-learn 1.5.2; server Intel Xeon Gold 5120, 96 GB RAM.

## Split and leakage assessment
- The supervised evaluation uses stratified folds over recordings. Individual CSV files are 5-second acquisitions separated by pauses and multiple sessions, but the paper does not establish a session-, physical-fault-instance-, or configuration-grouped holdout. Similar setup/state signatures may therefore occur in both train and test folds. Treat 99.26% as within-dataset recording-level CV, not cross-configuration or field generalization.
- Autoencoder validation uses a shuffled 20% validation split. This is not a stringent session/build holdout.
- Recommended re-evaluation: group by acquisition session and fault instance; leave one configuration out; train on selected modules and test on unseen module combinations; test sensor-position and load/speed robustness where metadata permit.
- The 7,000 CSV files are recordings, not 7,000 independent machines or production units.

## Access, license, and redistribution
- Official data entry: https://doi.org/10.5281/zenodo.18151812
- Article is open access; article-level license must not automatically be assumed to govern every deposited data file.
- File-level Zenodo license and checksums could not be independently confirmed in this run. Therefore no redistribution or mirror is included.
- Dataset processing in the paper used standard scikit-learn models and no custom code; no dedicated reproducibility repository was identified in the publisher descriptor.

## Relevance
Useful for multi-sensor fusion, fault propagation across interconnected transmission modules, supervised fault classification, anomaly detection, and group-held-out robustness studies. The key research opportunity is not to repeat random recording-level classification, but to test transfer across rig configurations and acquisition sessions.
