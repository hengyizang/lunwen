# ATLAS-Mechanical Engineering v1.0.0 — candidate audit
Date checked: 2026-12-26 06:19 Asia/Shanghai

## Decision
High-priority candidate for the AI × mechanical engineering benchmark register. Do not assign a formal P/D identifier in this batch: the benchmark has a public v1.0.0 release and measurable multi-agent evaluation, but the research paper is still described by the publisher as forthcoming; only 10 of 50 tasks are public. The published leaderboard nevertheless reports 16 agent configurations across all 50 tasks, three runs per task.

## Primary identity and dates
- Official benchmark: ATLAS-Mechanical Engineering.
- Maintainer/publisher: Handshake AI Research.
- Public release: 2026-12-21, v1.0.0 (confirmed by the official benchmark page and repository release notice).
- Research article: official page says detailed research paper is coming soon; therefore no journal DOI or peer-reviewed publication is claimed.
- Scope: 50 expert-authored tasks, 10 workflows; 10 public tasks (one per workflow), 40 held private.
- Public task dataset: Hugging Face `handshake-ai-research/ATLAS-Mechanical-Engineering`; dataset license CC-BY-4.0.
- Runner/scoring code: GitHub `Handshake-AI-Research/ATLAS-Mechanical-Engineering`; code license Apache-2.0.
- Third-party engineering tools (FreeCAD, CalculiX, Elmer, OpenFOAM etc.) retain their own licenses; ATLAS licenses do not relicense them.

## Actual AI evaluation
Official benchmark page reports 16 leading model/agent configurations, each at the highest supported reasoning effort. Anthropic ran in Claude Code, OpenAI in Codex, other providers in OpenCode. Each of 50 tasks received three runs. Agent output is graded by task-specific expert-written weighted rubrics and reference solutions using Gandalf the Grader (GPT-5.6 Sol). Mean rubric score is the weighted share of rubric criteria satisfied, not ordinary classification accuracy.

Published results include:
- GPT-6.3 Astra: 60.3% overall (leaderboard summary; detailed workflow table rounds to 60%).
- Claude Opus 5.6: 59.3%.
- Gemini 4 Neon: 59.0%.
- Claude Sonnet 5.6: 57.5%.
- Kimi K3.1 Pro: 36.7% among open-weight models.
- DeepSeek V4.1 Flash: 35.9% among open-weight models.
- Simulation/analysis is hardest: best workflow-stage mean 51.8% (Claude Fable 5.2).
- Engineering judgment accounts for 60% of attributed mistakes across 2,757 mistakes.
- Task example: trekking-pole drawing-to-CAD, 11-part STEP assembly, best score 94% (GPT-6.3 Astra, three runs).

## Task coverage and reproducibility
Ten workflows: drawing-to-CAD; redesign; structural FEA; thermal FEA; external CFD; internal CFD; part-to-mold; mold review; design-for-manufacturing; assembly/BOM. Public release contains 10 task packs with prompts, input files, expert reference deliverables and rubrics; reference solutions are for environment/oracle checking and explicitly must not be used for training. The full benchmark has 50 tasks; the remaining 40 are private to reduce tuning contamination.

Official runner instructions:
- Harbor >=0.28, Docker, uv, provider API key and judge API key.
- x86-64 Linux environment recommended; Docker requires >=16 GiB; each trial 4 CPUs/16 GiB, up to 12 hours.
- Agent network is disabled during task execution.
- Download pinned v1.0.0 tasks from HF, run adapter, then Harbor.
- Judge defaults to GPT-5.6 Sol; scores from another judge are not comparable.
- Task outputs are machine-checkable where possible (STEP geometry, solver outputs, reports, BOM); weighted rubrics permit valid alternatives.

## Leakage, evaluation and limitations
- The 40 private tasks are a useful contamination barrier; the 10 public task prompts and reference solutions are visible. Do not train on reference solutions; the repository explicitly includes a canary and prohibition.
- Public task pack count (10) is not the evaluation sample size: leaderboard scores are from 50 tasks × 3 runs per task.
- Three runs per task are repeated agent attempts, not 150 independent engineering tasks. The benchmark page reports bootstrap confidence intervals over tasks in its runner documentation, which is the appropriate resampling unit.
- LLM judge variability is acknowledged: some oracle scores can vary on two tasks; use the fixed GPT-5.6 Sol judge for comparability.
- Different agent harnesses (Codex, Claude Code, OpenCode) are part of the tested system, so results are not a pure backbone-only comparison.
- The official page says frontier agents are tested at their highest supported reasoning effort; settings are not identical across vendors.
- Benchmark is engineering-workflow assessment, not a physical robot/factory experiment. CAD/FEA/CFD are executed in tool environments; no real-world production validation is claimed.
- Benchmark paper is forthcoming; no DOI, formal paper version, or peer review should be invented.

## Main-catalog decision
Candidate-only this batch. The public v1.0.0 task data and actual leaderboard make this a substantial new benchmark, but retain explicit coverage boundary (10 public / 40 private), forthcoming-paper status, judge/harness confounds, and no physical validation. No formal dataset ID assigned; no raw task packs mirrored; no local checksum claimed. Core index not changed until catalog admission policy for agent benchmarks is confirmed.

## Official links
- Benchmark and leaderboard: https://joinhandshake.com/research/ai/atlas-mechanical-engineering/
- Dataset: https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering
- Runner: https://github.com/Handshake-AI-Research/ATLAS-Mechanical-Engineering
