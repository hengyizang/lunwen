# Code and analysis for "Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing"

Md Mohsin Uddin Fahim, Md Abubakar Siddique, Sonia M. Pol and Amit J. Lopes, The University of Texas at El Paso.
Companion archive to the article in *Information* (MDPI), manuscript information-4683372. Version 1.3, November 2026 (revision after peer review).

This archive contains the complete code of the system and baselines with its full git history, the frozen prompts, the evaluation and statistics code, the case-level results behind every number in the article and its supplementary tables, and the scripts that reproduce the post-hoc analyses. The raw vibration datasets are not redistributed (see "Data").

## What is new in version 1.3

| Path | What it is | Used for |
| --- | --- | --- |
| `code/` | Code at commit b6dcc6a (system v1.3): adds B3-rules, one ReAct agent under the rules of the multi-agent system (`src/afd/agents/single_rules.py`, prompts `prompts/v1_rules`, notebook `08_b3_rules.ipynb`, tests `tests/test_single_rules.py`). All other systems are unchanged, which `FROZEN.json` verifies. | Tables 4, 5; Table S19 |
| `code/agentic-fault-diagnosis.gitbundle` | Full git history (`git clone agentic-fault-diagnosis.gitbundle afd`), so every commit cited in the article can be checked | Data Availability Statement |
| `results/b3_rules_test13/` | Run records of B3-rules with Qwen3-8B on all 360 test cases (run tag `test13`): reports, every model reply, every tool call | Section 5.1; Table S19 |
| `results/revision2/b3_rules/` | `analyse.py` and its outputs: metrics, bearing-level bootstrap, McNemar and GEE comparisons | Section 5.1; Table S19 |
| `results/revision2/cost/` | `cost_scenarios.py` and its outputs: bearing-level bootstrap intervals of expected cost, 580 cost scenarios | Section 5.1; Table 6; Tables S15, S16 |
| `results/revision2/checker_filter/` | `checker_filter.py` and its outputs: the statement checker applied as a filter to the 100 audited reports | Section 5.2; Table S17 |
| `results/revision2/expert_validation/` | Anonymised ratings of 80 statements by two independent industry experts, the stratified sample, the blank rating workbook with its instructions and examples, the statement key, and `two.py` (inter-rater kappa; checker precision and recall against the expert consensus) | Sections 4.5, 5.2; Table S18 |

Each script in `results/revision2/` runs from its own folder (`python <script>.py`) and reads only files in this archive.

## Contents from earlier versions

| Path | What it is | Used for |
| --- | --- | --- |
| `code/FROZEN.json` | SHA-256 hashes of all source files and prompts; the code refuses to run test cases if they change | Freeze before testing |
| `results/phase5/all_cases.csv` | One row per system, model and test case (16 runs) with prediction, correctness, action, cost, escalation, tokens and grounding | Tables 5–8, Figures 3–9 |
| `results/phase5/E1_*.csv` … `E6_*.csv` | Aggregated results of experiments E1–E6 | Sections 5.1–5.5 |
| `results/phase5/manual_audit_sheet.csv` | Evidence statements of the 100 randomly drawn MAS reports with the tool outputs they cite | Table 7 |
| `results/revision/` | Rules-only pipeline, escalation by condition, bearing-level statistics, threshold sensitivity, statement check | Sections 5.1, 5.3–5.5; Tables S9, S10 |
| `results/checker_sensitivity/` | Sensitivity of the automatic statement checker | Table S14 |
| `results/granite_rerun/` | Run records of the Granite 3.3 8B multi-agent rerun (system v1.2, run tag `test12`) | Section 5.4; Table S7 |
| `figures/` | Figures 1–10; `make_fig8.py` redraws Figure 8 | Figures |

The full run logs of the main experiments, the case manifest and the CNN checkpoints are in `afd-zenodo-v1.2-runs.zip` of version 1.2 of this record.

## Data

The study uses two public datasets, which must be downloaded from their providers under their own terms: the Paderborn University bearing dataset (Lessmeier et al., 2016) and the XJTU-SY rolling bearing dataset (Wang et al., 2020). `code/notebooks/01_data_pipeline.ipynb` downloads both and rebuilds the bearing-level split and the 360 test cases.

## Reproducing the results

1. `code/notebooks/00_colab_setup.ipynb` installs the requirements and runs the tests.
2. `01_data_pipeline` builds the data and cases; `02_tools` trains the CNN; `03_baselines` runs B0 and B1.
3. `05_experiments` runs B2, B3, the MAS and the ablations; `08_b3_rules` runs B3-rules (one NVIDIA A100; Qwen3-8B, Qwen3-14B, Granite 3.3 8B Instruct, 4-bit NF4, greedy decoding).
4. `06_analysis` and `07_revision` produce `results/phase5` and `results/revision` (CPU only); the scripts in `results/revision2/` produce the revision analyses.

## Versions

| Version | Commit | FROZEN.json SHA-256 | Used for |
| --- | --- | --- | --- |
| v1.1 | 48e00d7b384780a36ab3ec2aa6a51cb5e7e5a485 | c76eff0d0bc821a3b80c493ed75779459934eace03c40f46ff5489ff8050b808 | All main test runs |
| v1.2 | 3388991127b393ecfa7159921c2974b59aa18519 | 33f7da1f7519f6d3b9eeae17c9fdef973e7d2836c112337ba0c6f5231c03f9d7 | Granite multi-agent rerun (`test12`); parser change only |
| v1.3 | b6dcc6a35307601bd8583a959769eda03413445b | 72f6cb2d44d019e2fd6f380b18a960fcc7eae36dc13665f94ed84b7284e4efa2 | B3-rules (`test13`), added after review |

`config.yaml` has SHA-256 9e96a398429585969290aaebcee0379ea9a70a682f4cc61b5067138eea5ace85 in all three versions. v1.2 and v1.3 are documented deviations from the frozen protocol; their results are exploratory.

## Note on AI assistance

Generative AI (Claude, Anthropic) assisted in writing the experiment and analysis code. All code was tested and all results were computed from the logged runs.

## Licence

Code: MIT License (`LICENSE`). Results, tables and figures: Creative Commons Attribution 4.0 International (CC BY 4.0).

## Citation

Please cite the article and this archive (see `CITATION.cff`).
