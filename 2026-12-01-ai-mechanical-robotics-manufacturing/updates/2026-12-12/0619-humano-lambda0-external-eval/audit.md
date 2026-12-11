# HUMANO / λ₀ external benchmark update — 2026-12-12 06:19 Asia/Shanghai

## Decision
No new P/D identifier. Update existing P19 only: the original HUMANO benchmark paper (arXiv:2611.41337v1, first submitted 2026-11-30) has a material post-publication external evaluation by the λ₀ team on the HUMANO Joint leaderboard, announced 2026-12-07.

## New evidence
The λ₀ project page reports one joint policy across all eight HUMANO suites with:
- ID success: 38.1%
- OOD success: 22.6%
The project page states the result is on the HUMANO Joint leaderboard and credits the HUMANO / Symbiosis Robotics team for running the evaluation.

This is not a directly comparable replacement for the original HUMANO paper's six baselines. The original paper reports GR00T N1.7 at 28.5% overall in its own per-suite training/evaluation protocol; λ₀'s 38.1%/22.6% is a subsequent joint-training / joint-evaluation result. Keep protocols separate.

## Original benchmark facts rechecked from arXiv full text
- 100 tasks, eight suites, 90 interactive scenes, >2K object assets.
- 5K in-distribution demonstrations; 30K OOD demonstrations (derived from the same trajectories under six conditions); 17.5K OOD evaluation episodes across seven shifts.
- Demonstrations total 20.36 hours.
- Six policy families in the original paper: Diffusion Policy, Flow Matching, ACT, π0.5, GR00T N1.7, Ψ0.
- Each task evaluation uses 25 rollouts per policy in the reported main benchmark tables.
- Simulation-to-real subset: four tasks, 10 real trials/task; this is preliminary and narrow.
- Paper v1 date is 2026-11-30. No newer arXiv version was established in this run.

## Data / license / access
Existing D25 remains the dataset record; this run did not establish a new immutable data version or new public raw-data package. The arXiv manuscript declares CC BY 4.0. Do not infer that all upstream scene/object assets are independently relicensed by the paper. The current D25 metadata in the repository is retained; no data bytes were downloaded or re-hosted in this run.

## Generalization and leakage cautions
- OOD demonstrations are derived from the same underlying trajectories, so they are not independent new human/robot demonstrations.
- Evaluation shifts are controlled simulator changes; this is not equivalent to unseen physical robots, unseen industrial environments, or real-world deployment.
- λ₀'s public result announcement does not provide per-task counts, seeds, uncertainty intervals, or full evaluation logs. Treat 38.1% / 22.6% as reported leaderboard aggregates, not an independently recalculated estimate.
- Do not compare λ₀'s joint-policy score directly with original paper's separately trained per-suite model score.

## Repository action
- Updated P19 experiment and limitation fields in papers/papers.csv.
- D25 unchanged; no new dataset ID.
- No raw-data extraction, cleaning, redistribution, or SHA-256 generation was performed.
- No subagents were actually launched; no dedicated Exa interface was available in this run.
