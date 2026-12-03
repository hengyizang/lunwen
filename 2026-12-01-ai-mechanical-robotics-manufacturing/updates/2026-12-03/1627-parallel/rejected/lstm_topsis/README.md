# LSTM–TOPSIS smart-manufacturing evidence audit — defer from main list

## Decision

**Defer/reject as a high-confidence main-list entry.** This 17 November 2026 paper contains a substantial, real AI experiment and a useful open Zenodo deposit, but the archived executable analysis is explicitly a later retraining and differs materially from the version-of-record model/data split, feature pipeline, calibration, parameter count, and headline outputs. The archive also contains old NASA C-MAPSS data whose official NASA catalog currently says “License not specified,” despite the archive README calling it public domain.

## New paper versus old data

- New paper/VOR: *A deep learning and TOPSIS framework for predictive maintenance scheduling in smart manufacturing: an Industry 4.0 approach*, published 2026-11-17, DOI <https://doi.org/10.1007/s00170-026-19478-4>.
- Old primary benchmark: NASA C-MAPSS FD001, originally released/cited in 2008; the paper did not create it.
- New software/results deposit: Zenodo <https://doi.org/10.5281/zenodo.23604927>, published 2026-10-23, one 1,358,138-byte ZIP, record license CC BY 4.0.

## Actual AI experiment

- Primary task: remaining-useful-life regression on C-MAPSS FD001, then TOPSIS maintenance ranking.
- Models: stacked LSTM, BiLSTM, and GRU, five fixed seeds each.
- Paper data scale: C-MAPSS train = 100 engines / 20,631 cycles; official test = 100 truncated engines / 13,096 rows; 21 sensor channels plus operating settings. Sliding windows are 30 cycles.
- Paper results: LSTM RMSE 15.369 ± 0.589 cycles and R² 0.863 ± 0.010; scheduling AUPRC 0.9923; Critical+High captures all 25 failure-proximate engines while targeting 27/100 engines (SER 3.70×); CWRU cross-domain AUPRC 1.000 and closeness/severity Spearman ρ = 0.803.
- Experimental units: engine is the independent asset unit; windows from the same engine are correlated and must not be treated as independent test units. Seeds are repeated optimization runs, not independent datasets.

## Publisher/archived implementation mismatch

| Item | Version of record | Zenodo major-revision pipeline |
|---|---|---|
| TensorFlow | 2.20 | 2.21.0 requirement |
| retained inputs | 14 features, std threshold 0.01 | 17 inputs, std threshold 1e-4 |
| split/early stopping | 80/20 engine-level split; validation curves; monitor validation loss | all 100 official train engines used for window training; no validation partition; monitor training loss |
| sigmoid calibration | β = 12, α = 0.244 | β = 31, α = 0.09498 |
| LSTM parameters | 124,737 | 126,273 |
| headline prediction | RMSE 15.369 ± 0.589, R² 0.863 ± 0.010 | archived five-seed ensemble RMSE 14.5752, R² 0.8770 |
| scheduling statistics | AUPRC 0.9923, Spearman ρ = −0.624 | reconstructed from archived predictions/code: AUPRC 0.995437, ρ = −0.851151 |

The archive README candidly says the exact trained model behind the manuscript could not be carried forward and that its retrained ensemble is not byte-identical. The deposit is valuable as a related reproducibility artifact, but it does not reproduce the VOR experiment.

The documented reproduction commands also fail as written because `pipeline.py` expects `train_FD001.txt`, `test_FD001.txt`, and `RUL_FD001.txt` in the current directory, while the ZIP stores them in `major_revision_analysis/data/`; it writes `rul_predictions.npz` to the current directory, while `post_analysis.py` expects that same local path and the archive stores the existing file under `results/`.

## Split and leakage audit

- The VOR's stated engine-level 80/20 split is the correct unit-level protection against windows from one engine crossing training/validation.
- The archived major-revision pipeline does not implement that 80/20 validation split. It still avoids official-test leakage for scaler fitting: feature selection and min/max are fit on the 100 training engines, then applied to the 100 official test engines.
- All overlapping training windows from an engine remain within the training cohort, but they are strongly correlated; uncertainty should be reported at engine/seed level, not window level.
- The scheduling stage uses the 100 official test labels to evaluate thresholds and headline metrics. Sensitivity checks are reported on the same 100-engine cohort, so they are post-hoc robustness analyses rather than a held-out scheduling test.
- Three of five TOPSIS criteria are synthetic draws, and C2 is a deterministic transform of C1. This makes the result a benchmark demonstration, not evidence of facility-level operational validity.

## Data and license audit

- The Zenodo record applies CC BY 4.0 to the deposited software ZIP and includes the complete FD001 text files: train 20,631 × 26 values (3,515,356 bytes), test 13,096 × 26 (2,228,855 bytes), and 100 RUL labels (429 bytes).
- The current NASA PCoE page provides an official download and citation, but the NASA Open Data catalog and legacy DASHlink record both state that the dataset license is not specified. NASA's general science-data policy cannot safely be used to override record-specific ambiguity. Therefore, this package preserves only the authors' Zenodo ZIP and extracted code/results; it does not separately republish the underlying FD001 raw text files.
- Article license: CC BY-NC-ND 4.0. Zenodo record license: CC BY 4.0.

## Independent checks

- Parsed the deposited FD001 matrices and confirmed train `(20631, 26)`, test `(13096, 26)`, labels `(100,)`.
- Parsed the archived NPZ: predictions for 100 engines and five seeds; independently recomputed RMSE 14.5752056 and R² 0.8769817.
- Reconstructed the deposited TOPSIS pipeline from its predictions and code: AUPRC 0.995437; Spearman ρ −0.851151; Critical precision 1.0/recall 0.8; Critical+High precision 0.925926/recall 1.0.
- Final core-index deduplication found no existing DOI/Zenodo/title/C-MAPSS match as of 2026-12-03 Shanghai time.

## Promotion condition

Promote only if the authors deposit the exact VOR training/validation/test code and outputs for all LSTM/BiLSTM/GRU seeds, with the stated 14-feature pipeline, β = 12 calibration, validation histories, 124,737-parameter architecture, full cross-domain artifacts, and a clear underlying-data license statement.
