# Version 1.2 — Sugeno single-test-point matrix fix (2026-11-24)

## Symptom
Phase 2 stops at `Error in rowSums(weights): x must be an array of at least two dimensions`.

## Root cause
`R/02_predictive_models.R`, function `sugeno_design()`, used
`sapply(seq_len(8L), ...)`. For a single test point, `sapply()` simplified
an intended 1-by-8 matrix into a vector. `rowSums()` requires a matrix.

## Fix
Explicitly allocate `matrix(0.0, nrow = nrow(x), ncol = 8L)` and fill each
rule column. Output is always an N-by-24 Sugeno design matrix, including N=1.

## Added verification
`tests/00_smoke_tests.R` now checks one-row and two-row inputs, normalization
of rule weights, and one-row end-to-end Sugeno prediction from the experiment summary.

## Unchanged
All nine RAW CSV files, their SHA-256 hashes, hyperparameters, other
models, and held-out validation folds.

## How to use
1. In RStudio `Browse[1]>`, type `Q` and Enter.
2. Extract the v1.2 ZIP into a new directory and open the `.Rproj`.
3. Run `source("tests/00_smoke_tests.R")` followed by `source("run_all.R")`.

## Verification status
Archive integrity, source-file changes, and code structure were inspected.
R execution is NOT verified in the file-creation environment (R is unavailable).
The RStudio run on the user's machine is required for numerical verification.
