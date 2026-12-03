# Reproducing the LMCCL experiment

Extract the entire dataset to a writable folder. Start MATLAB in the extracted
`GFRP_LMCCL` folder and add **only** `matlab` to the search path:

```matlab
addpath('matlab')
out = RUN_LMCCL('benchmark');   % reproduces the ten-model experiment
```

The authors' reference run used MATLAB R2024b Update 6
(24.2.0.2923080) and Statistics and Machine Learning Toolbox. This is the
recommended environment for comparison. The benchmark stops if any of the
ten model specifications is unavailable. A working MATLAB graphics renderer
is needed for its figure exports. Microsoft Excel is not required. The JVM
must be enabled because the model driver hashes the workbook before fitting.

| Command | What it runs |
|---|---|
| `out = RUN_LMCCL('benchmark');` | Full study protocol: LMCCL, CapacityOnly, Ridge, KernelRBF, KNN, MeanPrior, RandomForest, SVM_ECOC, GaussianProcess_ECOC and BoostedTrees. Includes the 2,000-resample paired configuration bootstrap, grouped SHAP for LMCCL, outer-fold model files and figure exports. |
| `out = RUN_LMCCL();` | Full candidate search and grouped calibration for LMCCL only; computes grouped SHAP, tables and the final full-data fit. No comparison statistics, figure export or outer-fold MAT files. Does not need the comparator toolbox. |
| `out = RUN_LMCCL('smoke');` | Checks the LMCCL training and tabular export path on all five outer folds with reduced inner search and a smaller solver budget. Does not test graphics or compute SHAP. Do **not** report these scores. |

The primary model is calibrated LMCCL (implementation version 4). Historical
model variants are disabled in every public run mode. Some internal routines
and worksheet names retain historical labels because the primary model reuses
their components. The `engine/` files are copied without edits from the
v4.0.0 sources. `RUN_LMCCL.m` sets the study options and paths; invoke that
entry point, not the original low-level driver by itself.

**Input.** The model reads `data/processed/GFRP_frozen.xlsx`, in its released
row order, with 316 tests, 91 configuration groups and five fixed outer folds.
It verifies the XLSX SHA-256
(`0799355e51f553b57a137e856f8f1f674bc286ceeebf2ceac53e064b1b133936`).
Do not re-save this file in a spreadsheet editor: that changes its binary hash
even if the cell values are unchanged.

**Output.** `out` is a new timestamped directory under `outputs/`. A custom
parent can be supplied, for example
`out = RUN_LMCCL('benchmark', fullfile(tempdir,'lmcclexperiment'));`.
The benchmark uses three grouped inner folds, nested selection during
calibration (three folds for both calibration and selection), a maximum SHAP
background of 64 training rows per outer fold and a batch limit of 20,000 rows.
For predictive performance, use the 3,160 out-of-fold rows in
`Verified_Test_Predictions.xlsx` (316 for LMCCL alone) and the pooled metrics
in `Publication_Tables.xlsx`, not predictions from `models/Final_Models.mat`.
The benchmark also writes `SHAP_Analysis.xlsx`, figure plot data, figure files
and a machine-readable `audit/Export_manifest.json`. Run times, timestamps,
filesystem paths and exported graphics can differ across machines.
