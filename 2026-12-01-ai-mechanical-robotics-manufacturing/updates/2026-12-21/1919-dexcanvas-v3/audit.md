# DexCanvas v3 / expanded public release — audit

Date: 2026-12-21 (Asia/Shanghai)
Direction: AI × robotics — dexterous hand-object interaction

## Decision
Register **P266 / D478**. This is a substantive paper revision and an expanded, machine-auditable public dataset snapshot, not a newly collected December dataset. The paper's first public version dates to 2025-10-17; v3 was submitted 2026-11-03. Keep those dates separate.

## Paper identity and version
- Xinyue Xu et al., *DexCanvas: Bridging Human Demonstrations and Robot Learning for Dexterous Manipulation*.
- arXiv:2510.15786; DOI: https://doi.org/10.48550/arXiv.2510.15786 (arXiv-issued DOI, not a journal DOI).
- v1: 2025-10-17; v2: 2025-10-23; v3: 2026-11-03.
- v3 is a 22-page DexGEM Lab technical report; do not describe it as peer-reviewed journal publication.

## AI experiments actually reported
- An object-geometry/manipulation-conditioned RL policy drives an actuated MANO hand in simulation to reproduce captured object trajectories and infer contact points/forces.
- The policy reproduces 87.5% of demonstrations; succeeds on 80.9% of rollouts from perturbed initial object poses; reports 72.5% success on six YCB objects absent from the capture set.
- A Diffusion Policy using DexCanvas contact features reports 82.2% success versus 67.5% without contact features over 18,522 trials.
- Contact-driven retargeting is also demonstrated on two dexterous robot hands. The headline percentages above should not be presented as physical-hardware success rates; they are policy/simulation evaluation figures unless a specific table establishes otherwise.

## Dataset identity, scale and access
Official dataset: https://huggingface.co/datasets/Dex-GEM/DexCanvas
- Current dataset card describes 111,857 complete right-hand trajectories, 55,442,683 frames and 96,484,004 contact records.
- 894 Parquet shards; trajectory payload 68,258,536,960 bytes (about 68.3 GB decimal).
- 32 raw action-label spellings mapped to 18 canonical labels; 22 object categories; eight MANO hand-shape identities.
- 21,079 deduplicated dual-camera captures, 22,212,754 JPEG images; archive bytes 889,081,047,040 (about 889 GB). The dataset card reports 958 GB total.
- A small official quick-start sample is 56 complete trajectories, 30,609 frames and 58,334 contact records; 38,437,202 bytes (about 37 MiB). It covers all 22 object categories, eight hand shapes and 18 canonical action labels.
- Release manifest schema_version 1.0.0. This is a schema version, not a semantic dataset version. No immutable semantic release tag or first-upload date was confirmed; pin file-level SHA-256 values from the official manifest for exact reproduction.
- Dataset license: ODbL v1.0. Hand/object assets have separate third-party attribution in NOTICE_ASSETS.md; do not assume ODbL automatically licenses every underlying asset.

## Important validity and leakage limits
- The released dataset is marked **train only**; no official held-out validation/test split is exposed in the dataset card. Build splits by capture/trajectory and object/category/hand-shape as appropriate; never split adjacent frames from a trajectory across train and test.
- A Parquet row is one complete trajectory; frames and contact records are nested, correlated observations, not independent samples.
- The 7,000-hour figure in the paper describes the hybrid expanded interaction corpus. It must not be confused with 7,000 hours of independent physical capture: the paper says it grows from 70 hours of optical motion capture through simulation/RL rollouts.
- Camera JPEG streams are provenance captures, not synchronized visuomotor observations: all 42,158 camera streams have timestamps_available=false, and camera intrinsics/extrinsics are not released. Do not claim frame-aligned camera-policy training data.
- Reproduction entry points include sample Parquet, trajectory index, action-label mapping, kinematic assets, Rerun replay script and integrity reports. The official manifest publishes hashes; no local copy was downloaded or independently re-hashed in this run.

## Data handling
No dataset bytes were mirrored into this repository. The 37 MiB sample is legally shareable only subject to ODbL and asset notices; this run did not download it, so no local SHA-256 or extraction result is claimed. The official source and exact sample size are preserved instead.
