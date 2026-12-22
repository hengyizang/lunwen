# Candidate audit — AIRoA MoMa 5k mobile manipulation

**Status:** candidate-only; no P/D identifier assigned.  
**Review date:** 2026-12-22 (Asia/Shanghai).  
**Primary direction:** AI × robotics / mobile manipulation.

## Why it matters
AIRoA MoMa 5k is a substantial real-robot mobile-manipulation release: 1,184,259 successful primitive-action episodes, 180.9M frames and 5,025 h from 44 Toyota HSR units at five sites. It combines head/hand RGB, robot state, relative whole-body action, wrist force-torque history and task-chain metadata. The release is unusually useful for navigation-manipulation coupling and contact-aware policy research.

## Gate decision
Do **not** add to the formal main list yet. The paper's released π0.5 checkpoint was continually pre-trained on a separate **internal 15,952-hour collection**, not on the public 5,025-hour AIRoA MoMa 5k artifact. The public artifact is a later, success-only subset from the same 75 tasks/93 templates. The paper's real-robot downstream fine-tuning experiment is genuine AI evidence, but the public dataset itself is not the exact training corpus behind the reported CPT checkpoint. In addition, the dataset is governed by custom research-only terms that prohibit redistribution, and it is train-only without a predefined held-out benchmark split.

## Main links
- Paper (arXiv v1): https://arxiv.org/abs/2611.40310
- Full text: https://arxiv.org/html/2611.40310v1
- Author research page: https://research.airoa.io/publications/moma/
- Official dataset: https://huggingface.co/datasets/airoa-org/airoa-moma-5k
- Official checkpoint: https://huggingface.co/airoa-org/airoa-pi05-hsr-base

See `audit.md` for detailed experiment, dataset, licensing, split and leakage review; `sources.md` records primary-source evidence. No raw data were downloaded, mirrored, transformed or hashed in this batch.
