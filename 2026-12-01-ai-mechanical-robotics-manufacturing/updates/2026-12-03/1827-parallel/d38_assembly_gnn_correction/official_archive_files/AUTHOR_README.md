# GNN Assembly Line Delivery Risk — code and synthetic results

**Predicting delivery risk in mixed-model assembly lines with shared workers and tools: a graph neural network approach**

Mattia Gianassi, Davide Paolini, Leonardo Leoni, Filippo De Carlo, Mario Tucci

This package contains the code and the synthetic case study behind the manuscript with the
same title. The approach predicts, for every order of a make-to-order assembly shop where
several product models share workers and tools:

* the **median** lead time,
* the **90th percentile**, used as the delivery quote,
* the **tail average** (average lead time in the worst 10% of cases).

The approach has four phases (Figure 1 of the manuscript). A simulation model creates the
training data. A queueing estimate and a graph neural network (GNN) predict the three numbers.
A reliability check corrects the quotes and sends difficult configurations to extra simulation.
Finally, the predictions are used to compare delivery promises and management actions.

The package is meant to be read **side by side with the manuscript**. Every source file
opens with a block that names its phase and the related sections, equations, tables and
figures. Inside the files, blocks like the one below mark where each phase or step starts:

```python
# ######################################################################################
# PHASE 3 - STEP 3b: selective simulation. Difficulty score (Equation 8), unusualness
# (Equation 9) and weighted conformal rule (Section 5.4). ...
# ######################################################################################
```

Comments that start with a single `#` explain individual points.

---

## Contents

1. [What is included](#1-what-is-included)
2. [Quick start](#2-quick-start)
3. [Reproducing the synthetic study](#3-reproducing-the-synthetic-study)
4. [The four phases in the code](#4-the-four-phases-in-the-code)
5. [Equations and assumptions in the code](#5-equations-and-assumptions-in-the-code)
6. [Names in code and manuscript](#6-names-in-code-and-manuscript)
7. [Manuscript tables and figures](#7-manuscript-tables-and-figures)
8. [Result files](#8-result-files)
9. [Configuration files](#9-configuration-files)
10. [Folder layout](#10-folder-layout)
11. [Checks run on this package](#11-checks-run-on-this-package)
12. [Notes and limits](#12-notes-and-limits)
13. [License](#13-license)

---

## 1. What is included

| Included | Not included |
|---|---|
| Full source code of the method (simulation model, queueing estimate, graph, GNN, reliability check, decision assessment, benchmarks, statistics) | The industrial case: its data are covered by a non-disclosure agreement and cannot be shared |
| Scripts for every step of the synthetic study | The synthetic dataset file (about 220 MB); it is regenerated exactly by `scripts/generate_dataset.py` (Section 3) |
| `results_full/`: all outputs of the full synthetic campaign reported in the manuscript, including the three trained GNN models | |
| Unit tests and a two-minute smoke configuration | |

Everything in the manuscript that concerns the **synthetic configurations** can be checked
or reproduced with this package: the synthetic rows of Table 2, the synthetic columns of
Table 3, the synthetic panels of Figures 3, 6 and 7, and Figure 5. The industrial rows and
columns, Tables 4 and 5, Figures 4 and 8 and the industrial panels of Figure 9 come from the
industrial case and are not reproducible here. Section 7 lists every item.

---

## 2. Quick start

Requirements: Python 3.10 or later. Tested with Python 3.11 to 3.13 on CPU; no GPU needed.

```bash
python -m venv .venv
source .venv/bin/activate              # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

pytest                                 # unit tests, a few seconds
python run_demo.py --config configs/smoke.yaml --gate-bases 4 --with-data-efficiency
```

The smoke run goes through the whole pipeline in about two minutes on one CPU core and
writes `results_smoke/`. Its numbers are **not meaningful** (tiny shops, few runs, very short
training). It only shows that every phase runs.

To look at the published results without running anything, open `results_full/`
(Section 8). For example, the synthetic rows of Table 2 are in
`results_full/summary_metrics.csv`.

---

## 3. Reproducing the synthetic study

All commands are run from the package folder. The scripts add `src/` to the Python path,
so no installation of the package itself is needed.

```bash
# #### Verification of the simulation model (Section 4.8; Supplementary S8)
python scripts/validate_oracle.py        --config configs/full_experiment.yaml
python scripts/gate_resource_topology.py --config configs/full_experiment.yaml --bases 30

# #### PHASE 1: create the training data (Sections 4.2 and 5.1)
python scripts/generate_dataset.py --config configs/full_experiment.yaml

# #### PHASES 2-4 for the three test scenarios I, T and S (Sections 4.3-4.8 and 5.2-5.4)
python scripts/run_split.py --config configs/full_experiment.yaml --split interpolation
python scripts/run_split.py --config configs/full_experiment.yaml --split structural_ood
python scripts/run_split.py --config configs/full_experiment.yaml --split size_ood

# #### Figure 5: queueing estimate and amount of training data (Section 5.3)
python scripts/run_data_efficiency.py --config configs/full_experiment.yaml

# #### Summaries: Table 2, Figures 6 and 7, Table 3
python scripts/aggregate_results.py          --config configs/full_experiment.yaml
python scripts/ablation_vs_single_network.py --config configs/full_experiment.yaml
python scripts/analyze_levers.py             --config configs/full_experiment.yaml
python scripts/build_report.py               --config configs/full_experiment.yaml
```

`python run_demo.py --config configs/full_experiment.yaml --with-data-efficiency` runs the
same sequence in one command.

**Running time.** On the original workstation each scenario took 80 to 120 minutes, of
which 35 to 50 minutes were GNN training (see `results_full/manifest_*.json`). Dataset
generation takes several hours; use `generation.workers` in the configuration to set the
number of parallel processes.

**Same numbers.** The dataset is generated from fixed seeds (`seed: 2026`). Each
configuration and each random stream has its own seed. The simulated lead times therefore do
not depend on the number of parallel workers (Section 11). Training uses fixed seeds too.
Small differences can still appear across machines and PyTorch versions because of
floating-point arithmetic in training.

**Writing elsewhere.** To keep `results_full/` intact, give another folder:
`python scripts/run_split.py --config configs/full_experiment.yaml --split interpolation --results-dir my_results`.
The scripts that read results (`aggregate_results.py`, `ablation_vs_single_network.py`)
take the same `--results-dir` option.

---

## 4. The four phases in the code

The phases and steps are those of Figure 1 and Section 3.4 of the manuscript.

| Phase / step (Figure 1) | Manuscript | Code | Output |
|---|---|---|---|
| **Phase 1** – create the training data | 3.1, 3.2, 4.2, 5.1; Suppl. S2.1, S6 | `instance.py` (configurations, families, management actions), `des.py` (simulation model), `dataset.py` (three random streams, test scenarios), `scripts/generate_dataset.py` | dataset file in `data/` |
| **Phase 2, step 2a** – queueing estimate | 4.3; Suppl. S3 | `queueing.py` (`analyze`, `prior_quantiles`), `des.py` (`deterministic_lead_time`), `training.py` (`fit_prior_scales`) | starting values P50, P90, Pc |
| **Phase 2, step 2b** – graph of the shop | 4.4, Figure 2; Suppl. S4 | `graph.py` (`build_graph`, node and link types) | graph of each configuration |
| **Phase 2, step 2c** – GNN and three predictions | 4.1, 4.5, Equations (5)-(7); Suppl. S4 | `model.py` (`HeteroRiskGNN`, `QuantileResidualHead`, loss), `training.py` (`train_ensemble`, `predict_ensemble`) | `model_<split>.pt`, `predictions_<split>.csv.gz` |
| **Phase 3, step 3a** – quote correction | 4.6; Suppl. S5, Equations (S10)-(S11), Table S3 | `reliability.py` (`select_conformal_rule`, `calibrate_grouped`, `apply_threshold`) | `conformal_<split>.csv` |
| **Phase 3, step 3b** – selective simulation | 4.6, Equations (8)-(9), 5.4, Figure 7; Suppl. S5 | `reliability.py` (`DifficultyRejector`, `density_ratio_weights`, `pooled_weighted_threshold`), `baselines.py` (`low_budget_simulation` for the extra runs) | `reliability_<split>.csv`, `risk_coverage_<split>.csv` |
| **Phase 4** – support decisions | 3.3, 4.7, Equations (2)-(4), 5.5-5.6 | `evaluation.py` (measures), `decisions.py` (tardiness risk J, choice of actions), `scripts/analyze_levers.py` | `metrics_<split>.csv`, `decisions_<split>.csv`, `lever_*.csv` |
| Benchmarks | 4.8, Table 2 | `baselines.py`, `model.py` (`TabularRiskMLP`) | rows of `metrics_<split>.csv` |
| Statistics | 4.8; Suppl. S7 | `evaluation.py` (`paired_cluster_bootstrap`, `benjamini_hochberg`) | `paired_<split>.csv` |
| Verification | 4.8; Suppl. S8 | `validation.py`, `gate.py`, `scripts/validate_oracle.py`, `scripts/gate_resource_topology.py` | `validation/`, `gate/` |

`src/assembly_risk/experiment.py` (function `run_split`) runs Phases 2 to 4 for one test
scenario in this order: benchmarks, GNN model, quote correction, selective simulation,
measures, paired comparisons, result files.

---

## 5. Equations and assumptions in the code

### Equations

| Manuscript | Meaning | Code |
|---|---|---|
| (1) | Tail average c90 of the lead time over the longest 10% of runs | `training.empirical_cvar`, `baselines.empirical_risk` |
| (2) | Quotation loss Q (quantile loss of the quote, divided by the work content) | `evaluation.sample_metrics` → column `pinball90` |
| Coverage C | Share of simulated lead times within the quote (target 0.90) | `evaluation.sample_metrics` → column `coverage90` |
| (3) | Tardiness T = max(L − a, 0) | `decisions.true_objective`, `scripts/analyze_levers.objective` |
| (4) | Tardiness risk J (tail-average tardiness divided by the average work content of the family) | `decisions.predicted_objective`, `decisions.true_objective` |
| (5)-(7) | Predictions as corrections of the queueing starting values | `model.QuantileResidualHead` |
| (8) | Difficulty score d_g = f(s_g), gradient boosting on six signals | `reliability.DifficultyRejector` |
| (9) | Unusualness u_g, odds of a classifier × N_cal / N_test | `reliability.density_ratio_weights` |
| (S10)-(S11) | Scaled error of a quote and corrected quote | `reliability.conformal_scores`, `reliability.apply_threshold` |
| Suppl. S3 | Waiting of shared pools (Kingman / Sakasegawa), lognormal starting shape | `queueing.sakasegawa_wait`, `queueing.lognormal_quantiles` |

### Assumptions (Section 3.2)

| Assumption | Where in the code |
|---|---|
| A1 Known routes | `instance.SystemInstance` (routes), `des.simulate_replication` |
| A2 Joint use of resources | `des.simulate_replication`: station, worker and tools are seized together and released together |
| A3 Random disturbances | `des.Noise`, `des.draw_noise`, `des._operation_times` |
| A4 Working calendars | `des.ShiftCalendar`, `instance.calendar_factor` |
| A5 Setups and worker movement | `instance.setup_time_mean`, `instance.expected_transfer`, `des._operation_times` |
| A6 Flow between stations (finite buffers, blocking) | `des.simulate_replication` |
| A7 Fixed configuration | one configuration per run, no rescheduling (`des.simulate`) |
| A8 Delivery allowance rule | `instance._set_due_dates`; in the synthetic families the actions keep the base due dates |
| A9 Simulation as reference | evaluation runs `holdout_lt` (stream 1) in `dataset.build_sample` |

---

## 6. Names in code and manuscript

The code was written before the final wording of the manuscript, so some names differ.

**Methods** (column `method` of the result files)

| Code label | Manuscript name |
|---|---|
| `HeteroGNN ensemble` | GNN model (average of three networks) |
| `HeteroGNN ensemble + conformal` | GNN model + quote correction |
| `Hybrid: HeteroGNN + conformal + learned deferral to simulation` | Complete workflow |
| `HeteroGNN single seed` | Single complete network (reference of Table 3) |
| `HeteroGNN - queueing prior` | Without queueing estimate (Table 3) |
| `HeteroGNN - resource relations` | Without links to resources (Table 3) |
| `HeteroGNN + sequence relations` | With links between consecutive orders (Table 3) |
| `Tabular MLP (same prior and loss)` | Tabular neural network |
| `Quantile gradient boosting (contention + queueing features)` | Quantile gradient boosting |
| `Ridge (contention + queueing features)` | Ridge regression |
| `Queueing approximation (calibrated)` | Queueing estimate |
| `Deterministic DES (scaled)` | Deterministic run rescaled |
| `Simulation k reps` | Simulation, k runs |
| `... + conformal` (other methods) | the same method after quote correction |
| `... + control variate` | control-variate simulation estimator, not reported in the manuscript tables |
| `Simulation reference (training-stream reps)` | simulation on the training runs, kept for reference |

**Other terms**

| Code | Manuscript |
|---|---|
| oracle | simulation model |
| replication / reps | simulation run |
| system, instance | configuration |
| decision family, `base_id` | family, base configuration |
| alternative, lever | management action |
| `interpolation`, `structural_ood`, `size_ood` | test scenarios I, T, S |
| prior, analytic prior | queueing estimate (starting values P50, P90, Pc) |
| conformal calibration | quote correction (step 3a) |
| rejector, deferral, abstain | selective simulation (step 3b), configuration sent to extra simulation |
| `difficulty_score` | difficulty score d_g (Equation 8) |
| `test_weight`, density ratio | unusualness u_g (Equation 9) |
| `shift_would_abstain` | weighted conformal rule would refuse to quote (Section 5.4) |
| `pinball90` | quotation loss Q (Equation 2) |
| `coverage90` | coverage C |
| `q90_rel_error` | relative error of the 90th percentile |
| `cost_seconds` | computing time per configuration |
| flow factor | lead time divided by work content |
| `train_lt`, `holdout_lt`, `budget_lt` | training runs (96), evaluation runs (128), benchmark and extra runs (32): random streams 0, 1, 2 |

**Management actions of the synthetic families** (Section 5.1)

| Code | Manuscript |
|---|---|
| `topology` | worker pooling |
| `capacity_shift` | worker allocation |
| `resource_rule` | dispatching |
| `sequencing` | sequence |
| `buffer_shift` | buffers |
| `setup_reduction` | setups |
| `shift_extension` | shifts |
| `order_reassignment` | moving orders between lines |

---

## 7. Manuscript tables and figures

| Manuscript item | Synthetic part reproducible here | File in `results_full/` | Produced by |
|---|---|---|---|
| Figure 1, Figure 2 | schematic figures | – | – |
| Table 1 | literature comparison | – | – |
| Table 2 (accuracy and computing time) | synthetic rows | `summary_metrics.csv` (`pinball90`, `coverage90`, `q90_rel_error`, `cost_seconds`) | `aggregate_results.py` |
| Figure 3 (paired differences) | synthetic panel | `paired_<split>.csv` (candidate `HeteroGNN ensemble`, metric `pinball90`) | `run_split.py` |
| Figure 4 (order-level quotes) | industrial only | – | – |
| Figure 5 (training data and queueing estimate) | yes | `data_efficiency_interpolation.csv` | `run_data_efficiency.py` |
| Table 3 (model components) | synthetic columns | `ablation_vs_single_network.csv` | `ablation_vs_single_network.py` |
| Figure 6 (accuracy vs computing time) | top panel | `summary_metrics.csv`, `summary_iso_quality.csv` (matched accuracy) | `aggregate_results.py` |
| Figure 7 (selective simulation) | synthetic curves | `summary_risk_coverage.csv` (`learned_difficulty` = difficulty score, `covariate_shift_weight` = unusualness) | `aggregate_results.py` |
| Table 4, Figure 8 (management actions) | industrial only; the same analysis on synthetic families is in `lever_effects.csv`, `summary_levers.csv` | – | `analyze_levers.py` |
| Table 5 (ranking of actions) | industrial only; synthetic counterpart in `lever_ranking.csv`, `summary_decisions.csv` | – | `analyze_levers.py`, `aggregate_results.py` |
| Figure 9 (graph views) | not included | – | – |
| Suppl. Table S3 (quote-correction rule) | synthetic rows | `conformal_<split>.csv` | `run_split.py` |
| Suppl. Table S4 (sizes, runs, training time) | synthetic rows | `manifest_<split>.json` | `run_split.py` |
| Suppl. Table S5 (paired comparisons) | yes | `paired_<split>.csv` | `run_split.py` |
| Suppl. Table S7 (variants vs single network) | synthetic rows | `ablation_vs_single_network.csv` | `ablation_vs_single_network.py` |
| Suppl. S8 (verification), Tables S9-S10 | yes | `validation/`, `gate/` | `validate_oracle.py`, `gate_resource_topology.py` |

For Table 3 the output file adjusts the p-values over the 15 synthetic comparisons only,
while Supplementary Table S7 adjusts over the 30 synthetic and industrial comparisons. The
mean differences are identical. The significance marks of the synthetic columns are the same
in this package as in the manuscript.

**Quick-look plots.** `results_full/figures/` contains plots drawn by the scripts for a fast
check. Their file numbers (`fig1_...` to `fig8_...`) are **not** the manuscript figure
numbers. The closest matches are `fig4_accuracy_vs_cost.png` for Figure 6,
`fig7_risk_coverage.png` for Figure 7 and `fig8_data_efficiency_interpolation.png` for Figure 5.

---

## 8. Result files

All files of `results_full/` come from the full synthetic campaign
(`configs/full_experiment.yaml`). `<split>` is `interpolation`, `structural_ood` or `size_ood`.
In all files, a row of a metrics file is one test configuration, and times are in the
simulation time unit, normalised by work content where stated.

| File | Content | Main columns |
|---|---|---|
| `metrics_<split>.csv` | Measures of every method on every test configuration (Phase 4) | `method`, `sample`, `base_id` (family), `topology`, `n_lines`, `n_orders`, `cost_seconds`, `pinball90` (Q), `pinball50`, `coverage90` (C), `q90_rel_error`, `cvar_rel_error`, `tardy_brier`, `tardiness_cvar_error`, `quoted_flow_factor` |
| `summary_metrics.csv` | Average of the above per scenario and method, with 95% intervals of Q by family resampling (Table 2) | as above + `n_systems`, `pinball90_ci_low`, `pinball90_ci_high` |
| `paired_<split>.csv` | GNN model (raw and corrected) vs each method, paired by family, Benjamini-Hochberg adjusted | `candidate`, `reference`, `metric`, `mean_difference`, `ci95_low`, `ci95_high`, `p_value_bootstrap`, `p_value_bh` |
| `predictions_<split>.csv.gz` | Order-level predictions of the main methods and the simulated 90th percentile | `method`, `sample`, `order`, `work`, `pred_q50`, `pred_q90`, `pred_cvar90`, `holdout_q90` |
| `conformal_<split>.csv` | Step 3a: leave-one-out choice of the correction rule and thresholds by shift pattern | `rule`, `loo_coverage`, `loo_pinball`, `selected`, `group`, `threshold` |
| `reliability_<split>.csv` | Step 3b for each test configuration | `difficulty_score` (d_g), `abstain` (sent to extra simulation), `realised_pinball90`, `ensemble_disagreement`, `ood_score`, `test_weight` (u_g), `weighted_threshold`, `shift_would_abstain` |
| `risk_coverage_<split>.csv`, `summary_risk_coverage.csv` | Loss of the answered configurations as the share answered grows (Figure 7) | `policy`, `coverage` (share answered), `accepted_mean_loss`, `deferred_mean_loss` |
| `selective_<split>.csv` | Measures of answered and deferred configurations | `method`, `accepted_by_policy`, `coverage90`, `pinball90` |
| `summary_reliability.csv` | Share deferred, disagreement, link between difficulty score and realised loss | `deferral_rate`, `shift_rule_would_defer`, `difficulty_vs_realised_spearman` |
| `summary_iso_quality.csv` | Matched accuracy: simulation budget with the same Q and speed ratio (Figure 6, Section 5.4) | `equivalent_simulation_replications`, `equivalent_simulation_seconds`, `surrogate_seconds`, `compute_ratio` |
| `ablation_vs_single_network.csv` | Table 3, synthetic columns | `scenario`, `variant`, `mean_difference`, `ci95_low`, `ci95_high`, `p_value_bh`, `significant` |
| `data_efficiency_interpolation.csv` | Figure 5 | `fraction`, `n_training_systems`, `queueing_prior` (with/without estimate), `pinball90` |
| `decisions_<split>.csv`, `summary_decisions.csv` | Choice of the best configuration in each family. The loss of the chosen action reported in the paper is `normalised_regret`: the shortfall from the best action divided by the range of tardiness risk in the family | `regret`, `normalised_regret`, `correct_selection`, `near_optimal`, `rank_correlation`, `compute_seconds` |
| `lever_effects.csv`, `summary_levers.csv`, `lever_ranking.csv` | Effect of each management action on the tardiness risk J and its ranking by the GNN model | `lever`, `kind`, `delta`, `ci95_low`, `ci95_high`, `share_improves`, `share_worsens`, `rank_correlation`, `picked_best_lever` |
| `history_<split>.csv` | Training curves of every network | `method`, `epoch`, `train_loss`, `tune_loss`, `lr` |
| `manifest_<split>.json` | Split sizes, scale factors of the queueing estimate, model seed, training and run time, test configurations | – |
| `model_<split>.pt` | The three trained networks of the GNN model and the scale factors of the queueing estimate | load with `torch.load(path, weights_only=True)` |
| `validation/`, `gate/` | Verification of the simulation model (Suppl. S8) | – |
| `case_study/` | Illustrative example on a documented synthetic shop (not in the manuscript) | – |
| `REPORT.md` | Text report built from the files above | – |

The synthetic dataset had 2,389 configurations, from 300 base configurations. The split
sizes of each scenario are in `manifest_<split>.json`: 1,433/240/240/476 for I, 1,508/248/253/336
for T and 952/157/160/1,120 for S (training/tuning/calibration/test).

---

## 9. Configuration files

| File | Use |
|---|---|
| `configs/full_experiment.yaml` | Full synthetic campaign of the manuscript (300 families, 96/128/32 runs, 3 networks, simulation budgets 4-32, 16 extra runs, deferral rate 0.20) |
| `configs/demo.yaml` | Small but complete run (60 families), much shorter than the full campaign; numbers only indicative |
| `configs/smoke.yaml` | Two-minute functional check; numbers not meaningful |

Main keys: `generation` (shop generator and number of runs per stream), `model` (network
size and training), `evaluation` (splits, simulation budgets, variants, ensemble size,
`deferral_rate` for step 3b, `conformal_method` for step 3a, bootstrap settings).

---

## 10. Folder layout

```
GNN_Assembly_Line_Delivery_Risk_Code/
├── README.md                      this file
├── LICENSE
├── requirements.txt, pyproject.toml
├── run_demo.py                    whole pipeline in the order of Figure 1
├── configs/                       full_experiment.yaml, demo.yaml, smoke.yaml
├── data/                          generated datasets are written here
├── src/assembly_risk/
│   ├── instance.py                Phase 1: configurations, families, management actions
│   ├── des.py                     Phase 1: simulation model
│   ├── dataset.py                 Phase 1: dataset, random streams, test scenarios
│   ├── queueing.py                Phase 2, step 2a: queueing estimate
│   ├── graph.py                   Phase 2, step 2b: graph of the shop
│   ├── model.py                   Phase 2, step 2c: GNN, Equations (5)-(7), loss
│   ├── training.py                Phase 2, step 2c: training, three networks, prediction
│   ├── reliability.py             Phase 3: steps 3a and 3b, Equations (8)-(9)
│   ├── evaluation.py              Phase 4 measures, Equations (1)-(2), statistics
│   ├── decisions.py               Phase 4: tardiness risk J (Equation 4), choice of actions
│   ├── baselines.py               benchmark methods
│   ├── experiment.py              Phases 2-4 for one test scenario
│   ├── validation.py, gate.py     verification of the simulation model
│   └── case_study.py              illustrative synthetic shop (not in the manuscript)
├── scripts/                       one script per step (Section 3)
├── tests/test_core.py             unit tests
└── results_full/                  outputs of the full synthetic campaign (Section 8)
```

---

## 11. Checks run on this package

* `pytest`: 28 tests passed.
* `run_demo.py --config configs/smoke.yaml`: the whole pipeline ran end to end (verification,
  dataset, three scenarios, data-efficiency study, case study, summaries, report).
* `scripts/aggregate_results.py` run again on the files of `results_full/` gives summary tables
  identical to the published ones. These include the synthetic rows of Table 2 and the speed
  ratios of 1.4 to 1.8 at matched accuracy.
* `scripts/ablation_vs_single_network.py` on `results_full/` gives exactly the synthetic columns
  of Table 3.
* The three `model_<split>.pt` files load into the network defined in `src/` with all keys
  matching.
* Datasets generated with one and with two parallel workers are identical.

---

## 12. Notes and limits

* **Synthetic data only.** All results in this package come from the synthetic generator.
  They are not calibrated to a real plant.
* **Timings** depend on the machine. The speed ratios of the manuscript compare times measured
  on the same machine. The time of the reliability signals is not measured separately
  (Supplementary S6).
* **Pickle files.** Datasets are stored as compressed Python pickles (`*.pkl.gz`). Open only
  files you generated yourself or obtained from a trusted source.
* **Extra analyses** kept in the result files but not reported in the manuscript tables:
  control-variate simulation, screening with top-k simulation, repeated model seeds
  (`run_repeated_seeds.py`, `aggregate_seeds.py`) and the illustrative case study.
* `src/assembly_risk/__init__.py` still reports the internal version number of the code
  (0.5.0). The package version is given in `pyproject.toml`.

---

## 13. License

The code is released under the MIT License (`LICENSE`). The result files in
`results_full/` are released under the Creative Commons Attribution 4.0 International
License (CC BY 4.0).
