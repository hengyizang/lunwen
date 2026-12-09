# 2026-12-09 23:19 — Bearing-wise evaluation and leakage audit

## Outcome
Add **P240** only. No new dataset record: the paper reuses four public bearing datasets already available from their original providers. The main new contribution is a carefully controlled empirical demonstration that window-/condition-wise splits inflate bearing-fault diagnosis scores, plus a reproducible bearing-wise evaluation protocol.

## Paper identity and date
- João Paulo Vieira, Victor Afonso Bauler, Rodrigo Kobashikawa Rosa, Danilo Silva.
- “Towards a more realistic evaluation of machine learning models for bearing fault diagnosis.”
- Mechanical Systems and Signal Processing, DOI [10.1016/j.ymssp.2026.114640](https://doi.org/10.1016/j.ymssp.2026.114640).
- Publisher date: **15 August 2026** (not inferred from volume 258).
- Open access under a Creative Commons licence; the article does not create a new raw-data licence.

## Actual AI experiments
The paper evaluates time-domain, frequency-domain and envelope-spectrum representations using:
- WDCNN deep model;
- shallow-learning baselines including Decision Tree and Logistic Regression (and dataset-specific shallow/deep comparisons);
- multi-label fault diagnosis with ROC/AUROC and Macro-AUROC rather than accuracy alone.

Four existing public datasets are examined: CWRU, Paderborn University (PU), University of Ottawa UORED-VAFCLS, and HUST bearing. The authors also construct controlled synthetic tests to isolate leakage from changes in training data.

### Quantified leakage experiment
On UORED-VAFCLS with WDCNN, keeping the trained model fixed and changing only test composition:
- no leakage Macro-AUROC: 87.25% (time), 90.21% (frequency), 87.34% (envelope);
- bearing-level leakage: 90.23%, 94.15%, 93.79%;
- segmentation-level leakage: 99.88%, 100.00%, 99.88%.
The corresponding artificial gains are about 3.0/3.9/6.4 percentage points at bearing level and 12.6/9.8/12.5 points at segmentation level. The authors report paired tests with very small p-values.

The paper further compares data representations and shallow/deep models across the four datasets. Its conclusion is not that one model wins universally: dataset diversity changes the result, and shallow methods can outperform deep models on CWRU and HUST.

## Split and leakage audit
- Main unit of separation is the **physical bearing**, not the window, segment or operating condition.
- For CWRU, faulty bearings are partitioned by bearing identity; healthy DE/FE signals are assigned to opposite train/test sides. Hyperparameter selection uses 3-fold bearing-aware configurations; evaluation uses 50 additional 2:1 splits (100 configurations).
- For PU, 20 splits are built; three operating conditions are used for training, with 15 repetitions per selected condition for train and residual 5 repetitions plus a held-out condition reserved for leakage experiments. Training signals are truncated by 25% to make the leakage test explicit.
- The controlled leakage experiment is especially strong because it holds the trained model fixed and changes only the test-set composition.
- For future reproductions, keep the same bearing identity out of both training and test; do not use random overlapping windows as independent observations. Feature scaling, feature selection and hyperparameter tuning must be fitted within each training fold.

## Data access and licence
No raw data is mirrored in this update. The four datasets are historical public resources; the paper's publication date must not be mistaken for their release date.
- Paderborn Bearing DataCenter: [official data portal](https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download); 32 physical bearings, 4 conditions, nominal 2,560 recordings. The existing project record D242 documents CC BY-NC 4.0 and non-commercial academic-use limits.
- CWRU: [official Bearing Data Center](https://engineering.case.edu/bearingdatacenter); use the original provider's terms.
- UORED-VAFCLS: cited by the paper as a public dataset; retain its official source/terms and do not relicense via this paper.
- HUST bearing: cited as a public dataset; retain its official source/terms and do not relicense via this paper.

The paper's source code is linked by the publisher at [gama-ufsc/bearing-data-leakage](https://github.com/gama-ufsc/bearing-data-leakage). GitHub is cited here only as a reproduction artifact, not as the source for selecting the paper or asserting experimental facts.

## Reproducibility limits
The source paper reports its split construction and model comparisons. Reproduction should freeze dataset versions, physical-bearing IDs, folds and random seeds. Dataset-specific preprocessing differs, so cross-dataset headline scores should not be compared as if they came from one common test distribution.

## Disposition
- New paper row: P240.
- New dataset row: none.
- Binary extraction / redistribution: none.
- SHA-256 additions: none.
- Existing D242 and all other dataset records remain unchanged.
