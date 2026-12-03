# Dynamic rescheduling for wafer manufacturing — evidence package

## Main-list decision

**Accept, with an explicit evaluator-warning flag.** This is a newly public, compact AI × intelligent-manufacturing benchmark/data release with inspectable prompts, raw model responses, parsed schedules, validation rows, and conventional/metaheuristic baselines. It is not a paper record; no associated research-article DOI was found during this pass.

## Identity, date, version, and license

- Official record: <https://data.mendeley.com/datasets/z26spf23z4/1>
- Dataset DOI: <https://doi.org/10.17632/z26spf23z4.1>
- Version: 1
- Mendeley display date: 24 November 2026. DataCite records issuance at `2026-11-23T17:52:33Z`, which is 24 November in Asia/Shanghai; this resolves the apparent one-day discrepancy.
- License: CC BY 4.0, according to the publisher record/DataCite metadata. The exact 1,318,197-byte workbook is redistributed here with attribution.
- Contributor: Marco Fabio Benaglia. Institutions shown by the official record: Yuan Ze University and National Kaohsiung University of Science and Technology.

## Actual AI experiment and scale

- Task: dynamic rescheduling of a synthetic re-entrant wafer-fabrication system under five disruption scenarios (three M1-10 breakdown windows, one urgent 100-lot order, and one 120-minute engineering borrowing event).
- Models/configurations: `claude-opus-5` with `adaptive-high`; `gpt-5.6` with `high` reasoning.
- Repetitions: 50 per prompt and model; 5 prompts × 50 × 2 = **500** raw LLM result rows and 500 validator rows. The workbook also includes **265** FCFS/SPT/LWR/simulated-annealing benchmark rows.
- Observable evaluation: schedule parsing and checks for completeness, historical immutability, machine non-overlap/capacity, precedence, outage/maintenance constraints, and tool eligibility; makespan is reported in minutes. Independent recount finds 480/500 rows labelled valid, but this figure must not be used without the warning below.
- Raw scale: 17 workbook sheets; model response tables contain 250 active rows per model, with raw responses, token counts, status, response IDs, timestamps, parsed schedules, prose, configuration, and validation output.

## Splits, leakage, and reproducibility

- There is **no train/validation/test or private holdout split**. All five prompts are public and reused for every stochastic API repetition. This is evaluation-only data, not a model-training benchmark split.
- The scenarios and schedule fragments are synthetic/constructed rather than fab event logs; do not infer production deployment or physical process validity.
- Leakage risk is high for future comparisons because prompts, constraints, and outputs are fully public; evaluation on the same five prompts is vulnerable to memorization/benchmark tuning.
- Reproduction is partial: prompts, raw outputs, model labels, effort settings, repetition count, parsed schedules, and validation results are present. Exact reruns are not guaranteed because both named API models are proprietary and the release does not freeze immutable provider snapshots or include the original parser/validator source code.
- The 50 repetitions are stochastic API trials, not 50 independent manufacturing experiments.

## Critical integrity warning

Prompt P01 directly contradicts itself: it declares product A3 `O2-M1` eligible only on `M1-1` through `M1-7`, while simultaneously requiring interrupted job `A3-10 O2-M1` to resume on `M1-10`. The validation table sometimes rejects the mandated assignment with `Incompatible machine: M1-10 is not eligible for A3-10 O2-M1`. Therefore the workbook's feasibility label is not a clean ground truth, and validity-rate comparisons can contain false negatives. Keep the dataset for prompt-following/rescheduling research, but require a corrected, scenario-aware validator before ranking models.

## Package contents

- `raw/Dynamic_rescheduling_for_wafer_manufacturing.xlsx`: exact official workbook.
- `official_metadata/datacite.json`: authoritative DOI metadata snapshot.
- `audit_workbook.py`: repeatable workbook/count/hash audit.
- `derived/audit_summary.json`: machine-readable audit findings.
- `derived/validation_summary.csv`: per-model/per-prompt counts and makespan summaries.
- `derived/sheet_inventory.csv`: sheet dimensions and visibility state.
- `source_manifest.csv`, `SOURCES.md`, and `SHA256SUMS`: provenance and integrity records.

Run `python audit_workbook.py` from this directory to reproduce the derived audit.

