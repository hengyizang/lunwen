# BLDC-LSEC v1 candidate increment

## Decision

Promote as a **dataset entry with a newly executed AI baseline**, not as an AI paper. The official release itself contains signal-processing validation but no reported ML result; the grouped baseline in `baseline/` closes that previously documented gap without claiming publication-author endorsement.

## Official identity and access

- Dataset: Gedeon Dianda, *BLDC_LSEC_Dataset_v1*, Mendeley Data v1, DOI `10.17632/gphc6wy6p5.1`; first published 2026-12-01.
- Scope: 192 physical BLDC-drive runs across 41 no-load, 91 generator-loaded, and 60 PI-controller runs; official ZIP 8,166,135,697 bytes (Mendeley UI: 7.61 GB).
- Data licence: CC BY 4.0. Official ZIP SHA-256: `a31f3e2284ce5d687efc1d58e86dc1c02564c1c04e7ab63abc77378e17cd650b`.
- Companion software: *BLDC-LSEC acquisition and analysis code* v1.0.0, DOI `10.5281/zenodo.24649878`, published 2026-11-29, MIT licence; code ZIP SHA-256 recorded in this package's `SHA256SUMS.txt`.
- Official data page: <https://doi.org/10.17632/gphc6wy6p5.1>
- Official code page: <https://doi.org/10.5281/zenodo.24649878>

## Extracted representative data

Because the official archive is 8.17 GB, this candidate uses HTTP byte ranges to extract only seven root-level documentation/summary files from the original ZIP: README, data dictionary, run index, run metrics, PI conditions, file manifest, and the archive's checksum catalogue. These files total 269,860 bytes and cover all 192 runs at run-summary level. Their locally computed SHA-256 values match the official `catalog_sha256.txt` entries.

The raw time series remain at the official Mendeley endpoint and are not claimed to be covered by this representative extraction.

## AI experiment and split

Task: estimate independent quadrature-encoder middle-window speed from controller-side run summaries for the 91 generator-loaded hardware runs. The experimental unit is one run. All repeats of the same archived `condition` remain in the same fold under deterministic 5-fold `GroupKFold` (55 condition groups). Date, repeat, path, run ID, encoder target, and manually described outcome are excluded from features.

| Model | MAE rpm | RMSE rpm | R² |
|---|---:|---:|---:|
| Identity sensorless-feedback baseline | 115.2305 | 611.5443 | -17.1145 |
| Ridge | 8.2212 | 19.7385 | 0.9811 |
| ExtraTrees (500 trees, leaf >= 2, seed 42) | 9.1059 | 20.5939 | 0.9795 |

The large identity-baseline error is driven by controller-feedback failures around stalls; it is not a general benchmark against waveform models. The grouped result tests interpolation to unseen command/load condition groups on one apparatus. It does not establish transfer to new motors, new campaigns, or raw-waveform diagnostic performance.

## Leakage and reproducibility audit

- Grouping prevents repeats of the same condition from crossing folds.
- Controller `feedback_middle_rpm` is an intended input and is separately exposed as the identity baseline; the independent encoder target never enters training features.
- Nearby command/load settings can occur in different folds, so this is condition interpolation, not harsh operating-regime extrapolation.
- All 91 runs come from one apparatus. Repeats are not independent machines.
- Re-run with `python run_grouped_baseline.py`; exact predictions, metrics, and split contract are retained.

