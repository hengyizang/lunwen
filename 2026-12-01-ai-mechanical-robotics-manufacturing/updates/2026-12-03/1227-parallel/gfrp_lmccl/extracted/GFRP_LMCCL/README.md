# Single-bolt pultruded GFRP connections: specimen data and LMCCL code

This collection pairs the authors’ experimental records with the MATLAB analysis used to estimate ultimate load and classify the observed layer-level damage in single-bolt pultruded glass fibre-reinforced polymer (GFRP) connections. It covers unstrengthened coupons and coupons reinforced on both faces with bonded glass-fibre sheets. The specimens were tested in three previously reported campaigns; the LMCCL study did not conduct new tests.

## Which file should I use?

| Purpose | Start here |
| --- | --- |
| Inspect the original reported observations, including repeated records | `data/raw/` |
| Join a source row to the curated specimen used for analysis | `data/source_row_audit.csv`; see `data/README.md` for the field dictionary and MATLAB reconstruction command |
| Reproduce the model with the fixed inputs and folds | `data/processed/GFRP_frozen.xlsx` and `matlab/RUN_LMCCL.m` |
| Compare a result with the authors’ completed MATLAB run | `reference/README.md`, the saved CSV files, and `matlab/CHECK_REFERENCE.m` |
| Find the role of an individual file | `FILE_INVENTORY.tsv` |
| Verify the files after download | `SHA256SUMS.txt` (relative paths; excludes itself) |

## Why the record counts differ

The four source articles report 348 observations in total. Twenty-eight tests were reported in both parts of the first campaign and were already consolidated in the authors’ input worksheet. Among the remaining 320 specimen records, four unstrengthened control observations reappeared in the stacking-sequence campaign. Counting each physical test once gives **316 specimens in 91 nominal configurations**, across two base profiles (C100B and C150). Blank separator rows are not observations. Do not train on the raw records as if they were independent tests.

The two response variables are measured ultimate load (kN) and the post-test failure mode (seven possible layer-level damage signatures). A configuration groups nominally equivalent specimens; it is not the ID of an individual test. All replicates of a configuration belong to one of five fixed outer folds. Configuration, replicate and campaign identifiers and post-test information must not be used as pre-test predictors.

## Run the MATLAB analysis

Extract the entire archive into a writable directory. In MATLAB, set the Current Folder to the extracted **GFRP_LMCCL** folder. Add the path once, then choose the check or run you need:

```matlab
addpath('matlab');
report = CHECK_REFERENCE();    % check the published values without fitting a model
out = RUN_LMCCL('smoke');       % short installation check, not publication evidence
out = RUN_LMCCL();              % full proposed LMCCL procedure only
out = RUN_LMCCL('benchmark');   % full comparison on the ten published model families
```

The reported full analysis used MATLAB R2024b Update 6 and a configuration-disjoint nested validation protocol. The full comparison uses Statistics and Machine Learning Toolbox. See `matlab/README_MODEL.md` for the requirements of each run mode and the outputs. After a full run, use `CHECK_REFERENCE(fullfile(out,'Verified_Test_Predictions.xlsx'))` to compare new LMCCL predictions with the archived predictions by specimen ID. Model fitting writes to an output directory; never use the raw or reference-data directories as output destinations. The archived reference predictions are out-of-fold estimates, not predictions from the model fitted on the complete dataset.

**Checks on the published run.** Across the 316 held-out specimens, the proposed LMCCL gave a load MAE of 1.702 kN, RMSE of 2.288 kN and 274 correct mode assignments. MAE and RMSE weight specimens equally here; training weights and grouped resampling serve different purposes. These values are reference checks for this database, not performance guarantees for another laboratory, laminate or connection geometry. The archive includes small reference tables instead of previously fitted model binaries or a duplicate image gallery.

## Experimental sources

The DOIs below identify the **source articles**, not this data deposit.

1. *Improving the shear strength of bolted connections in pultruded GFRP using glass fiber sheets*. Composite Structures 255 (2021), 112896. https://doi.org/10.1016/j.compstruct.2020.112896
2. *On the strengthening of pultruded GFRP connections using glass fiber sheets: A study on the influence of bolt diameter*. Applied Composite Materials 29 (2022), 651–681. https://doi.org/10.1007/s10443-021-09972-1
3. *The effects of glass fiber sheet lamination on the connection strength of single-bolted pultruded glass fiber reinforced polymer profiles*. Journal of Composite Materials 57 (2023), 3257–3277. https://doi.org/10.1177/00219983231184732
4. *Pin-bearing connection strength of single-bolted pultruded glass fiber-reinforced polymer profiles strengthened by glass fiber sheet*. Polymer Composites 43 (2022), 5011–5030. https://doi.org/10.1002/pc.26774
