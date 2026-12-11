# 2026-12-11 14:19 — DOMINO / PUMA + IMPACT source correction

## Outcome
- Added P255 and D472 for the DOMINO dataset and PUMA paper.
- Corrected the canonical official IMPACT v1.1 dataset URL under existing P216 / D230. The current author project page links to KratosWen/IMPACT; the previously indexed introvoyz042 URL is no longer treated as canonical.
- No source data were mirrored. Download of one 102 MB DOMINO sample archive failed in this runtime; no extraction, cleaning, local SHA-256, or redistribution is claimed.

## P255 — identity and dates
- Title: Towards Generalizable Robotic Manipulation in Dynamic Environments.
- Authors: Heng Fang, Shangru Li, Shuhan Wang, Xuanyang Xi, Dingkang Liang, Xiang Bai.
- arXiv v1 submitted 2026-03-16; current v3 submitted 2026-06-30.
- Author project page states acceptance to ECCV 2026.
- arXiv-issued identifier: 10.48550/arXiv.2603.15620. This is not represented as a separate publisher DOI.

## D472 — source and scale
- Official dataset: https://huggingface.co/datasets/H-EmbodVis/DOMINO
- ModelScope page: https://modelscope.cn/datasets/H-EmbodVis/DOMINO
- HF dataset API reports main snapshot 8da54aa2e08b5b4d691ba79822c92f669144de83, lastModified 2026-03-27. Dataset directory page shows a later data upload commit e53ad94; inspected sample archive ARX-X5_clean_level1_50.zip is associated with file commit 7e4d5e0.
- Dataset card declares Apache-2.0. Dataset size is approximately 771 GB (HF) / 770.73 GB (ModelScope); rounded platform totals are not exact byte-level equality.
- Paper reports 117,000 expert trajectories, 35 dynamic tasks, and five embodiments: Franka-Panda, UR5-WSG, ALOHA-AgileX, ARX-X5, and Piper. The trajectories are generated in SAPIEN on top of RoboTwin 2.0; this is simulation data, not 117,000 physical-robot episodes.
- HDF5 trajectories contain synchronized multi-view RGB images, joint/action and end-effector state, with optional depth/point-cloud fields.

## Actual AI experiments
PUMA uses a Qwen3-VL-4B backbone, historical Farneback optical-flow context, and an auxiliary object-centric future-feature predictor supervised against frozen DINOv2-B/14 features. It is trained with behavior cloning plus a cosine feature-prediction loss.

Main Level-1 benchmark: DOMINO@0.1, clean ALOHA-AgileX setting, mixture of all 35 dynamic tasks. Each task is evaluated in 100 closed-loop episodes.

| Method | Success rate | Manipulation score |
|---|---:|---:|
| PUMA | 17.20% | 34.97 |
| OpenVLA-OFT with Qwen3-VL reimplementation | 10.86% | 30.49 |
| pi0.5 | 9.63% | 26.17 |

The 6.34-point gain is PUMA versus the same-backbone OpenVLA-OFT comparator (17.20−10.86), not a universal gain against every baseline.

Cross-level, 10-task subset: PUMA SR 10.5% at Level 2 and 4.6% at Level 3, versus pi0.5 7.9% and 1.6%.

Real-robot validation is separate from the 117k simulation corpus: two AgileX Piper arms, five tasks, 50 teleoperated demonstrations per task for adaptation, and 20 evaluation trials per task. Average SR: PUMA 42%, pi0.5 24%, ACT 7%, RDT-1B 8%.

## Split, leakage and generalization limits
- HF exposes a single train split. The paper does not publish a fixed episode-level train/validation/test manifest or evaluation seed list in the inspected release.
- The main closed-loop evaluation trains across the 35 tasks and evaluates those same tasks; the paper does not establish held-out-task generalization.
- Each task's 100 evaluation episodes have dynamically initialized object motion, but exact random seeds and a frozen test episode list were not found. Treat results as paper-defined benchmark evaluation, not a hidden immutable test set.
- Five robot embodiments in the dataset are not evidence that one policy was evaluated across all five. Main simulation training/evaluation is on ALOHA-AgileX; real-robot tests use Piper.
- SAPIEN/RoboTwin2.0 and third-party assets require their own upstream provenance/license checks before redistributing derived assets.

## Data safety and attempted sample extraction
- The HF folder page lists ARX-X5_clean_level1_50.zip at 102 MB. The file page reports SHA-256 46648b940d64d0c2af233aa7dc42bc68b543ca4d4caaa2d306a3a95e2770eda1 and flags numerous pickle imports.
- Download was attempted but failed due the execution runtime's network/DNS access. Consequently, the remote SHA-256 was not independently checked, the archive was not extracted, and no local sample was produced.
- Do not unpickle untrusted content without a restricted/safe loading strategy. The archive is too large for a small inline redistribution.

## IMPACT P216 / D230 correction
The author project page https://diwen.ai/IMPACT/ currently links to https://huggingface.co/datasets/KratosWen/IMPACT. The current card still identifies IMPACT v1.1, 112 trials, 13 participants, 39.5 video hours, and CC BY-NC-SA 4.0 for dataset assets. It reports approximately 201 GB, a 2.8 GiB quick-start sample, and v1.1 annotation/video changes from July 2026. The card documents trial-level co-assignment of all views and modalities, preventing cross-view leakage. The previous index URL introvoyz042/IMPACT is replaced with the currently linked canonical page. No data files were downloaded.

## Reproducibility
The paper gives model/training details: Qwen3-VL-4B initialization, 14D absolute joint action head, 15-step action window, 8 GPUs, per-device batch size 8, 100 epochs/up to 100k steps; PUMA uses four world queries, loss weight 0.05, four history/future frames at stride four. Authors provide code and data links, but the benchmark does not provide a frozen held-out task split or evaluation seeds in the inspected public dataset card. No independent rerun was performed.
