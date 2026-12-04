# Early Prediction and Evidence-Grounded LLM Explanation of Geometric Hook-Path Efficiency from Partial Human-Operated Tower-Crane Simulator Trajectories

## 1. Repository Overview

This repository accompanies the research paper **Early Prediction and Evidence-Grounded LLM Explanation of Geometric Hook-Path Efficiency from Partial Human-Operated Tower-Crane Simulator Trajectories**.

The repository provides Jupyter notebooks for processing human-operated tower-crane simulator trajectory logs, benchmarking machine-learning models for early prediction of geometric hook-path efficiency, validating predictive performance, analysing feature contributions, and generating evidence-grounded explanations using a large language model (LLM).

The research workflow investigates the extent to which partial trajectory observations can support early efficiency prediction and how model-derived evidence can support interpretable explanations of predicted operational performance.

## 2. Research Objectives

- Process and restructure raw tower-crane simulator trajectory logs.
- Evaluate early prediction of geometric hook-path efficiency using partial trajectories.
- Compare baseline, linear, kernel-based, tree-based, boosting and foundation-model approaches for tabular prediction.
- Validate CatBoost predictive performance and examine feature contributions using SHAP.
- Investigate Qwen-based explanations using evidence from the predictive modelling pipeline.
- Support reproducibility and reuse of the research methodology.

## 3. Repository Structure and Execution Order

The following table describes the recommended execution sequence. Notebook descriptions are based on their filenames; the notebook contents remain the authoritative source for implementation details.

| Step | Notebook | Purpose |
|---|---|---|
| 1 | `01_Load_and_Reshape_Raw_Logs (2).ipynb` | Load and restructure raw simulator logs for subsequent analysis. |
| 2 | `01_Baselines.ipynb` | Establish baseline prediction performance. |
| 3 | `02_Ridge_ElasticNet.ipynb` | Evaluate Ridge and Elastic Net regression. |
| 4 | `03_RBF_SVR.ipynb` | Evaluate support vector regression with a radial basis function kernel. |
| 5 | `04_ExtraTrees.ipynb` | Evaluate the Extremely Randomized Trees approach. |
| 6 | `05_XGBoost.ipynb` | Evaluate XGBoost predictive performance. |
| 7 | `06_CatBoost.ipynb` | Evaluate CatBoost predictive performance. |
| 8 | `07_TabPFN.ipynb` | Evaluate the TabPFN tabular foundation-model approach. |
| 9 | `08_Phase1_Leaderboard.ipynb` | Consolidate and compare Phase 1 model performance. |
| 10 | `09_Phase2_CatBoost_Validation (1).ipynb` | Perform further validation of the CatBoost model. |
| 11 | `10_LOSO_SHAP_CatBoost_5s (1).ipynb` | Conduct leave-one-subject-out (LOSO) analysis and SHAP-based interpretation for the indicated five-second setting. |
| 12 | `11_Check_LLM_Environment (1).ipynb` | Check the software environment required for LLM experiments. |
| 13 | `12_Qwen_Ollama_Final_Experiment (1).ipynb` | Execute the Qwen-based experiment through Ollama. |
| 14 | `13_Qwen_Grounded_Explanation_V2 (1).ipynb` | Investigate evidence-grounded Qwen explanations using the revised explanation workflow. |

The final two notebook names are reconstructed from the visible, truncated filenames. Verify them against the deposited files. Numeric prefixes are retained as supplied; the log-preprocessing notebook should be executed before the baseline notebook.

## 4. Research Workflow


Raw tower-crane simulator trajectory logs
                  |
        Data loading and restructuring
                  |
       Partial-trajectory representation
                  |
       Phase 1: predictive benchmarking
                  |
    Baselines / Ridge / Elastic Net / RBF-SVR
    Extra Trees / XGBoost / CatBoost / TabPFN
                  |
          Comparative leaderboard
                  |
       Phase 2: CatBoost validation
                  |
          LOSO and SHAP analysis
                  |
        Model-derived evidence
                  |
         Qwen LLM via Ollama
                  |
       Evidence-grounded explanations

The geometric hook-path efficiency definition, observation-window construction, feature engineering, model configurations, evaluation metrics, validation strategy and explanation protocol should be interpreted according to the associated manuscript and corresponding notebooks.

## 5. Software Requirements

The notebooks are designed for execution in a Python/Jupyter environment. Based on the included methods, the following packages are expected to be relevant:

- Python 3
- Jupyter Notebook or JupyterLab
- NumPy and pandas
- scikit-learn
- XGBoost
- CatBoost
- TabPFN and its required dependencies
- SHAP
- Matplotlib (if required for visualisation)
- Ollama and the Qwen model specified in the LLM notebooks

Exact package versions, Python version, hardware requirements, model identifiers and runtime configurations must be checked against the original experimental environment and notebook imports. The following commands provide an illustrative starting environment, not a verified reproduction of the original environment:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on Linux/macOS:

```bash
source .venv/bin/activate
```

Install common dependencies:

```bash
python -m pip install jupyterlab numpy pandas scikit-learn matplotlib xgboost catboost shap tabpfn
```

Install Ollama separately from https://ollama.com/ and obtain the exact Qwen model specified in the experimental notebooks. TabPFN may require additional setup, compatible hardware, or model-access permissions depending on the version used.

## 6. Instructions for Reproducing the Analysis

1. Download and extract the repository materials from Mendeley Data.
2. Obtain the corresponding trajectory dataset and preserve its original file structure.
3. Configure the Python environment and install the required dependencies.
4. Launch JupyterLab using `jupyter lab`.
5. Open the log-loading notebook and configure any local input and output paths.
6. Execute the preprocessing notebook before running the predictive modelling notebooks.
7. Run the Phase 1 notebooks and generate the comparative leaderboard.
8. Execute Phase 2 CatBoost validation and LOSO-SHAP analysis.
9. Configure Ollama and the specified Qwen model, then execute the LLM environment-check notebook.
10. Run the final Qwen experiment and evidence-grounded explanation notebooks.

Execute each notebook from top to bottom. Inspect its configuration cells and required intermediate files before proceeding to the next stage. Preserve original experimental settings when reproducing the manuscript results.

## 7. Input Data and Expected Outputs

### Input data

The primary input consists of trajectory logs collected from human-operated tower-crane simulation. Consult the dataset documentation and preprocessing notebook for the required file format, column names, measurement units, participant identifiers, sampling characteristics and directory structure.

### Expected outputs

Depending on the notebook configuration, the workflow is intended to produce:

- Restructured trajectory data and partial-trajectory representations.
- Baseline and machine-learning prediction results.
- Comparative model-performance summaries.
- CatBoost validation results.
- LOSO evaluation and SHAP feature-attribution results.
- Qwen-generated outputs and evidence-grounded explanations.

Exact output filenames, formats and storage locations are defined by the notebooks.

## 8. Reproducibility and Interpretation

- Preserve participant-level separation during model evaluation where specified by the study protocol.
- Ensure that prediction inputs contain only information available within the designated observation window; future trajectory information must not leak into early-prediction features.
- Retain the original random seeds, preprocessing rules, model hyperparameters and validation settings where provided.
- Record package versions, hardware configuration, Qwen model identifier and generation parameters when repeating experiments.
- Treat SHAP values as model-specific feature attributions, not evidence of causal relationships.
- Assess LLM explanations against their supplied evidence; generated text does not independently establish the validity of a prediction or a causal mechanism.

The workflow is intended for research on simulator-derived operational trajectories. It is not a certified real-time crane control or safety-assessment system.

## 9. Data and Code Availability

Research repository platform: **Mendeley Data** (https://data.mendeley.com/10.17632/npvyrh4hbf.2).

The deposited notebooks are intended to support reproduction and further investigation of the associated research. Refer to the Mendeley Data record for the definitive list of included datasets, code files, supplementary materials, version information, access conditions and repository DOI.

## 10. Citation

If you use these notebooks, methodology or associated data in academic research, please cite both the associated research paper and the Mendeley Data repository record.

**Associated research paper:**

*Early Prediction and Evidence-Grounded LLM Explanation of Geometric Hook-Path Efficiency from Partial Human-Operated Tower-Crane Simulator Trajectories.*

**Research code and supplementary materials:**

*Early Prediction and Evidence-Grounded LLM Explanation of Geometric Hook-Path Efficiency from Partial Human-Operated Tower-Crane Simulator Trajectories.* Mendeley Data.

Use the official author list, publication year, version and DOI from the respective published records.

## 11. License and Contact

Reuse of the deposited materials is subject to the license and access conditions stated in the Mendeley Data repository record. Third-party software and model dependencies remain subject to their respective licenses.

For questions regarding the methodology, implementation or reproducibility of the experiments, please contact the corresponding author identified in the associated research paper or repository record.
