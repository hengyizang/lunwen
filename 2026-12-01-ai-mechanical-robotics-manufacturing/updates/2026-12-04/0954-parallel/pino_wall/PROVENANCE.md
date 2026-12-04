# Provenance — PINO wall-thermal replication package v1.2.0

## Identity and version chronology

- Authors: **Muhammad Akbar Khan, Fahim Raees, and Ubaida Fatima**.
- Paper: **“A Physics-Informed Neural Operator for Thermal Ranking of Low-Cost Wall Materials in Hot-Dry Climates.”**
- Paper record: <https://arxiv.org/abs/2607.25668>, arXiv:2607.25668 v1, first submitted **2026-07-28**; arXiv DOI <https://doi.org/10.48550/arXiv.2607.25668>. It remains a preprint/manuscript under review and is not recorded here as a published Scientific Reports article.
- Data concept DOI: <https://doi.org/10.5281/zenodo.21311299>.
- Version-specific records: v1.0.0 <https://doi.org/10.5281/zenodo.21311300> (2026-07-11); v1.1.0 <https://doi.org/10.5281/zenodo.21454271> (2026-07-20); substantive v1.2.0 <https://doi.org/10.5281/zenodo.23100380> (**2026-10-02**).
- The paper names v1.1.0, whereas the concept DOI now resolves to v1.2.0. Paper date and data version are therefore kept separate.
- License source: the v1.2.0 Zenodo metadata states **MIT License**, and the same MIT text is retained as `LICENSE_upstream`.

## Official package and original data

- v1.2.0 is one **80,450,354-byte ZIP**, Zenodo MD5 `df9f51c8647092c11b3bff452eca99c3`; independently calculated ZIP SHA-256 `f139e37c5344f2fd7b3fbd8d25d4944e0c127591c188a09f91d7372f2a3ad95e`.
- The archive expands to 79 entries and 83,674,608 bytes. `archive_inventory.csv` records every member, compressed/uncompressed byte count and CRC32.
- Original `sindh_dataset_diurnal.npz`: **34,674,686 bytes**, SHA-256 `343c1c2e08a55d703a7eb616ad7f1bc8563aeb9b6423e3a756d6ef99aa228a28`.
- Original arrays: `mu` 1500×9 float32; `T_field` 1500×65×121 K; `J_series` 1500×121 K; `J_peak` 1500 values in K; `time_lag_h` in hours; dimensionless `decrement`; `periodicity_K` in K; `x_grid` 65 positions in metres; `t_save` 121 times in seconds.
- Each case is a five-day Crank–Nicolson run with the final periodic day stored. The nine inputs are dry conductivity, density, heat capacity, moisture coefficient, wall thickness, initial moisture, maximum outdoor temperature, indoor temperature and peak solar irradiance.

## Split and AI experiment

- The archived notebook sets NumPy seed `0`, permutes all 1,500 rows, then fixes **1,200 train / 150 validation / 150 held-out test**. Normalization statistics use train rows only.
- The model is a width-32, four-layer FNO backbone. The PINO adds a temperature-equation residual; the data-only FNO is the matched baseline.
- Three model/data-subset seeds and seven training sizes are evaluated: 50, 100, 150, 300, 500, 600 and 1,200. Within each seed, subsets are nested using `default_rng(1000 + seed)`.
- Representative median-seed held-out metrics:
  - FNO: field RMSE `0.174 K`, relative L2 `5.20e-4`, peak-inner-surface-temperature MAE `0.223 K`, max error `1.44 K`, R2 `0.9955`.
  - PINO: field RMSE `0.175 K`, relative L2 `5.11e-4`, peak-temperature MAE `0.167 K`, max error `0.83 K`, R2 `0.9976`.
- For N≥100, PINO wins all 18 paired seed/size comparisons on peak-temperature MAE; pooled reduction is 23% (95% CI 19–28%). At N=50, PINO is worse, so that negative result is retained.

## Reproducibility and risks

- v1.2.0 supplies complete notebooks, requirements, official result CSVs, exact-solution verification, and representative FNO/PINO weights. The upstream README estimates about 20 minutes with cached models or about 8 hours to retrain on a T4 GPU.
- Production FDM resolution differs from the exact periodic solution by 0.65 mK; the median discrepancy across all 1,500 cases is 0.64 mK.
- The row-random split is interpolation inside one synthetic LHS box and one 1-D wall formulation; there is no material-family or climate-region holdout.
- The representative seed is explicitly selected as the median **test-error** seed for both models. Its single-run test result therefore has mild test-selection bias; the three-seed aggregates are safer.
- For this linear problem the exact solution is faster than the PINO, so the study is evidence for data efficiency and extensibility rather than runtime superiority.

## Files retained here

- `zenodo_api_v1.2.0.json` and `zenodo_versions.json`: fixed official API records.
- `README_upstream_v1.2.0.md` and `LICENSE_upstream`: official package documentation and license.
- `archive_inventory.csv`: all v1.2.0 archive members.
- `official_results/`: upstream surrogate and solver-verification tables.
- `representative_seed0_20.npz`: all fields for the first 10 train, five validation and five test rows under the official seed-0 split; `representative_seed0_20.csv` preserves source row IDs and split labels.
- `extract_representative.py`: deterministic extraction from the original NPZ. `representative_manifest.csv` records source archive/member and SHA-256.

