# JEST supplementary reproducibility package — UAV propeller study

**Study:** Experimental data-driven prediction and benchmarking of nine propellers on a SunnySky X2216 V3 KV950 motor.  
**Status:** Reproducible **R implementation / analysis pipeline** for author review; not yet an independently executed verification of the manuscript's original Python metrics.  
**Date prepared:** 24 November 2026.

## 1. Quick start in RStudio (Windows, Linux, macOS)

1. Extract the ZIP. Open `JEST_KV950_Reproducibility.Rproj` in **RStudio**.
2. Ensure **R version ≥ 4.2** and an internet connection to install dependencies.
3. In the R Console run:

```r
source("install_packages.R")
source("tests/00_smoke_tests.R")
source("run_all.R")
```

**Fix in version 1.1:** `extract_steady_state()` now creates
`outputs/tables`, `outputs/figures`, and `outputs/metadata` automatically.
The smoke test can run *before* `run_all.R` without an output-folder error.

The full analysis fits each method on each prescribed training fold; depending on the computer it may take some time. The program prints progress as folds finish. It does not require Python.

The code reads only nine CSV files in `data/raw`. **Do not substitute data from earlier, invalidated experiments.** No old files are loaded by this project.

## 2. Main data and analysis

| Item | Source or output |
|---|---|
| Source files | `data/raw/*.csv` (9 instrument CSVs) |
| Cryptographic input manifest | `data/RAW_MANIFEST_SHA256.csv` |
| Raw audit | `outputs/tables/00_quality_audit.csv` |
| Steady-state table | `outputs/tables/01_steady_state_45_conditions.csv` |
| All out-of-fold predictions | `outputs/tables/02_predictions_out_of_fold_630.csv` |
| Benchmark metrics | `outputs/tables/03_benchmark_metrics_18.csv` |
| Per-propeller errors | `outputs/tables/04_metrics_by_propeller.csv` |
| R environment audit | `outputs/metadata/R_sessionInfo.txt` |
| Graphics | `outputs/figures/Fig01_...` to `Fig07_...` |

### Fixed data extraction rule

Each file starts with two metadata lines and one blank line. The numeric table begins on line four. Data are grouped by **(source file, run ID, step)**, with exactly five PWM steps per propeller. At each step, the included steady-state samples are from the last `min(5 seconds, 30% of actual recorded step duration)`. Their medians are used for thrust, voltage, current, power, and RPM. Incomplete stages are flagged when recorded duration is over 2 seconds short of planned duration; they are not silently deleted. Negative RAW thrust values are retained for audit. **Torque is excluded.**

The 40,309 original rows are **not** 40,309 independent experiments. They represent 45 operating conditions from 9 propellers, with only one independent run per propeller.

### Validation protocols

1. **Interior PWM holdout:** hold out one interior PWM stage (three options per propeller; 27 test points overall). Train each fold on the remaining 44 operating points. All five methods are applicable.
2. **Leave-one-propeller-out (LOPO):** hold out all five stages of one propeller, train on the other eight propellers (40 operating points), repeat nine times (45 test points). **PCHIP is not applicable**: the withheld propeller has zero training samples.

Five models and fixed hyperparameters are documented in `R/02_predictive_models.R`: PCHIP; quadratic Ridge (penalty 10); ExtraTrees `ranger` (200 trees, minimum node size 2); Matérn-3/2 GPR (ell=2, target-standardized white noise variance=0.04); first-order 8-rule Sugeno (ridge penalty 2). All preprocessing and scaling are refitted inside each training fold.

## 3. Figures and manuscript alignment

These are **new data-based figure outputs** and should replace previously generated illustrative image drafts. Numbering follows the proposed *methodology-to-results* sequence; change figure numbering consistently in the manuscript if necessary.

| Output figure | Description | Supporting CSV |
|---|---|---|
| Fig01_Real_RAW_SteadyState_Window | Two examples of measured thrust/power time series, highlighted median windows | `Fig01_time_series.csv`, `Fig01_medians.csv` |
| Fig02_Voltage_Duration_Quality_Audit | Voltage differences, stage duration, within-window CV | `Fig02_quality_data.csv` |
| Fig03_Integrated_Framework_CONCEPTUAL | Proposed processing and selection architecture, clearly marked conceptual | none; vector flowchart in R source |
| Fig04_Electric_Power_Static_Thrust_Ratio | PCHIP curves with observed medians, power and static thrust-per-watt | `Fig04_pchip_curve_1089_points.csv`, `01_steady_state_45_conditions.csv` |
| Fig05_GPR_Measured_vs_CV_Predicted | Actual-vs-predicted GPR under interior PWM and LOPO protocols | `Fig05_GPR_predictions.csv` |
| Fig06_MAE_Benchmark_Two_Validation_Protocols | Five-model / four-model comparison from real R out-of-fold metrics | `Fig06_MAE_model_comparison.csv` |
| Fig07_LOPO_Error_Heatmap_by_Propeller | Per-propeller LOPO errors | `Fig07_LOPO_error_heatmap.csv` |

Figures export as **PNG 450 dpi**, **vector PDF**, and **TIFF 600 dpi** (if supported); **SVG** is exported if `svglite` is installed. Fonts, line symbols and grid styling are consistently provided by `ggplot2` / `patchwork`, not via text-to-image generation. Abbreviations and axes are in English. Controller signals are PWM in **microseconds**, not percent.

## 4. Critical reproducibility statement

The article draft's original model benchmark results were obtained with a **Python** implementation. Independent implementation in R of machine learning models (particularly ExtraTrees), scaling, solver, and summarization may give different numeric MAEs. **This package intentionally recalculates all metrics; no paper values are hardcoded into figures.** The original Python numbers are documented only as an external reference in `IMPLEMENTATION_DIFFERENCES.md`.

Before publication: either update the tables and text in both manuscript languages to the **R-computed results**; or publish the original Python source, pinned environment, source datasets, and generated predictions alongside this independent R reproduction. Do not claim bit-for-bit reproducibility of Python results using the R pipeline alone.

The figures generated through image generation in previous conversations were **style mock-ups only** and should not be used as scientific evidence. In particular, some illustrative plots contained more prediction points than the experimental tests, a wrong PWM unit, and voltage ranges that did not match the RAW data.

## 5. Limitations and integrity safeguards

- One motor, one run per propeller: LOPO tests only **within-motor generalization**.
- Measured supply voltage differs across some propeller/PWM tests: do not over-interpret cross-propeller efficiency comparisons.
- Static thrust per electrical input power in gf/W is *not* inflight propulsive efficiency. For SI interpretation, multiply thrust gf by `0.00980665` to obtain N.
- The recommendation algorithm is proposed, **not experimentally validated**; Fig03 labels it accordingly.
- Preprocessing choices (five-second/30% window) should be confirmed by the authors. Do not change them after looking at held-out performance without disclosing the change.
- Verify that the authors are authorized to distribute the RAW measurements in public supplementary material. If a journal requires anonymized review, review file metadata and any identifying source paths before upload.

## 6. English short instructions for reviewers

Open the `.Rproj` in RStudio. Run `source('install_packages.R')`, then `source('run_all.R')`. Input hashes are in `data/RAW_MANIFEST_SHA256.csv`. All derived datasets, per-fold predictions, model MAEs, individual propeller errors, and vector/raster figures are regenerated automatically. Results from this R implementation must be compared to the Python-based manuscript and reconciled by the submitting authors, as detailed above.


## v1.2 fix: one-row Sugeno regression (2026-11-24)

`source("run_all.R")` previously stopped in Phase 2 when one validation fold
contained only one test row. Base R `sapply()` simplified the fuzzy-rule
weight matrix to a vector and `rowSums()` failed. The Sugeno design now uses
a fixed `nrow(x)` by `8` matrix, with a regression test in
`tests/00_smoke_tests.R`. Neither the RAW data nor the validation protocol
was changed. See `BUGFIX_v1_2.md`.

If RStudio is in `Browse[1]>` debugging mode, type `Q` followed by Enter to
return to `>`, then run `source("tests/00_smoke_tests.R")` and `source("run_all.R")`.
