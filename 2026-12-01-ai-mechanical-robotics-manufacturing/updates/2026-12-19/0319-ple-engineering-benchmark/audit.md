# PLE: Physical-Engineering's Last Exam — audit

## Decision
Admit as a benchmark-and-task-resource entry for AI-assisted mechanical engineering workflow evaluation. Assign P267 / D478. The public development release is gated and must not be redistributed or used for training. No source task files are mirrored.

## Bibliography and dates
- Rujun Han et al., PLE: Physical-Engineering's Last Exam.
- arXiv:2610.30537 v1 submitted 2026-10-21 23:45:56 UTC; v2 revised 2026-10-30 20:10:49 UTC.
- DOI: 10.48550/arXiv.2610.30537 (arXiv/DataCite DOI, not a journal DOI).
- Google Cloud announcement: 2026-11-03; announcement date is not the paper's first-public date.
- Benchmark site currently exposes 85 expert-reviewed tasks: 30 mechanical, 27 electrical, 18 civil, 10 structural.
- Public HF development release contains 29 tasks total, of which 7 are mechanical; remaining 56 are hidden test tasks.

## Actual AI evaluation
- Paper evaluates frontier LLM agents through seven publicly available harnesses; strongest reported configuration reaches mean score 50.6%, averaging 63 minutes and 27M tokens per task.
- Current benchmark leaderboard reports 12 model/harness configurations on the 56 hidden test tasks, three runs per model/harness, highest listed mean 0.507 (Gemini 4 Neon / agy), followed by Claude Opus 5.5 / claude-code 0.483 and GPT-6 Astra / codex 0.458. These leaderboard values are a live benchmark snapshot and must not be confused with the paper's earlier 50.6% result.
- Task grading runs in isolated containers, no internet access, six-hour limit; quantitative checks and/or expert-rubric LLM judging. The 29-task dev card specifies 12 checks, 14 rubric, 3 checks-judge tasks.
- Mechanical scope includes HVAC/thermal/fluid-flow systems, clash-free MEP routing, equipment performance and fire simulation validation. Only 7 of 30 mechanical tasks are in the public dev split.

## Dataset / access / license
- Official dataset: https://huggingface.co/datasets/google/physical-engineerings-last-exam
- Current release: 29-task public dev set, Harbor task folders, split dev; HF card reports total repository size about 956 MB. The benchmark has 85 tasks overall; do not report 956 MB as per-task data size.
- HF card metadata states CC BY 4.0 for dev tasks, but access is gated. Request terms require the user not to train/fine-tune/distill on the data, not expose the data to a model/agent during benchmark evaluation, and not redistribute or publicly repost it. These operational conditions are stricter than a bare license label for this access path; preserve the gated official entry and do not mirror any task assets.
- Code/competition kit: https://github.com/google-research/ple ; repository declares Apache-2.0. Code license does not change task-data access terms.
- The benchmark includes task workspaces with drawings, specifications, spreadsheets, solver scripts and CAD/BIM/simulation tools. The HF dev set provides task files and verifier environments; access requires an application with identity, affiliation and intended-use information.

## Reproducibility and leakage controls
- Use the official evaluation runner and record the exact HF dataset commit referenced in each result; the card says the runner records the latest commit in results.json.
- Preserve dev/test separation: public dev tasks are for development, hidden 56-task set is for final evaluation. Never use public task assets as training or fine-tuning material.
- Model comparison must hold harness, tool access, time/token budgets and reasoning effort constant; native-harness leaderboard results are operational comparisons, not pure model-only comparisons.
- Current leaderboard reports three runs per harness/model; report mean and standard deviation, task-level outputs, verifier type and cost.
- Mechanical public subset is only 7 tasks; do not generalize its score to all 30 mechanical tasks or to all physical engineering disciplines.
- LLM-rubric tasks have judge variability; preserve judge model/version and rubric configuration. Hard-check tasks and rubric tasks should be reported separately.
- No claim of real-world field deployment: tasks are realistic professional deliverables, but benchmark execution occurs in isolated containers.

## Data handling
- No data downloaded, extracted, cleaned, or mirrored in this audit because the access terms prohibit redistribution and benchmark-data exposure during evaluation.
- No local SHA-256 computed. Use the official dataset commit and official checksums, if present, after authorized access.
- Do not use this dev set for model training, tuning, distillation, prompt retrieval, or agent context during hidden evaluation.

## Scope caveat
This is a long-horizon engineering-agent benchmark rather than a conventional supervised ML dataset. It qualifies because actual frontier-agent experiments are run and independently graded, and the task corpus is available through the official gated release. It should be tagged as AI agent evaluation / mechanical engineering workflow benchmark, not sensor-data or predictive-maintenance dataset.
