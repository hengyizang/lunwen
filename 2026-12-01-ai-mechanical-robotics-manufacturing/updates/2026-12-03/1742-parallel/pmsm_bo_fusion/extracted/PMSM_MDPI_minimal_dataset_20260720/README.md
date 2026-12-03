# Minimal Dataset for MDPI Machines Submission

This supplementary package contains the minimal dataset and supporting materials for the manuscript on channel-selective physics-data fusion for PMSM fault-severity estimation.

## Recommended data availability statement

The minimal dataset supporting the central findings of this study is provided as Supplementary Material. Additional full simulation artifacts, trained checkpoints, and auxiliary rerun outputs are available from the corresponding author upon reasonable request.

## Contents

- `processed_data/manuscript_tables/`: CSV exports of the numerical values reported in Tables 1-8.
- `processed_data/figure_data/`: CSV values used to support Figures 4-7 and the channel-wise/identifiability claims.
- `sample_raw_data/`: representative MATLAB `.mat` files for the ideal v2 train/validation/test buckets and the coupled-fault test bucket.
- `simulation_metadata/`: simulation protocol notes and verification logs.
- `reproducibility_code/`: selected MATLAB and Python scripts used to generate, convert, train, evaluate, or audit the reported data.
- `source_logs/`: model-evaluation logs and project notes used as traceable evidence for the reported metrics.
- `figure_sources/`: final vector/PDF figures and local figure-generation/audit scripts.
- `metadata/data_dictionary.csv`: definitions of key variables, units, and bucket names.
- `manifest_files.csv`: file inventory with SHA-256 checksums.

## Dataset context

The raw data are numerical MATLAB/Simulink-style PMSM simulations. Each paired sample uses a healthy reference window and a diagnostic window. The diagnostic targets are normalized fault severities for stator-resistance degradation (`eps_R`) and permanent-magnet flux weakening (`eps_psi`). The main reported metric is mean absolute error (MAE), with total MAE defined as `0.5*(MAE_R + MAE_psi)`.

## Reproducibility notes

The package is intentionally minimal. It does not include full model checkpoints or every generated non-ideal `.mat` dataset because those files are large and not necessary for verifying the central numerical claims. The included CSV files, logs, scripts, and representative raw `.mat` files are sufficient to check the manuscript tables, verify the main plotted values, and reproduce the data-generation/evaluation workflow at a practical level.

Package build date: 2026-07-20T00:27:24

Missing optional files during packaging: 0
