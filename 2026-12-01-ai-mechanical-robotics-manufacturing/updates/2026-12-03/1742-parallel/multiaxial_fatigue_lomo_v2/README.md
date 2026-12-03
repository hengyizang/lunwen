# Candidate: multiaxial fatigue LOMO benchmark, v2

**Decision: PASS — new dataset/benchmark record; treat the article as unpublished/revised manuscript, not as a published paper record.**

## Identity and update

- Title: *Audited leave-one-material-out benchmark of machine-learning models for multiaxial fatigue life prediction: code, predictions and uncertainty intervals, Version 2*.
- Authors: Hamdi Kuleyin, Erkan Caner Ozkat, Manoj Kumar Babu, Prashant Shekhar.
- Version DOI: `10.5281/zenodo.24485312`; concept DOI: `10.5281/zenodo.22973712`.
- v1 first public: 2026-09-26 (`10.5281/zenodo.22973713`). v2 published/modified: **2026-11-23**.
- v2 is substantive: 15 defective records removed, properties corrected, nested tuning and sensitivity analyses added, plus leave-one-source-out and five-alloy external validation.

## Data, scope and licences

- Audited benchmark: **1,152 fatigue tests**, **41 material-condition domains**, **40 nominal materials**. The target is `log10(Nf)`.
- Underlying original measurements are Chen et al., Materials Cloud DOI `10.24435/materialscloud:ad-xk` (2024 source data); they are **not redistributed** in this benchmark archive. `SOURCE_CHECKSUMS.sha256` pins 1,170 source files.
- External validation: **328 tests from five unseen alloys**. Measured external records are not redistributed; predictions, metrics and selection protocol are supplied.
- Archive `data/`, `results/`, and `figures/`: CC BY 4.0. `code/`: MIT. Third-party source data retain their source rights.
- Official main ZIP: 3,637,607 bytes; official MD5 `9921e352308bceb539bd06fd2da5e9b5`; independently computed SHA-256 `bcd06dc7a3eb87ae97830d126cacf562f3be17256aac2a7797d395965b6d286f`.

## Actual AI experiments

Task: fatigue-life regression for an entirely unseen alloy/material domain. Models include physics-feature Ridge, Random Forest, XGBoost, CNN, GRU, CNN-BiGRU and a physics-guided hybrid, with three-network ensembles for deep models.

Headline audited/corrected arm (`A1_propcorr`):

| Protocol/model | n | R² | RMSE (log10 cycles) | within factor 3 |
|---|---:|---:|---:|---:|
| Random split / XGBoost | 231 | 0.8677 ± 0.0191 | 0.3483 | 89.6970% |
| LOMO / XGBoost | 1,152 | 0.6444 | 0.5478 | 66.7535% |
| LOMO / Random Forest | 1,152 | 0.5842 | 0.5924 | 61.5451% |
| LOMO / physics Ridge | 1,152 | 0.4113 | 0.7049 | 54.6007% |

External five-alloy validation (328 tests): hybrid ensemble R² 0.66515, RMSE 0.6044, within-factor-3 56.71%; XGBoost drops to R² 0.2294 and Random Forest to 0.0397. These results demonstrate both a real evaluated AI task and a material generalization gap.

## Splits, uncertainty and leakage audit

- Main split is leave-one-material-out: all tests for the target material-condition domain are held out. Random 80/20 results are reported only as a comparison and materially overstate generalization.
- Nested hyperparameter tuning is included. For XGBoost, nested LOMO R² 0.6697 versus globally tuned 0.6452; the RMSE change CI includes zero.
- Conformal uncertainty is evaluated. At nominal 90%, macro coverage is approximately 0.911 (CNN-BiGRU ensemble), 0.886 (hybrid), 0.895 (XGBoost), 0.888 (RF), and 0.866 (Ridge), with wide intervals.
- **Leakage/residual-correlation risk:** LOMO prevents direct same-material test leakage, but laboratory/publication signatures can remain. LOSO is possible for only nine domains / 323 tests because few sources cover multiple domains. Deep-model macro RMSE worsens from 0.3255 to 0.3895 (hybrid) and 0.4215 to 0.4780 (CNN-BiGRU) when switching LOMO-affected domains to LOSO.
- The package documents absolute paths that need editing, two software environments, seeds/predictions, and hardware. A longer-training check finds hybrid overfit (R² 0.5848 to 0.3711), so training length is not silently presented as a gain.

## Reproduction and local verification

Run `python audit_lomo.py`. It verifies the downloaded official ZIP against the platform MD5 and local SHA-256, verifies all 518 upstream manifest entries, verifies the 1,170 source-data digests list, and asserts headline/internal/external metrics. The generated `audit_summary.json` is the machine-readable audit result.

The optional 23.6 MB network-jobs archive was not duplicated; the official URL is retained in `SOURCES.md`. The downloaded main archive and all extracted code/results are preserved here because the record explicitly permits redistribution.

## Deduplication

Only after qualification, the current core index was searched for `24485312`, `22973713`, the title phrase, `materialscloud:ad-xk`, and `leave-one-material-out`; no match was found. GitHub/local files were not used to discover or establish facts about the candidate.
