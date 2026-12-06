# AIRoA MoMa 5k — dataset registration and paper/data separation

Date: 2026-12-07 (Asia/Shanghai)

## Decision
Register **D219** as a newly formalized dataset artifact, and cross-link it to existing paper record **P03**. This is not a new paper record: arXiv:2611.40310 v1 was already present in the core paper index.

## Primary evidence
- Paper, first submitted 2026-11-30: https://arxiv.org/abs/2611.40310v1
- AIRoA release announcement (2026-08-03; states public release on 2026-07-31): https://airoa.org/updates/20260803/487/
- Japanese government GENIAC result page: https://geniac.meti.go.jp/selection_data_3/result/result_detail/index.html
- Official dataset card: https://huggingface.co/datasets/airoa-org/airoa-moma-5k
- Official dataset card revision observed: README commit 2681f22; dataset layout v3.0, with original per-episode v2.1 form in companion storage bucket.

## Artifact profile
- 1,184,259 successful Primitive-Action (PA) episodes; 180,905,084 frames; 5,025.1 recorded hours at 10 Hz.
- 425,518 reconstructed Short-Horizon Task (SHT) executions; 93 SHT templates (68 core templates plus 25 site-specific variants); 531 defined PA labels, 358 observed.
- 44 physical Toyota HSR units at five release sites; two RGB views (head and hand), robot state, relative actions, end-effector pose, wrist wrench history, servo telemetry and hierarchy/provenance metadata.
- LeRobot v3.0 packed layout (Parquet + AV1); original per-episode v2.1 files in the companion storage bucket; approximately 4.0 TiB / 13,318 files.
- Collection period April 2025–January 2026. Official public release was 2026-07-31 (AIRoA announcement dated 2026-08-03).

## License and redistribution
This is **not an OSI/Creative Commons redistributable dataset**. The official card labels it `other`, governed by AIRoA's Japanese public dataset terms and gated access. Use is limited to the user's own research and development; commercial sale is prohibited; the dataset, derived datasets and copies may not be redistributed; derivative models are restricted to own research use and may not be redistributed. Access requires accepting the terms and supplying affiliation and intended use. Therefore no raw samples, representative subset, or copied metadata payload from the gated dataset were placed in this repository. Only bibliographic and factual metadata plus official links are recorded.

## Paper/data distinction
The paper's continual-pretraining run used a **separate internal 15,952-hour training collection** (4,046,550 PA episodes; 75 curated tasks). AIRoA MoMa 5k is a stricter public success-only core (1,184,259 PA episodes) from the broader raw pool, includes recordings made after the internal training collection was frozen, and is not the fixed training artifact for the reported CPT experiment. P03 is cross-linked for description of the public release, not as evidence that the released 5k corpus itself was used for the paper's CPT result.

## Reproducible AI evidence
The paper reports:
- Continual pretraining of pi_0.5 for 250k updates, global batch 2,048, 64 NVIDIA H200 GPUs, on the internal 15,952-hour collection.
- Fine-tuning and physical evaluation on five downstream tasks comprising 14 PA steps. Each PA was tested independently from its designated initial state.
- CPT→FT: 60/70 successful PA trials (85.7%); direct fine-tuning from public pi_0.5: 35/42 (83.3%). These are **not a controlled head-to-head comparison**: fine-tuning budgets differ (50k vs 200k updates) and trials per PA differ (5 vs 3).
- This measures PA-level execution, not complete end-to-end SHT task completion.

## Integrity / generalization caveats
- Public release is success-only and has no official train/validation/test split (card labels it train-only); failures remain in the raw pool.
- PA episodes from the same SHT execution share a UUID. Split by SHT UUID, and preferably by site or physical robot, rather than random PA episode or frame, to avoid sequence leakage.
- The release is single embodiment (Toyota HSR) and long-tailed across tasks and sites. The two largest sites contribute 60.7% and 30.6% of PA episodes.
- Site/robot identifiers permit held-out-site/robot experiments, but the dataset card does not provide a pre-defined held-out split.
- Base motion is represented by relative increments; absolute base state/action is absent due to odometry limitations.
- 10 Hz aligned frames carry freshness indicators; force and joint native streams are 100 Hz and preserved as windows. Do not treat repeated carried-forward values as independent sensor observations.

## Sources checked
AIRoA association release notice, METI/GENIAC official project outcome, arXiv v1 full text, and the official Hugging Face dataset card/terms. The existing repository was consulted only for deduplication and delivery bookkeeping.
