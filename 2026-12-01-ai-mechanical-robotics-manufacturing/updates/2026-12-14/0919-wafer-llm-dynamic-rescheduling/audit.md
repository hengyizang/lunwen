# D489 — Dynamic rescheduling for wafer manufacturing (LLM schedule-generation experiment)

Audit date: 2026-12-14 (Asia/Shanghai)

## Admission decision
Admit as dataset-only D489, not a paper ID. The Mendeley Data record publishes the experimental workbook, prompts, raw model outputs, configurations, parsed schedules, conventional baselines, and automated constraint-validation records. It contains repeated LLM experiments on constrained semiconductor wafer-fab rescheduling and is licensed CC BY 4.0. No peer-reviewed paper or separate paper DOI was located in the sources reviewed.

## Dataset identity and chronology
- Contributor: Marco Fabio Benaglia.
- Mendeley Data V1, published 2026-11-23.
- DOI: 10.17632/z26spf23z4.1.
- Official record: https://data.mendeley.com/datasets/z26spf23z4/1
- Licence: CC BY 4.0.
- Main file: Dynamic rescheduling for wafer manufacturing.xlsx.
- Workbook has 17 worksheets. Exact file byte size is not exposed in inspected metadata; do not invent one.

## Experimental system and units
Re-entrant three-stage semiconductor wafer-fabrication flow:
- M1 Thin Film Deposition: M1-1 to M1-15.
- M2 Photolithography: M2-1 to M2-14.
- M3 Etching: M3-1 to M3-10.
- Parallel machines and product-specific tool eligibility constraints.

Five disruptions:
1. P01: M1-10 outage, T=360–420 min (60 min).
2. P02: M1-10 outage, T=360–720 min (360 min).
3. P03: M1-10 outage, T=360–1080 min (720 min).
4. P04: urgent insertion of 100 A1 wafer lots at T=500 min.
5. P05: 120-minute M1-10 engineering/maintenance window.

Experimental unit is a complete generated schedule / independent API trial, not an operation row or token.

## Actual AI experiments and baselines
500 LLM API trials:
- Anthropic claude-opus-5, adaptive-high reasoning: 5 scenarios × 50 repetitions.
- OpenAI gpt-5.6, high reasoning: 5 scenarios × 50 repetitions.

The workbook records configurations, token counts, latency, retry logs, raw responses, parsed operation schedules and reasoning summaries. Exact prompts, task definitions, baseline schedules, hard constraints and output schemas are included.

Classical benchmarks: 265 evaluation runs comparing FCFS, SPT, LWR and simulated annealing. Metrics include makespan, makespan increase, total job delay, schedule stability, M1 bottleneck utilization and computation time.

Automated feasibility audits cover all 500 LLM outputs:
- operation-row completeness;
- immutability of operations completed before disruption;
- single-machine capacity and non-overlap;
- job-operation precedence;
- outage/maintenance-window compliance;
- product-to-machine eligibility.

The dataset provides actual raw trials and validation records. This audit does not independently recompute aggregate metrics or validate provider-side response provenance.

## Reproduction
The official record specifies inspection of Prompts and baseline sheets, exact model identifiers and reasoning settings, 50 repetitions per scenario/model, parsing of Job_Code/Product/Operation_Step/Assigned_Machine/Start_Time/End_Time, hard-constraint validation, and comparison against FCFS/LWR/SPT/SA. Hosted model aliases can change; reruns must record exact provider snapshot and execution date.

## Split, leakage and validity risks
- The five disruption scenarios are conditions, not train/validation/test splits.
- Fifty repetitions quantify API output variability but do not create 50 independent fab layouts.
- All scenarios focus on M1-10 or a related disruption in the same three-stage system; external fab generalization is untested.
- Repetitions are nested within scenario and base schedule; do not treat them as independent scenarios.
- Future ML surrogates must group by scenario/base schedule; random operation-row splitting leaks schedule context.
- Automated constraint checks establish feasibility under encoded rules, not schedule optimality or operational acceptability.
- LLM prose is not ground truth; evaluate structured schedules against constraints and objectives.
- Model aliases and hosted backends may change, so preserve raw responses, config, timestamps and token/latency logs.

## Scope and limitations
This is a decision-support experiment on a constructed fab instance, not deployment in a live semiconductor factory. It is suitable for studying constraint satisfaction, repeated LLM variability, prompt robustness and hybrid LLM/heuristic repair. It does not establish LLM superiority unless feasible-schedule rates and objective distributions are independently recomputed.

## Acquisition and redistribution status
The Mendeley landing page, version, licence, workbook name, worksheet structure and experiment description were verified. The workbook was not downloaded; no sheets were extracted, no subset cleaned, and no local SHA-256 computed. CC BY 4.0 applies as stated by the dataset record. Do not upload a copy until the archive bytes, attribution and licence are checked locally.

## Research value
AI × smart manufacturing resource for LLM-based dynamic scheduling, hard-constraint satisfaction, repeated-trial reliability, hybrid schedule repair and validation harnesses for fab agents. Recommended follow-up: recompute all 500 feasibility outcomes, compare feasible-only objective distributions against SA, and test unseen disruption types and bottleneck machines.
