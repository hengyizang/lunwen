# P267 / D478 — Physics-informed ML for AM-alloy fatigue life

**Batch date (Asia/Shanghai):** 2026-12-21 14:19  
**Direction:** AI × mechanical engineering / additive manufacturing / fatigue  
**Disposition:** Add paper and its underlying open database as separate records. No raw data copied in this batch.

## P267 — New AI study

Hyoju Ahn, Jongwon Lee, Saurabh Tiwari and Nokeun Park, “Physics-Informed Machine Learning Framework for Fatigue Life Prediction of Additively Manufactured Alloys,” *Applied Sciences* 16(13), 6493 (2026), DOI [10.3390/app16136493](https://doi.org/10.3390/app16136493). Publisher date: **2026-06-30**. Article is open access under CC BY 4.0.

### Actual experiments and evaluation

The authors construct a 671-record S–N subset from FatigueData-AM2022 after excluding records with missing selected features. It spans 17 alloy classes and three principal AM process categories (L-PBF 592, E-PBF 36, DED 34; nine additional “Other” records are included in the model subset). Inputs include material/process/loading/mechanical descriptors and four engineered quantities: normalized stress (σa/UTS), R-modified stress amplitude, UTS/YS ratio, and elastic strain-energy density.

Models: four-hidden-layer fully connected MLP/DANN (256-128-64-32), XGBoost, Extra Trees, stacking ensemble with Bayesian Ridge meta-learner, and Random Forest; Basquin power-law regression is the classical baseline. The paper reports:
- DANN held-out test R² = 0.7114; RMSE = 0.5205 log10 cycles.
- Optimized XGBoost 10-fold CV R² = 0.7547 ± 0.056; Extra Trees 0.756 ± 0.055.
- Basquin test R² = 0.1244.
- Engineered-feature ablation: ΔR² = +0.115 (XGBoost, same split).
- Without the runout flag, the prospective-use DANN test R² is 0.4583; XGBoost is 0.5504. The runout flag is a post-test outcome and must not be presented as an available pre-test input.

### Split, leakage and interpretation audit

The main evaluation uses a stratified random 80/20 split with random_state=42 (test n=135), plus 10-fold CV; StandardScaler is fitted on training data only. The authors do **not** report a source-publication-, material-condition-, build-batch-, or dataset-ID-grouped holdout. Since FatigueData-AM aggregates records from literature and repeated alloy/process families, related records may appear in both train and test. This is an important unresolved leakage / dependence risk: the reported test score is an internal random-record estimate, not demonstrated cross-paper, cross-alloy, cross-build or cross-process transfer.

The paper explicitly reports no out-of-domain validation, no external database test, and strong L-PBF dominance (~88%). It also notes that runout status is unavailable prospectively. Further, the SHAP section describes 300 held-out test samples although the stated 80/20 test set is n=135; this apparent sample-count inconsistency should be resolved before reproducing that SHAP figure. The authors state the model is a screening/prioritization tool, not a deterministic fatigue-design or certification substitute.

### Reproducibility and source data

The 671-row modelling table is provided as Supplementary Table S1 linked by the publisher. The source database is the separately versioned FatigueData-AM2022 Figshare record, v2. This is an old source dataset paired with a 2026 paper; do not call the data newly released in 2026. No independent source-grouped split manifest or complete training code was confirmed from the publisher page. The paper specifies key model architectures, preprocessing, split seed and metrics, but a fully independent reproduction should reconstruct and publish grouped splits by source study/material condition.

## D478 — Underlying public dataset (separate from P267)

Zian Zhang and Zhiping Xu, **Fatigue Database of Additively Manufactured Alloys (FatigueData-AM2022)**, Figshare DOI [10.6084/m9.figshare.22337629](https://doi.org/10.6084/m9.figshare.22337629), **Version 2**, posted 2023-06-01 (v1 posted 2023-04-06). Figshare lists 78.61 MB and **CC BY 4.0**. The database compiles literature-derived S–N, ε–N and da/dN–ΔK fatigue data, plus materials, AM process, testing and mechanical-property metadata. The associated Scientific Data descriptor is Zhang & Xu, 2023, DOI [10.1038/s41597-023-02150-x](https://doi.org/10.1038/s41597-023-02150-x); it reports 1,610 S–N, 238 ε–N and 614 da/dN–ΔK datasets in the database summary.

The 671 S–N records in P267 are a selected modelling subset, not the full database count. Keep units distinct: database-level literature datasets/curves versus paper-level S–N records/specimen observations. The underlying data were collected from published literature through end-2022; Figshare v2 is a 2023 release, not a 2026 update.

### Data handling

The Figshare page exposes a 78.61 MB “Download all” archive and CC BY 4.0. A direct download attempt in this run failed, so no files were extracted, cleaned, subsetted, mirrored or locally hashed. No SHA-256 is claimed. Official source is retained as a link. Reproduction can use the publisher’s Supplementary Table S1 (the exact 671-row analysis subset) and the Figshare v2 source package.

## Decision

P267 and D478 are new to the main index after DOI/title duplicate check. P267 satisfies the actual-AI-experiment requirement; D478 is its separately dated, openly accessible source database. No dataset binaries were added to GitHub. The audit records the unresolved random-record split dependence and the 300-versus-135 SHAP count discrepancy.
