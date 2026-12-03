# Dataset and Code for: Data-Driven Machine Learning for Uncertainty-Aware Strength Modeling in FDM Additive Manufacturing: A Probabilistic Framework for Reliability-Based Process Optimization of PETG Parts

This repository accompanies the JMMP manuscript on probabilistic uncertainty
quantification (UQ) of ultimate tensile strength (UTS) in fused deposition
modeling (FDM) 3D printing. It contains the experimental dataset, the model
training scripts, and representative build files needed to reproduce the
reported results.

License: CC BY 4.0 (recommended for this deposit).

## Contents

| File | Description | Size / MD5 |
|---|---|---|
| `Raw-Data-Set.xlsx` | Main experimental dataset: 333 tensile-test rows (111 print conditions x 3 replicates), 15 columns (`Exp`, `UTS`, `OR`, `SP`, `IP`, `NT`, `LH`, `LW`, `WL`, `SL`, `ID`, `VW`, `VI`, `VS`, `FL`) | 32 KB / `45e5fc671c46ce6449765886ccc9c8df` |
| `1-MCD-OR.py` | Stage-1 model: Monte Carlo dropout network (orientation-specific) | 60 KB |
| `2-MDN-OR.py` | Stage-1 model: mixture density network (orientation-specific) | 52 KB |
| `3-PNN-OR.py` | Stage-1 model: probabilistic neural network (orientation-specific) | 52 KB |
| `4-QLGBM-OR.py` | Stage-1 model: quantile LightGBM (quantiles 0.05, 0.50, 0.95; orientation-specific) | 28 KB |
| `5-QRF-OR.py` | Stage-1 model: quantile random forest (orientation-specific) | 32 KB |
| `6-QXB-OR.py` | Stage-1 model: quantile XGBoost (quantiles 0.05, 0.50, 0.95; orientation-specific) | 32 KB |
| `7-MDN-UF.py` | Unified mixture density network across all orientations | 56 KB |
| `8-MDN-Ablation-FL-UF.py` | Filament-length (FL) ablation study for the unified MDN (full vs no-FL, 111-fold) | 60 KB |
| `L27.6.3mf` | Example build file (3D Manufacturing Format), print orientation X, median UTS of the X block | 24 KB / `7e8e628a74c0e9e1d90ef36b328b66a4` |
| `L27.16.3mf` | Example build file, print orientation Y, median UTS of the Y block | 24 KB / `6f06a60399bf9765648f0df71855c7fc` |
| `L27.27.3mf` | Example build file, print orientation Z, median UTS of the Z block | 21 KB / `818bff1af1ca51bf107533919f326a49` |
| `README.md` | This file | - |
| `Data-Availability-Statement.md` | Copy-paste statement for the manuscript | - |

Filename convention: `-OR` means orientation-specific (one model trained per
print orientation X, Y, Z); `-UF` means unified (a single model trained across
all orientations).

## Dataset notes

- Each `Exp` ID (1 to 111) is one unique print-setting combination, tested with
  3 mechanical-test replicates (333 rows total).
- `OR` (print orientation: X=flat, Y=edge, Z=upright) is used only for grouping
  and splitting. It is never passed to any model as an input feature.
- `SP` and `IP` are categorical (one-hot encoded in the scripts); the remaining
  settings are numeric. `FL` (filament length from the slicing software) is
  deterministic given the settings and is the ablated feature in
  `8-MDN-Ablation-FL-UF.py`.
- Orientation counts are balanced: 37 conditions each for X, Y, and Z.

## Build files (.3mf) notes

- The three `.3mf` files are representative examples, one per orientation,
  selected as the median-UTS run of each Taguchi L27 orientation block
  (X: runs L27.1-9, Y: runs L27.10-18, Z: runs L27.19-27).
- All remaining print conditions are fully specified by the parameter columns
  in `Raw-Data-Set.xlsx`; no additional build files are required to reproduce
  the models.

## Reproducibility

- Validation protocol: leave-one-group-out cross-validation grouped by `Exp`
  (111 folds, i.e. leave-one-experiment-out), so all 3 replicates of a held-out
  condition are excluded from training in each fold.
- Each script reads `Raw-Data-Set.xlsx` from its own folder and writes its
  outputs (metrics, out-of-fold predictions, tuned hyperparameters) next to it.
- Software: Python 3.9+, numpy, pandas, scikit-learn, torch, optuna, xgboost,
  lightgbm, quantile-forest, joblib, scipy. Exact statistical results may vary
  slightly across library versions and hardware (GPU nondeterminism).

## Citation

After depositing on Zenodo, cite the issued DOI (see
`Data-Availability-Statement.md` for the manuscript wording).
