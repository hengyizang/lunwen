# 2026-12-30 18:19 CST — CADAgentBench and adjacent release audit

## Primary candidate: CADAgentBench

- Paper: Jiale Liu et al., “CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows.”
- First public version: arXiv:2612.06015v1, 2026-12-03. DOI: https://doi.org/10.48550/arXiv.2612.06015 (arXiv DOI; no journal DOI verified).
- Official project: https://cadagentbench.github.io/
- Paper: https://arxiv.org/abs/2612.06015
- Public task dataset: https://huggingface.co/datasets/Leoxx/CADAgentBench
- Evaluation harness: https://github.com/cadagentbench/cadagentbench
- Scope: end-to-end mechanical engineering agent workflows, not merely CAD shape generation. 200 public tasks, with 100 reconstruction and 100 design tasks. Exact public task inventory: 94 reconstruction from drawings (79 standard parts + 15 castings), 6 script revisions, 57 scratch structural designs, 43 lightweighting tasks.
- Data/task provenance: curated from approximately 450,000 industrial CAD parts, machine-drawing textbooks and published standards across 55 domains; names stripped and driving dimensions perturbed. 200 tasks were selected from the curated candidates and each was checked for solvability.
- Task units: task/container, not images, faces, vertices or model calls. Each task runs in an isolated Linux container with CAD kernels, renderers and finite-element solver. Reconstruction is graded by deterministic geometry/mass and visual checks; design requires visible and held-out load checks.
- Experiments: 11 frontier LLM agents. Project page reports best overall 75.0% (Gemini 4 Argon); reconstruction leader 89.0% (Gemini 4 Argon); design feasibility leader 70.0% (GPT-6.1 Sol); DeepSeek V4.1 Flash reaches 48.0% on design and 20.0% on reconstruction. The paper/project also report dense-drawing degradation and overfitting to visible design checks. These are benchmark scores, not real factory deployment results.
- Reproducibility: Linux x86-64, Docker/Compose, Python >=3.12, git-lfs; task-specific 1 h reconstruction and 2 h design timeouts. Evaluation harness is Apache-2.0. Task data is CC BY 4.0 except three Prusa-derived reconstruction tasks under GPL-3.0. CalculiX solver image includes GPL-2.0 component. Respect each component license.
- Critical protocol: the dataset card says evaluation data only and explicitly says do not train on these tasks. Treat the 200 tasks as benchmark/evaluation assets, not a training corpus. Keep the canary and verifier isolated; never expose reference solids or held-out load perturbations to agents. No conventional train/validation split is claimed for the 200 public tasks; do not invent one. For any local analysis, group by task family/source/part lineage and report the public benchmark as the evaluation set.
- Limitations: 200 public tasks do not represent all 55 domains uniformly. 450k is the screening pool, not released task count. Deterministic verifier protects against model-judge ambiguity but does not prove manufacturability, fatigue life, tolerance stack-up, process planning, or physical prototype success. Design agents can overfit visible solver feedback; held-out loads are essential.
- Raw data handling: the public task dataset is accessible from the official HF dataset page. No raw CAD task assets were mirrored in this PR; no local extraction or SHA-256 is claimed. Component-specific license exceptions are retained.

## Secondary watch: Bench2Dex Tactile 2.0

- Original paper: arXiv:2609.15726v1, first submitted 2026-09-14; https://arxiv.org/abs/2609.15726
- Official project: https://bench2dex.github.io/
- Dataset release page: https://www.modelscope.cn/datasets/Bench2Dex/Bench2Dex_tactile2.0
- ModelScope card reports Apache License 2.0, 397.96 GB, updated 2026-12-11. The project page describes 26 long-horizon tasks, 12 dexterous hand embodiments, about 1.3K human-teleoperated demonstrations and eight synchronized modalities. Baselines include ACT, Diffusion Policy, pi0.5 and GR00T N1.5; robustness channels include unperturbed, equivariance-only, invariance-only and full scene perturbations.
- The December Tactile 2.0 release is a substantive dataset update candidate, but the ModelScope card uses a default template and does not document a detailed 2.0 change log, file-level manifest or immutable revision in the visible card. Treat the Apache-2.0 label as the dataset card's declared license; verify individual robot assets and upstream dependencies before redistribution.
- Size is 397.96 GB; do not infer episode count or file count from size. No download, extraction, checksum or local mirror was performed in this audit.

## Secondary watch: MTSFM manufacturing time-series foundation model

- First public: arXiv:2612.21660v1, 2026-12-14. DOI: https://doi.org/10.48550/arXiv.2612.21660 (arXiv DOI).
- Paper: https://arxiv.org/abs/2612.21660
- 105 candidate datasets screened; 34 excluded; 6 held out for evaluation; 65 used for continual pretraining, spanning 11 ISIC Rev.4 manufacturing divisions and approximately 12.1 million training windows. Backbone: MOMENT-Large, approximately 341M parameters.
- Evaluation: 3 public forecasting tasks and 4 fault-classification tasks. Linear probing keeps backbone fixed. MTSFM improves average forecasting MSE by 3.6% and average macro-F1 from 74.1 to 77.8. Liquid-Sugar proprietary case study: MSE 48.88 (Multistage Net) to 46.97 (MTSFM with parameter-efficient fine-tuning).
- Leakage control: the six evaluation datasets are excluded from pretraining. Segments are split by physical unit, production operation or test before window extraction; fault splits consider operating conditions. This is stronger than random window splitting.
- Data availability caveat: public sources and corpus construction are described, but Liquid-Sugar and Chemical Machinery are proprietary and used under agreement. The paper does not provide a unified redistribution license for all 65 pretraining sources. Therefore the corpus is not one freely redistributable 12.1M-window package; preserve original source licenses and do not mirror a merged corpus.
- This is a valuable manufacturing time-series foundation-model study, but the public-source licensing and exact per-source version/scale audit remains incomplete. Keep as candidate, not a fully open consolidated dataset.

## Other December candidates checked

- HuGEM (arXiv:2612.05026v1, 2026-12-03): 33,365 humanoid demonstrations, 76.5 hours, four task families; paired goal-level and execution-level instructions. Real-robot experiments test instruction-granularity transfer and execution-detail compliance. However, paper says “will be publicly available”; no verified downloadable original data package and license in this pass. Candidate only.
- The MTSFM, HuGEM and Bench2Dex records are not promoted to the primary fully audited list in this batch because of the respective corpus licensing/release documentation gaps.

## Evidence and audit boundary

This audit used the arXiv paper, author-maintained project pages and dataset cards. GitHub was used only for delivery and branch verification, not as the source for choosing or validating research claims. No independent Exa endpoint or multi-agent workers were available in this run; do not describe this as Exa or multi-agent execution. No data files were downloaded, redistributed or checksummed.
