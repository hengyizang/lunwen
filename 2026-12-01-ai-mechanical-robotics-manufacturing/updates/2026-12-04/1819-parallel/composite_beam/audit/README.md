# Dataset and Code for: Lateral-Torsional Buckling of Composite Beams: A Mechanics-Informed Machine Learning Surrogate and Closed-Form Design Equations

Supporting dataset, trained models, and Python code for the manuscript submitted to
Results in Engineering (Ms. No. RINENG-D-26-26016).

## Folder structure

### code/
- `generate_10k_data.py` -- generates the 10,000-sample synthetic beam dataset (6 canonical stacking families)
- `clt_engine.py` -- Classical Lamination Theory (CLT) homogenization engine used by the data generator
- `feature_engineering.py` -- builds the 4 feature-set variants used in the leakage ablation study (pure, mechanics-informed/physics, angles-only, invariants-without-geometry)
- `train_and_tune_models.py` -- original fixed-hyperparameter training script (no cross-validated search; kept for transparency/reproducibility of the issue raised in peer review and resolved in the revised manuscript)
- `train_and_tune_models_v2.py` -- current training script: real hyperparameter search (RandomizedSearchCV, 5-fold cross-validation, stratified train/test split by stacking family and material) for 5 algorithms (XGBoost, LightGBM, Random Forest, SVR, Deep ANN); also persists the fitted models saved in `models/`
- `ablation_leakage_study.py` -- leakage ablation study isolating the predictive contribution of geometry (span, height) versus CLT stiffness invariants
- `derive_design_equation.py` -- closed-form design-equation correction-factor derivation, fitted against the 10 physical benchmark specimens
- `explainable_ai.py` -- SHAP feature importance and permutation-importance cross-check
- `benchmark_experimental.py` -- blind experimental benchmark comparison against 10 physically tested composite beams
- `verify_specimens.py` -- verifies the experimental specimen data against the original source (Bani Hani et al., 2024) and generates `data/experimental_benchmark.csv`
- `plot_separated_suites.py` -- generates the main results figures used in the manuscript

Run order to reproduce the full pipeline from scratch: `generate_10k_data.py` -> `train_and_tune_models_v2.py` -> `ablation_leakage_study.py` -> `explainable_ai.py` -> `verify_specimens.py` -> `benchmark_experimental.py` -> `derive_design_equation.py`. All scripts expect to be run from a working directory containing `data/` and `models/` subfolders (as provided in this release).

### data/
- `dataset_10000_LTB.csv` -- the 10,000-sample synthetic dataset
- `bani_hani_tables.json` -- experimental reference data extracted from Bani Hani et al. (2024)
- `ablation_leakage_results.csv` -- leakage ablation study results
- `experimental_benchmark.csv`, `experimental_ml_benchmark.csv` -- experimental benchmark comparison results
- `clt_feature_correlation_matrix.csv` -- Pearson correlation matrix among CLT-derived features
- `design_equation_fit_results.json` -- closed-form design-equation fit results
- `shap_vs_permutation_importance.csv` -- SHAP vs. permutation-importance ranking comparison
- `train_and_tune_v2_best_params.json`, `train_and_tune_v2_results.csv` -- selected hyperparameters and final test-set metrics per model

### models/
Trained model files (Python pickle format), one per algorithm x feature-mode combination, fitted with the hyperparameters selected by `train_and_tune_models_v2.py`:
`physics_XGBoost.pkl`, `physics_LightGBM.pkl`, `physics_Random_Forest.pkl`, `physics_Support_Vector_Regressor.pkl`, `physics_Deep_ANN_MLP.pkl`, `pure_XGBoost.pkl`, `pure_LightGBM.pkl`, `pure_Random_Forest.pkl`, `pure_Support_Vector_Regressor.pkl`, `pure_Deep_ANN_MLP.pkl`

To load a model in Python: `import pickle; model = pickle.load(open("models/physics_XGBoost.pkl", "rb"))`

## Requirements
Python 3.x with: numpy, pandas, scikit-learn, xgboost, lightgbm, shap, scipy, matplotlib, seaborn.

## Citation
If you use this dataset or code, please cite the associated manuscript (citation details to be added upon publication).
