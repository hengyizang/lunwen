# Bench2Dex / Tactile 2.0 — candidate audit
Date: 2026-12-20 (Asia/Shanghai)

## Decision
Candidate-only; no formal P/D identifier yet. The paper meets the AI-experiment threshold, and an updated dataset is publicly listed with an Apache-2.0 label, but the v2.0 dataset card is a default template and does not disclose file-level scope, episode counts, immutable revision, or component-level licensing. The updated dataset must not be assumed to be the exact data used for the paper's reported baselines.

## Paper and chronology
Yang et al., “Bench2Dex: Benchmarking Visuo-Tactile Bimanual Dexterous Manipulation Across Dexterous Hands,” arXiv:2609.15726 v1, first submitted 2026-09-14 15:22:59 UTC. DOI 10.48550/arXiv.2609.15726 (arXiv/DataCite DOI, not a journal DOI). Technical report. Project page describes a 2026/12 Tactile 2.0 release; ModelScope dataset page reports updated 2026-12-11. These are distinct dates and do not change the paper's first-publication date.

## Actual AI experiment
26 long-horizon bimanual tasks over 12 arm–hand embodiments; approximately 1.3K human-teleoperated simulated demonstrations. Eight synchronized modalities: RGB, depth, joint states, object states, tactile, 2D/3D boxes, occupancy grid. Baselines: ACT and Diffusion Policy trained from scratch; pi0.5 and GR00T N1.5 fine-tuned from pretrained checkpoints. Four channels: matched None, Equivariance-only, Invariance-only, Full. Seven perturbations cover background, tabletop texture, lighting, distractors, camera pose, object pose, table height.

Each task/policy/channel uses 50 rollouts: 26 × 4 × 4 × 50 = 20,800 evaluation episodes. Matched None mean SR: ACT 29.5%, DP 12.9%, pi0.5 27.3%, GR00T N1.5 48.5%. Full shift: 13.0%, 3.8%, 19.7%, 19.8%. Four-channel mean: 18.0%, 7.1%, 20.3%, 28.3%. These are evaluation rollouts, not independent retraining seeds. The paper explicitly says the tactile interface is simulated and does not reproduce a particular physical tactile sensor.

## Data release and version boundary
- ModelScope: https://www.modelscope.cn/datasets/Bench2Dex/Bench2Dex_tactile2.0
- Dataset label: Apache License 2.0; page reports 397.96 GB and updated 2026-12-11.
- The dataset card is a default template and says to inspect file metadata; it does not enumerate records, episodes, modalities, or a fixed revision. Do not infer that all 397.96 GB is the original 1.3K demonstration set or that all included assets inherit Apache-2.0.
- Project page and upstream repository announce Tactile 2.0 in December 2026 as improving tactile coverage and patch alignment across all 12 hands. A maintainer reply on issue #19 says the updated set improves tactile coverage/positional alignment. The old leaderboard tactile results were produced before this fix; maintainers said they would consider rerunning, not that reruns had been completed.
- The original paper's dataset is about 1.3K demonstrations; its exact release version, file inventory and license scope must be distinguished from the Tactile 2.0 package.

## Reproducibility and leakage
The upstream README documents Isaac Sim 5.1.0, Isaac Lab v2.3.2, PyTorch 2.7.0 CUDA 12.8, HDF5 episode recording and replay. Before training, exclude homing/return motion at or after meta/homing_start_sim_step from both training samples and normalization statistics. For valid generalization, keep source episodes and all replayed/rendered modalities together; split by episode/session and preferably task/scene/asset family rather than frames. The paper's None/Equi./Inv. channels share matched anchor episode indices; Full is independently sampled and is not paired. It reports 50 rollouts per cell but no independent training-seed variance. Task and embodiment are not factorially crossed.

## Critical tactile validity caveat
Upstream issue #19 documented reports of blank/near-empty tactile maps during obvious contact. A maintainer response says the Tactile 2.0 update improved tactile surface distribution and positional alignment. The reporter then noted the published tactile leaderboard results predated the fix; the maintainer replied that reruns would be considered. Therefore, do not treat pre-fix tactile leaderboard results as validation of Tactile 2.0 or as evidence of tactile benefit. Require non-zero/contact-aligned tactile sanity checks and fresh controlled ablations on the new data.

## Data handling
No files downloaded, extracted, cleaned, mirrored or re-distributed. No SHA-256 computed. 397.96 GB is not a suitable unverified mirror target. Candidate remains unnumbered pending a file-level manifest, immutable revision, release-to-paper correspondence and component license audit.