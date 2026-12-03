# D45 official-data recovery and leakage audit

## Decision

This is a **substantive correction/enrichment of existing core entry D45**, not a new dataset ID. The candidate was discovered independently on the publisher's data platform and was deduplicated against the local delivery only afterwards. The earlier D45 delivery recorded the release but did not contain the official archive or its raw data. This package recovers and checks the official deposit.

The publisher's live record identifies version 1 as published on **2026-12-01**. Files inside the archive also carry **2026-12-01** timestamps; no later date is inferred from the day this audit discovered the record. The associated Results in Engineering work is only identified as submitted manuscript `RINENG-D-26-26016`; no public paper DOI or accepted-version date was verified.

## Official release and coverage

- Dataset: *Lateral-Torsional Buckling of Composite Beams: A Mechanics-Informed Machine Learning Surrogate and Closed-Form Design Equations*
- Creator: Ali Alqarni, Imam Abdulrahman Bin Faisal University
- DOI/version: `10.17632/27xts4ddtx.1`, version 1
- Publisher date: 2026-12-01
- License: CC BY 4.0
- Official Download All archive: 24,025,954 bytes; SHA-256 `90c54d29e2385b0e2a6fe5f05fa93a84d30e4b1074e0f6edad555bb725c4452d`
- Archive coverage: 32 files; 71,306,260 uncompressed bytes
- Main table: `dataset_10000_LTB.csv`, 3,255,782 bytes, 10,000 rows × 24 columns; 5,000 CFRP and 5,000 GFRP simulated beams; six stacking-regime labels

The package includes the complete small raw CSV, key official result tables, provenance tables, and the specific official scripts required to inspect generation, feature construction, splitting, and design-equation claims. It deliberately omits ten Python pickle model files (67,916,694 uncompressed bytes in total): loading untrusted pickle is unsafe and the fixed official archive remains available at the source URL in `SOURCES.md`. It also omits nonessential plots. `official_zip_filelist.txt` records complete archive coverage.

## Actual AI experiments in the deposit

The official pipeline evaluates XGBoost, LightGBM, Random Forest, SVR, and a deep MLP/ANN with RandomizedSearchCV. It uses an 80/20 row split (`random_state=42`) stratified by the 12 combinations of six stacking regimes and two materials, then five-fold cross-validation within the training portion.

The best reported row is physics-mode SVR: CV R² 0.99974; held-out test R² 0.99977; RMSE 0.1618 and MAE 0.0767 in the deposit's `Pcr_kg` label; MAPE 0.803%. The ablation table reports best test R² 0.49338 using angles only and 0.57788 using invariant features without geometry. The physical benchmark contains ten legacy beams and the physics XGBoost mean absolute percentage difference from Southwell loads is 18.06% (maximum 31.29%).

`Pcr_kg` is a kg-force-equivalent numerical load (`Pcr_N / 9.81`), not mass.

## Leakage and validity audit

The published row split is not grouped by layup or geometry family:

- 3,032 exact `(material, angle_1, angle_2, angle_3, angle_4)` groups occur in the data.
- 314 such groups cross the train/test boundary.
- 1,483 of 2,000 test rows (74.15%) have an exact material-plus-layup group already present in training.
- Five canonical regimes deliberately repeat one layup per material, making a row-random score optimistic for unseen-layup generalization.

The target is generated deterministically as

`Pcr_kg = (16.94 × h / L²) × sqrt(DY × DT - DYT²) / 9.81`.

Physics-mode features contain `DY`, `DT`, `DYT`, `h`, and `L`, the exact ingredients of that formula. Independent reconstruction gives R² 1.0 and maximum absolute numerical error `2.84e-14`. The near-perfect physics-mode score therefore demonstrates formula recovery, not independent physical validation.

As a fixed smoke test, ExtraTrees gives:

| Feature mode | Published-like row split R² / MAE | Exact-layup group holdout R² / MAE |
|---|---:|---:|
| Pure | 0.98123 / 0.83889 | 0.95159 / 1.26948 |
| Physics | 0.99093 / 0.57522 | 0.97708 / 0.83600 |

The group holdout uses 9,061 training rows and 939 test rows spanning 607 held-out exact layup/material groups. It is a diagnostic, not a proposed canonical benchmark.

The ten physical specimens are from Bani Hani et al. (2024), the same legacy source used by the deposit to set generator material/geometry ranges and constants. They are not a newly collected independent manufacturing batch. The deposit's own design-equation audit additionally records that a claimed synthetic R² of 0.9872 recomputes as 0.97697, that substantiating derivation code for the published coefficients was not found, and that refitting two parameters on only ten specimens yields LOOCV R² 0.95065.

## Reproduce this audit

From this directory, with Python, pandas, NumPy, and scikit-learn installed:

```bash
python audit_d45.py
```

The script rebuilds `derived/audit_summary.json` and `derived/published_split_layup_groups.csv`. It does not load the omitted pickle models. Check the delivered files with:

```bash
sha256sum -c SHA256SUMS
```

## Recommended core correction

Retain D45 but correct its publisher date to 2026-12-01, add the recovered official archive checksum and raw-table coverage, label `Pcr_kg` as kg-force-equivalent, and qualify the reported near-perfect scores with both deterministic target circularity and the 74.15% exact-layup overlap. Do not present the ten-beam comparison as independent external validation without the legacy-source caveat.
