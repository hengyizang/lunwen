# P269 — Chronologically validated predictive quality control on SECOM

Checked: 2026-12-20 (Asia/Shanghai).

## Bibliographic record
Aida Allahverdi and Siavash Akbarzadeh, “Chronologically validated machine learning for predictive quality control: evidence from the SECOM semiconductor production line,” *Journal of Engineering and Applied Science* 73, article 507 (2026). DOI: https://doi.org/10.1186/s44147-026-01371-2. Version of Record and first publication: 2026-12-15; received 2026-10-09, accepted 2026-12-08. Article license: CC BY 4.0. Do not confuse volume/issue year with the first-publication date.

## Dataset (existing D213; no duplicate D identifier)
SECOM, donated to UCI on 2008-11-18; DOI https://doi.org/10.24432/C54305. The UCI record reports 1,567 production units and 591 columns in the full matrix (590 process signals plus label/timestamp metadata), with 104 failures and 1,463 passes. The study describes the 590 process sensors, 6.64% failure rate, and approximately three months of production (2008-07-19 to 2008-10-17). Raw text files are 5.1 MB (secom.data), 39.7 KB (secom_labels.data), and 4.1 KB (secom.names); UCI download bundle is 1.9 MB. UCI explicitly licenses the dataset CC BY 4.0. This is an older dataset, not a 2026 data release. It is already registered as D213; this paper is a new study linked to D213, not a new dataset.

## AI experiments
Five model families: class-weighted L2 logistic regression, RBF-SVM, 300-tree random forest with balanced subsample weights, XGBoost with positive-class weighting, and MLP with early stopping. Grid search uses stratified five-fold CV within the training period, scored by average precision; scikit-learn/XGBoost and fixed random_state=42 are reported. Preprocessing is fitted on training data only: median imputation, zero-variance removal (590 to 468 signals), then standardization.

Three protocols:
1. Random CV: first 70% (1,096 units), 5×5-fold stratified CV. RF ROC-AUC 0.768±0.010, AP 0.234±0.018; XGBoost AUC 0.748±0.021.
2. Rolling-origin within the 70% development period: initial 235 units, then five consecutive forward blocks of 172–173 units (861 units total, 46 failures). Mean AUC: XGBoost 0.640; RF 0.615; LR 0.586; SVM 0.544; MLP 0.494.
3. Future chronological holdout: first 60% train, next 10% threshold validation, final 30% test (471 units, 26 failures). XGBoost F2-threshold screening recall 0.885 (23/26), precision 0.071, flags 323/471 units (68.6%); 148 units (31.4%) bypass inspection, including 145 passes and 3 missed failures. At the same 323-unit inspection budget, random selection catches 17.8 failures on average; hypergeometric p=0.016. The holdout is evaluated once and is not used in rolling-origin evaluation.

## Interpretation and leakage audit
This is a strong methodological contribution: it explicitly shows why random folds can be optimistic for temporally ordered manufacturing records. The authors report near-duplicate neighboring production units in different random folds and substantial non-stationarity. 85.5% of retained signals shift significantly (KS p<0.05) between development and future holdout; 14/20 top SHAP signals shift significantly. The score-outcome interaction test is not significant (p=0.69), but has only 28 pooled failures and low power; do not claim concept drift is ruled out. Authors identify covariate shift as the statistically supported mechanism.

The deployment holdout ranking is weak: XGBoost AUC 0.545, MLP 0.592, with paired bootstrap difference not significant (p=0.94). The value is modest triage enrichment, not autonomous defect discrimination: precision is 7.1% against a 5.5% base rate. This is one historical production line over roughly three months, only 104 failures total and 26 in final holdout; no cross-factory, cross-product or current semiconductor-line validation.

## Reproducibility limits
The raw source data is openly downloadable under CC BY 4.0. The article says its analysis code is available from the corresponding author on reasonable request; no public code archive, immutable split file, trained weights, or full run manifest was identified. The paper fixes random_state=42 and specifies chronological boundaries and model families, but exact grid-search ranges and all per-fold outputs should be obtained before claiming byte-for-byte reproduction. No raw data was newly downloaded or mirrored in this batch because D213 already contains the prior official-source data audit and representative extract; no new checksum is claimed.

## Decision
Qualifies as P269 because it contains real comparative ML experiments on a public, licensed manufacturing dataset and provides unusually clear chronological validation and operational holdout evidence. Cross-reference D213; do not create a duplicate dataset record.