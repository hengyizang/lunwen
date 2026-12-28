# AIRoA MoMa 5k — paper and terms update audit

Audit date: 2026-12-29 05:19 Asia/Shanghai

## Finding
New paper: Ryosuke Takanami et al., “AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training”, arXiv:2611.40310 v1, first posted 2026-11-30 (not the older dataset paper arXiv:2509.25032).

Official author page: https://research.airoa.io/publications/moma/
Paper: https://arxiv.org/abs/2611.40310
Dataset: https://huggingface.co/datasets/airoa-org/airoa-moma-5k
Model: https://huggingface.co/airoa-org/airoa-pi05-hsr-base
AIRoA release announcement: https://airoa.org/updates/20260803/487/

## Actual AI experiment
The authors continually pre-train π0.5 using flow matching for 250,000 updates, global batch 2,048, on 64 NVIDIA H200 GPUs. The training corpus is internal: 4,046,550 primitive-action (PA) episodes / 15,952 hours, 75 tasks and 93 short-horizon-task templates. Language backbone frozen; action expert and action head updated; head/hand vision encoders receive rank-16 LoRA.

Released checkpoint fine-tuned for 50k updates on five downstream real-robot tasks. Reported PA-level validation: 60/70 successes (85.7%) across 14 PAs in five tasks; bottle 9/10, two bottles 19/20, box 9/10, microwave 13/20, mug 10/10. Each PA tested in five trials from designated initial state. This is not 85.7% end-to-end full-task completion. The paper also reports direct generic π0.5 fine-tuning at 35/42 (83.3%) with 200k updates; authors do not treat it as a controlled comparison because update budgets and trials differ.

## Public dataset — distinguish from training corpus
AIRoA MoMa 5k public success-only release: 1,184,259 PA episodes, 180,905,084 frames, 5,025.1 hours at 10Hz, from 44 HSR robots at five sites; 93 SHT templates, 531 defined / 358 observed PA labels, 425,518 reconstructed SHT instances. Two RGB views, robot state, base actions, end-effector pose, wrist force-torque history, servo telemetry. LeRobot v3.0 packed layout; approximately 4.0 TiB, 13,318 files. Collection period April 2025–January 2026.

The training corpus (15,952 h) is internal and separate from the public 5,025 h corpus. The released dataset is success-only; it cannot support failure-frequency estimation. It is train-only, single embodiment, long-tailed and site-imbalanced. For leakage-safe evaluation, group by complete SHT execution UUID; hold out full SHT templates and/or sites, not random PA episodes or frames.

## Material license change — 2026-12-25
The HF dataset card release notes say the terms changed on 2026-12-25 from research/development-only public terms to AIRoA Dataset Terms of Use D-01 v1 effective 2026-10-07. Current summary permits commercial use by the legal entity that accepts the terms, but prohibits redistribution of the dataset and derived datasets without AIRoA prior written approval. The Japanese terms are authoritative; English is a translation. Thus public accessibility is not open redistribution permission. Do not mirror, extract a redistributable subset, or upload data to this repository.

## Version and reproducibility
HF card documents v3.0 repacking of the same 1,184,259 episodes into LeRobot v3.0 (13,318 files rather than ~3.5 million); v2.1 per-episode files remain in companion bucket. 4,608 episodes have wrist-wrench padding. Current card has train only and no fixed test set. Check out immutable v3.0 tag / record resolved commit SHA before experiments; this audit did not download multi-terabyte payloads or compute file checksums.

## Decision
Qualifying new experimental paper + substantial clarification of data scope and terms. Add as a new paper record; do not create a new dataset identity for the pre-existing AIRoA MoMa release. No data copied. Do not confuse paper publication date (2026-11-30) with earlier dataset release (2026-07-31 / announcement 2026-08-03) or 2025 preliminary dataset paper (arXiv:2509.25032).
