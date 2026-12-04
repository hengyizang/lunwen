# Reproducibility Bundle — Held-Out Evaluation of Design-Time Sensor Configuration

**Paper:** *Design-Time Sensor Configuration for Single-Sensor Loss in Hydraulic Fault Diagnosis: A Reproducible Held-Out Evaluation*
**Target journal:** *Advances in Mechanical Engineering* (SAGE), Original Research Article
**Data:** UCI Machine Learning Repository, *Condition Monitoring of Hydraulic Systems* (id 447), DOI **10.24432/C5CW21**, CC BY 4.0.

This bundle is a self-contained, relative-path package that reproduces the frozen point estimates reported in the manuscript and contains the complete post-hoc whole-channel imputation and catalogue-price analyses. It is a **secondary analysis of a public benchmark**; no new physical experiments were performed. Single-sensor loss is a **computational masking** of one channel's six-feature block, not physical sensor damage.

---

## 1. What is in the bundle

```
reproducibility_bundle/
├── README.md / README_zh.md        this guide (English / Chinese)
├── CHANGELOG.md                    changes versus the previous bundle and new hashes
├── requirements.txt                pinned versions actually used
├── data/
│   ├── source_manifest.json        original archive and raw-file hashes
│   ├── download_url.txt / data_archive_sha256.txt
│   └── interim/
│       ├── physical_cycle_features.npz   2,205 cycles × 84 features + labels
│       └── feature_manifest.json         provenance and cache hash
├── config/
│   ├── partition_v1.json           zero-based train/validation/reserved indices
│   └── frozen_config.json          frozen classifier, protocol and inner split
├── frozen/                         ORIGINAL frozen artifacts (read-only evidence)
│   ├── final_evaluation.json       all reserved-test point estimates
│   ├── provenance.json / test_predictions.json
│   ├── per_cycle_predictions.csv   81,144 rows
│   ├── bootstrap_uncertainty.json / r04_bootstrap_both_metrics.json
│   ├── r05_controlled_swap.json / r01_r02_reconciliation.json
│   └── structured/                 seven development/exploratory JSON records
├── scripts/                        runnable verification (this bundle)
│   ├── reproduce_frozen.py         reproduces frozen reserved-test scores
│   └── verify_cost.py              recomputes catalogue-price arithmetic
├── imputation/                     post-hoc whole-channel imputation (self-contained)
│   ├── supplementary_imputation.py / validate_results.py
│   ├── analysis_plan.json / README.md / requirements.txt
│   ├── data/ inputs/ outputs/
├── cost_evidence/                  catalogue-price scenario
│   ├── cost_sources_and_calculations.json / cost_evidence_summary.txt
│   ├── retrieved_source_files.json / sources/ (three archived HTML pages)
├── figures/                        ten manuscript figures (Figure_01..Figure_10, matching the paper)
└── archive/                        historical provenance (not runnable in this bundle)
    ├── README.md                   why the archived scripts do not run and how they map to the entry points
    ├── original_scripts/           original project scripts preserved byte-unchanged as evidence
    └── docs/ requirements/         original documentation and requirements
```

The 76,601,704-byte original UCI archive is **not** included. The included `physical_cycle_features.npz` is a verified derivative (six cycle-local features per channel). There are two byte-identical copies of this cache for the two independent entry points:

- `data/interim/physical_cycle_features.npz` is read by `scripts/reproduce_frozen.py`.
- `imputation/data/physical_cycle_features.npz` is read by `imputation/supplementary_imputation.py`.

To rebuild the **imputation** cache from source, delete `imputation/data/physical_cycle_features.npz` and `imputation/data/feature_manifest.json`, then run `python imputation/supplementary_imputation.py`. The script resolves its own `imputation/data/` directory (not the root `data/interim/`): it reuses `imputation/data/uci447.zip` if present, otherwise downloads it, verifies the archive against the SHA-256 below, checks every raw channel/profile file against `inputs/source_manifest.json`, and rewrites the cache and manifest. Deleting the root `data/interim/` files does **not** trigger this rebuild and does not affect the imputation script. The root `data/interim/` cache used by `reproduce_frozen.py` is rebuilt separately from the original archive scripts preserved under `archive/original_scripts/`.

**Original archive SHA-256:** `24128aad2ee45eea7e6b63ebbd9992cdf25d0483a2cebefbfc13bc69079af1f2`

---

## 2. Environment

Tested on **Windows 11 (10.0.26200), AMD64, Python 3.13.16**, with the pinned packages in `requirements.txt`. The core reproduction depends only on numpy, scipy, scikit-learn, joblib and threadpoolctl; matplotlib is needed for figures and python-docx/PyMuPDF for document/PDF tooling.

```
python -m venv .venv
.venv\Scripts\activate            # Windows
python -m pip install -r requirements.txt
```

The original supplementary analysis was also executed with Python 3.12-compatible packages. Exact numeric output assumes the pinned versions; different numerical libraries may change values slightly.

---

## 3. Reproducing the frozen reserved-test evaluation

From the bundle root:

```
python scripts/reproduce_frozen.py
```

This re-runs the deterministic grouped inner split of the 1,911 development cycles (seed 20261026, validation fraction 0.18, groups = four-label tuple), re-derives the greedy normal/robust sensor sets, refits a **fresh model per scenario** on all 1,911 cycles, and scores the 294 held-out cycles once (normal operation and every single-sensor loss). It then compares every point against `frozen/final_evaluation.json` and writes `outputs/verification_frozen/verification_report.json`.

**Verified result (2026-10-31):** all seven configurations match the frozen record with `max_abs_diff = 0.0` (tolerance 1e-12); `all_match = true`. Reproduced summary:

| Configuration | Normal mean | J_component | J_system |
|---|---|---|---|
| Full 14 | 0.8663 | 0.8115 | 0.8211 |
| Normal k8 | 0.8624 | 0.8001 | 0.8267 |
| Robust k8 | 0.8630 | 0.7818 | 0.8069 |

Full values for all seven configurations are in the verification report. **The confirmatory finding is negative/narrow:** under J_component the robust k8 set (0.7818) does not exceed the normal k8 set (0.8001), and Full 14 is highest (0.8115); under J_system the highest point estimate is normal k8 (0.8267). The development-time nested-CV advantage did not replicate on the held-out test.

---

## 4. Post-hoc whole-channel imputation

The self-contained analysis is in `imputation/` (see its own `README.md`). It is explicitly **post-hoc and exploratory**, recorded in `analysis_plan.json` before the new comparison was run; it is not a preregistration and does not change the frozen comparison. Three imputers use only the other installed channels and are fitted without labels on development data: training-feature **mean**, **Ridge** (alpha 1, standardized), and **Extra Trees** (120 trees, min leaf 2, max_features 1.0, seed 20261030). The original partition, frozen subsets and RF parameters are unchanged; 2,000 paired cluster bootstrap resamples use seed 20261030.

Point estimates (J_component):

| Configuration | Standby | Mean | Ridge | Extra Trees |
|---|---|---|---|---|
| Full 14 | 0.8115 | 0.6524 | 0.7714 | 0.7880 |
| Normal k8 | 0.8001 | 0.5884 | 0.7681 | 0.7929 |
| Robust k8 | 0.7818 | 0.6110 | 0.7041 | 0.7743 |

**Verification:**
- `python imputation/validate_results.py` — vectorized bootstrap vs explicit repeated-cycle resampling: 72 comparisons, `maximum_absolute_difference = 0.0`, passed.
- The full `python imputation/supplementary_imputation.py` was run end-to-end in an isolated verification copy; its baseline check matched the original frozen scores to 1e-12. The archived `outputs/` are the original run and are not overwritten.

Intervals containing zero do **not** establish equivalence. The results do not support a claim that standby models generally outperform whole-channel imputation.

---

## 5. Catalogue-price scenario

```
python scripts/verify_cost.py
```

The price evidence uses **published supplier/manufacturer list prices** accessed 2026-10-30. No supplier was contacted; there is no quotation, invoice, or delivered price. The products are illustrative category proxies, not identified original-rig parts. Recomputed totals (USD, excluding the common EPS1 whose price is unknown and cancels):

| Configuration | Recomputed | Record |
|---|---|---|
| Normal k8 | 8015.83 | 8015.83 |
| Robust k8 | 6340.26 | 6340.26 |
| Full 14 | 11594.32 | 11594.32 |

**Verified:** totals and pairwise differences match; the record explicitly states these are list prices, not quotations. Tax, freight, tariffs, discounts, installation and calibration are excluded. Prices were not used to select configurations.

---

## 6. Important distinctions and limits

- **Frozen point estimates** (one-time reserved test, `frozen/final_evaluation.json`) and **bootstrap means** (post-hoc resampling, `frozen/bootstrap_uncertainty.json` and `imputation/outputs`) are different quantities and must not be mixed.
- The same 294-cycle test set was used for the original evaluation and post-hoc analyses; post-hoc results are exploratory, not independent confirmatory evidence.
- Greedy search is a heuristic with a candidate-evaluation complexity of O(k|S_all|); it is not claimed to find the global optimum.
- The 2,205 working cycles are not 2,205 machines. Results are from one rig and do not establish cross-machine transfer, unknown-fault identification, gradual-degradation validation, or lifetime reliability.
- Virtual quantities (CE/CP/SE) are not treated as independent low-cost sensors; sensor count is not treated as monetary cost; diagnostic accuracy is not lifetime reliability.

## 7. What is and is not verified

| Item | Status | How |
|---|---|---|
| Frozen reserved-test scores | **Verified** | `reproduce_frozen.py`, exact match 0.0 |
| Imputation bootstrap calculation | **Verified** | `validate_results.py`, exact match 0.0 |
| Imputation end-to-end run | **Verified** | isolated copy, baseline match to 1e-12 |
| Catalogue-price arithmetic | **Verified** | `verify_cost.py`, exact match |
| Manuscript figures | **Shipped as verified artifacts** | `figures/Figure_01..Figure_10` match the manuscript numbering; not regenerated by the archive scripts in this bundle |
| Archived plotting/analysis scripts | **Not runnable here** | see `archive/README.md`; they assume the original project layout (`reports/final/...`, `reports/local/...`) and resolve `ROOT=parents[1]` to `archive/` |
| Re-download from UCI and feature rebuild | Not executed in this bundle | requires network; hash gate documented |
| Cross-machine / physical deployment | Not applicable | outside study scope |

**Scope boundary (do not overstate):** the runnable entry points reproduce the frozen point estimates, the whole-channel imputation analysis and the catalogue-price arithmetic. The final manuscript figures are included as verified outputs rather than regenerated through the archived scripts, and the archived scripts are provenance, not a runnable route. No claim is made that every number and every figure is reproduced by executing the archive in this bundle.
