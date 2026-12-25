# RoboIntervene — candidate audit (2026-12-25 18:19 Asia/Shanghai)

## Decision
Candidate-only paper/data resource; **no P/D identifier and no core-index insertion**. The paper reports substantive AI experiments and a sizeable dataset, but its abstract and full text say the dataset "will be publicly released". No accessible official raw-data package, immutable release version, dataset-specific licence, or downloadable artifact was verified in this run. This fails the user's main-list requirement for accessible original data and verified licensing.

## Primary record and dates
- Cixiao Zhang et al., *RoboIntervene: A Dataset for Learning When to Step In and How to Recover Robot Policy Execution*.
- arXiv:2612.05133v1, first submitted 2026-12-03 07:16:57 UTC; v1 only used for this audit.
- arXiv-issued DOI: 10.48550/arXiv.2612.05133 (not a journal DOI).
- Affiliations listed: Shanghai Jiao Tong University, NovaCore, Nanyang Technological University, University of Michigan, Tianjin University.
- The arXiv manuscript states the dataset will be publicly released. No publisher Version of Record or dataset DOI was located in this run.

## Reported source data and units
The paper describes three linked components:
1. 29,000 policy rollouts (full successful and failed executions) across LIBERO-PRO, RoboTwin 2.0 and RoboDojo.
2. 14,116 positive intervention-decision clips, with intervention/continue decisions and error annotations.
3. 12,230 curated successful correction trajectories, each linked to a unique source intervention point and executable tool-call code: 4,230 LIBERO-PRO, 4,000 RoboTwin 2.0, 4,000 RoboDojo.

These are distinct units. The 12,230 correction trajectories are not 12,230 independent physical robot trials: all three platforms are simulation benchmarks. The 29,000 count is policy rollouts, not raw frames or unique tasks.

## AI models and experiments
- Base model: Qwen3.8-27B fine-tuned separately for a Monitor (intervention decision/annotations) and Corrector (tool-call correction generation); vision encoder frozen, language model and visual connector updated.
- Held-out intervention judgment: Monitor pooled precision 87.88%, recall 92.07%, F1 89.93%; per-platform F1 92.43% LIBERO-PRO, 91.45% RoboTwin 2.0, 81.90% RoboDojo.
- Closed-loop assistance of pi0.5: LIBERO-PRO 58.75% to 69.88% task success (+18.94% relative); RoboTwin 2.0 48.45% to 54.95% (+13.42%); RoboDojo 10.21% to 12.41% (+21.50%).
- Unseen policy transfer: MolmoAct2-generated rollouts, annotations and correction records excluded from training/model selection; on 160 perturbed LIBERO-PRO test configurations, intervention increased success 58.00% to 63.20% (+8.97% relative), without target-policy fine-tuning.
- Recovery is not uniformly strong: conversion of originally failed episodes to success was 30.30% on LIBERO-PRO, 13.97% on RoboTwin 2.0, and 2.55% on RoboDojo. Intervention preserved 97.66%, 98.56%, and 99.07% of originally successful episodes, respectively.

## Split, leakage and evaluation audit
- The paper says collection episodes are separate from benchmark test episodes. It also says intervention thresholds are selected on RoboIntervene data separate from benchmark test sets and the held-out judgment test set.
- It reports held-out intervention judgments, but the accessible manuscript passages do not provide a complete immutable episode-level train/validation/test manifest, per-platform sample counts for those splits, or a hashable release manifest.
- The unseen-policy MolmoAct2 test is a useful policy-level OOD check, but is still within LIBERO-PRO and uses 160 perturbed configurations; it does not establish transfer to a physical robot or a new simulator.
- The paper's corrections are simulated tool-call executions from restored simulator states. Do not describe these as real-world robot recoveries.
- For any future reproduction, split by source rollout/episode before deriving clips, intervention events or correction branches. Keep every derivative from a source rollout in one partition; separate tasks/scenes/assets and policy identities for stronger OOD tests. Never randomly split adjacent frames/clips from one rollout.

## Access, version, licence, reproducibility
- Paper: publicly accessible arXiv v1.
- Dataset: not independently downloadable from an official dataset host in this run; paper says forthcoming public release.
- Dataset version/date/size in bytes: not yet verifiable.
- Dataset-specific licence: not stated in the accessible paper; do not infer from arXiv or simulator licences.
- Code/checkpoints: no authoritative public release or immutable commit/checkpoint package verified in this run.
- Reproduction information in paper: three simulation platforms, source policies (pi0.5 plus Fast-WAM / X-VLA / DMO.5 on platform-specific subsets), Qwen3.8-27B, separate Monitor and Corrector objectives, held-out judgments and closed-loop tests. Full data manifests and complete execution environment still required.

## Redistribution and repository policy
No source data was downloaded, extracted, cleaned, mirrored or redistributed. No local SHA-256 was computed. No Zenodo/ModelScope/Hugging Face record or file checksum is claimed. Revisit only when an official dataset release supplies a versioned package, explicit licence, file inventory and split metadata.
