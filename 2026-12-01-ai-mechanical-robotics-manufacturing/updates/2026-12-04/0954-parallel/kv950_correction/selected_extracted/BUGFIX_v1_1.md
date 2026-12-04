# Bug fix v1.1 — 24 November 2026

**Observed issue:** `source("tests/00_smoke_tests.R")` failed to write
`outputs/tables/01_steady_state_45_conditions.csv` because the output directory
was absent. Previously only `run_all.R` created that directory, so the
documented run order was inconsistent.

**Changed:**
- `R/00_utilities.R`: add `ensure_output_dirs()`.
- `R/01_extract_steady_state.R`: check project root and create output directories.
- `tests/00_smoke_tests.R`: clarification.
- `README.md`: explain the fix.

**Unchanged:** Nine RAW CSV files, checksum manifest, models, data splits,
hyperparameters and prior reported results.

**Usage:** Extract new archive; open `.Rproj`; run `source("tests/00_smoke_tests.R")`
and then `source("run_all.R")`.

**Verification limit:** R itself is not installed in the authoring environment,
so full execution and numerical agreement with Python are not verified.
The archive structure and patched paths were checked.
