# Candidate audit — modular mechanical-transmission vibration benchmark

**Audit date:** 2027-01-01 (Asia/Shanghai)  
**Decision:** Candidate only; do not assign a P/D identifier or append to the core index until the Zenodo record's file-level licence and the evaluation split's grouping are verified.

## Primary publication

Luis A. Salazar-Zendeja, Guillaume Lebonvallet, Faicel Hnaien, Hichem Snoussi et al., “Benchmark Dataset of Vibrational Signals for Artificial Intelligence Applications in Mechanical Systems,” *Scientific Data* 13, article 1923 (2026), DOI [10.1038/s41597-026-07435-5](https://doi.org/10.1038/s41597-026-07435-5).

- First publication: 2026-09-14.
- Version of Record: 2026-12-22. Do not confuse this later VoR date with first publication.
- Raw-data DOI: [10.5281/zenodo.18151812](https://doi.org/10.5281/zenodo.18151812).

## Data scope and units

The authors describe 7,000 CSV measurement files. Each file is an independent 5-second acquisition with 20,000 samples per active sensor axis at 4 kHz. The number of triaxial accelerometers varies from one to four by configuration, so the number of scalar values is not simply 7,000 × 20,000 × 3. Eight modular transmission configurations (C1–C8) combine V-belt, spur gear, bevel gear/chain, and worm/turbine stages. The benchmark contains 17 operating/fault classes across healthy and artificially induced conditions.

The faults are deliberately seeded (e.g. belt cuts/tears, chain plate/articulation defects, gear tooth missing/crack/root crack/scuffing). This is a laboratory modular transmission rig, not a field-collected industrial fleet dataset.

## Actual AI experiments reported

- scikit-learn 1.5.2; Intel Xeon Gold 5120 CPU, 96 GB RAM.
- Supervised: RBF SVM (C=1) and Random Forest (100 trees), using per-axis statistical features (mean, standard deviation, RMS, skewness, kurtosis, energy, dominant frequency).
- Five-fold stratified cross-validation; per-fold detrending and standardization estimated on training data only.
- RF accuracy: **0.9926**; reported class F1 values generally above 0.98.
- SVM accuracy: **0.1342**, mostly predicting the healthy class.
- Unsupervised: K-Means and GMM with statistical features; ARI 0.0732/0.0839, NMI 0.2721/0.3014, accuracy about 21%.
- A 1D convolutional autoencoder (30 epochs, batch 64, Adam, 20% shuffled validation split) was also used for latent features; subsequent K-Means/GMM accuracy was about 9.5%, with near-zero ARI/NMI.

The near-perfect RF score is not proof of cross-configuration or cross-session generalization. The reported five-fold split is stratified at the sample level; the paper says recordings were acquired separately with pauses and across multiple sessions, but does not establish that entire sessions/configurations were held out. This creates a plausible acquisition-session/configuration leakage risk. Treat 99.26% as within-dataset random-fold performance, not a deployment estimate. A stronger replication should group by acquisition session and configuration, and test transfer to unseen transmission configurations.

## Access and licensing gate

The paper links the raw files to Zenodo DOI 10.5281/zenodo.18151812. The article is open access, but that does **not** establish the dataset files' licence. The live Zenodo record's Rights field could not be independently read in this audit. Zenodo's general default licence policy is not evidence of the licence chosen for this specific record. Therefore:
- data availability is provisionally confirmed through the author-linked DOI;
- exact dataset licence is **unverified**;
- do not mirror, extract, clean, or redistribute any dataset bytes until the record's Rights field is confirmed.

## Reproducibility

The paper specifies the main classical models, feature families, software version, CV approach, preprocessing order, and hardware. It says no custom processing code was required. However, the exact acquisition-session grouping and immutable data-file manifest need verification. The article reports the dataset contains 7,000 CSV files; this audit did not download the archive or independently count/hash those files.

## Screening decision

This is a relevant new candidate for AI × mechatronics / rotating transmission diagnostics, especially because it includes coupled belt, gear, and chain modules rather than a single isolated component. It does **not** yet pass the project's strict main-list gate because (1) the data-file licence is unverified and (2) the exceptionally high RF score lacks a demonstrated session/configuration-held-out evaluation. No P/D identifier assigned.
