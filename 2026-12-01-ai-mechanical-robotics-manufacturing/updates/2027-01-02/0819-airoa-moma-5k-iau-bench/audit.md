# 2027-01-02 08:19 — AIRoA MoMa 5k release reconciliation and IAU-Bench candidate audit

## Executive decision
- **AIRoA MoMa 5k:** substantive release/terms update. The 2026-12-25 terms revision and LeRobot v3.0 repack merit a dated addendum. The dataset is not redistributable without prior written approval; no payload is copied.
- **IAU-Bench:** candidate only. Strong new industrial visual-inspection benchmark and actual MLLM experiments, but its images derive from eight upstream datasets with separate provenance/licensing. The paper's CC BY 4.0 notice does not establish rights over every upstream image or the compiled dataset.

## A. AIRoA MoMa
### Identity, dates and release
- Paper: *AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training*, arXiv:2611.40310; submitted 2026-11-30.
- Author project: https://research.airoa.io/publications/moma/
- Dataset: https://huggingface.co/datasets/airoa-org/airoa-moma-5k
- Storage bucket: https://huggingface.co/buckets/airoa-org/airoa-moma-5k
- Public AIRoA MoMa 5k: 1,184,259 successful primitive-action (PA) episodes; 180.9M frames; 5,025 h; 44 Toyota HSR units at five sites; 93 short-horizon-task (SHT) templates; 358 observed PA labels; streams synchronized at 10 Hz.
- Packaging reconciliation: author research page describes packed LeRobot v3.0 (13,318 files); companion storage bucket describes original per-episode LeRobot v2.1 (3,552,784 files). These are two layouts of the same named release, not two independent corpora.
- Release notes say terms changed on 2026-12-25 from the earlier R&D-only public terms to AIRoA Dataset Terms of Use D-01 v1 (effective 2026-10-07). Current terms permit commercial/non-commercial use by the agreeing entity, but prohibit redistribution of the dataset and derived datasets without AIRoA's prior written approval. Access is gated by agreement. No data copied.
- Footprint approximately 4.0 TiB; no data payload downloaded or hashed in this audit.

### Actual AI experiments
- π0.5 continual pretraining used a **separate internal** 15,952-hour collection (4,046,550 PA episodes; 75 tasks), not the public 5,025-hour release.
- Recipe: flow-matching objective, 250k updates, global batch 2,048, 64 NVIDIA H200 GPUs; language backbone frozen, action expert/head updated, LoRA rank 16 on head/hand vision encoders.
- Released checkpoint and training/fine-tuning code are linked from the author page.
- Real-robot fine-tuning: 60/70 successful PA trials (85.7%) across 14 PA types from five tasks. Each PA was independently tested five times from designated initial states. This is **PA-level**, not end-to-end SHT completion.
- Public 5k corpus is success-only and train-only, single-embodiment, long-tailed; it is a training corpus, not a standardized benchmark with fixed test split/leaderboard.
- Metadata preserve execution UUID, site, robot and PA position. For SHT-level splitting, group by UUID to prevent PA episodes from one execution leaking across partitions. Held-out-site/robot tests can be constructed, but the published 85.7% does not itself establish such generalization.
- Caveats: 95/1,184,259 records have active task text not found verbatim in the stored PA sequence; operator IDs exist only for one site subset; failed episodes excluded.

### Reproducibility and licensing
- Current public repository is LeRobot v3.0; companion bucket retains v2.1 per-episode files. 10 Hz synchronized head/hand RGB, state, relative actions including base deltas, end-effector pose, 100-sample six-axis wrist-wrench history and servo telemetry.
- Japanese LICENSE.ja.md is authoritative; English is translation. Commercial use is permitted for the entity agreeing to terms, but redistribution requires prior written approval.
- No journal DOI for the 2026 paper confirmed; do not invent one.
- Status: qualifying research/data resource, restricted access/no redistribution. Check main index before assigning any new P/D identifier; this is a release/terms addendum candidate.

## B. IAU-Bench
### Paper and data
- Dongqing Liu and Mengshi Qi, *IAU-Bench: A New Benchmark Towards Fine-Grained Industrial Anomaly Understanding with Multimodal Large Language Models*.
- arXiv:2612.43678v1, submitted 2026-12-27 15:15:52 UTC; arXiv page says accepted by AAAI 2027. arXiv DOI shown as 10.48550/arXiv.2612.43678 (DataCite registration pending), not a journal DOI.
- Paper licence notice: CC BY 4.0. Do not assume it covers upstream image assets.
- Built from eight existing sources: Real-IAD, PD-REAL, Manta, MIAD, CableInspect, IMDD-1M, BSData and 3CAD. The new benchmark comprises 28,688 sampled industrial images transformed into 91,308 paired normal-reference/query MCQs, 111 object categories, 362 defect categories, nine task types and 37.2M target tokens. New question annotations are paired with older source images; keep paper date separate from original dataset dates.
- Paper points to https://github.com/MICLAB-BUPT/IAU_Bench; repository is a locator, not evidence source for scientific claims. Public payload, immutable data revision and complete per-source rights were not independently established in this run.

### Actual AI experiments
- Anomaly-IAU-8B post-trained from Qwen3-VL-8B-Instruct using trace-to-answer SFT and rule-based GRPO.
- IAU-Bench: 90.2 accuracy / 67.2 BERTScore-F1; Qwen3-VL-8B baseline 70.9 / 29.3.
- External MMAD 1-shot average accuracy 84.20. Paper says MMAD-overlapping items were excluded from IAU-Bench and MMAD used for external transfer evaluation, not training.
- Ablations (accuracy/BERTScore-F1): without reasoning data 82.4/45.3; without CoT cold-start 78.2/42.1; without RL 84.3/60.0; full 90.2/67.2.
- Query-disjoint splits prevent test query images appearing in training. Still audit paired normal references and source-dataset lineage before claiming unseen-product generalization.
- Training: LoRA rank 16, alpha 16 on language modules, vision modules frozen; four RTX 4090 GPUs; SFT LR 2e-5, global batch 4, three epochs; GRPO 32 prompts/batch, eight responses/prompt, epsilon 0.2, beta 0.001, LR 2e-6.
- Status: candidate only pending public payload/version and upstream asset licence audit. No data downloaded, redistributed or hashed; no P/D identifier assigned.

## Sources
1. AIRoA author research page: https://research.airoa.io/publications/moma/
2. AIRoA official dataset: https://huggingface.co/datasets/airoa-org/airoa-moma-5k
3. AIRoA official storage bucket and release notes: https://huggingface.co/buckets/airoa-org/airoa-moma-5k
4. AIRoA official GENIAC outcome: https://geniac.meti.go.jp/outcomes/outcome-legacy-059/index.html
5. AIRoA paper: https://arxiv.org/abs/2611.40310
6. IAU-Bench arXiv record: https://arxiv.org/abs/2612.43678
7. IAU-Bench full text v1: https://arxiv.org/html/2612.43678v1
8. IAU-Bench data/code locator: https://github.com/MICLAB-BUPT/IAU_Bench

## Integrity
Metadata and analysis only. No third-party data payload included; no SHA-256 claimed.
