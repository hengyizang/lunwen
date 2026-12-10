# ToucHD / AnyTouch 2 — evidence and reproducibility audit
Date checked: 2026-12-11 (Asia/Shanghai)

## Decision
Add P250 and D463 to the research index. The paper is an older first-publication (arXiv v1: 2026-02-10) paired with a later dataset release/update. Do not describe the paper as a December 2026 publication. The Hugging Face collection shows an update date of 2026-10-11; no immutable release tag or dataset DOI was found in the official dataset pages.

## Paper
- AnyTouch 2: General Optical Tactile Representation Learning For Dynamic Tactile Perception
- Authors: Ruoxuan Feng, Yuxuan Zhou, Siyu Mei, Dongzhan Zhou, Pengwei Wang, Shaowei Cui, Bin Fang, Guocai Yao, Di Hu.
- arXiv: 2602.09617v1, submitted 2026-02-10.
- https://arxiv.org/abs/2602.09617
- Model: video masked autoencoder with frame-difference reconstruction; tactile–vision/language alignment; cross-sensor object matching; action matching; 3D force and delta-force prediction.
- Offline benchmarks include TAG/Cloth object attributes, SparshBench force/pose/slip, and ToucHD Bench force prediction on unseen indenters. AnyTouch 2 reports TAG accuracy 76.97, Cloth 42.31, Sparsh slip F1 86.66/97.96 across DIGIT/GelSight Mini, force RMSE 87.80/80.83 mN; ToucHD Bench force RMSE 894.32/1051.03 mN.
- Real robot: tactile grasping, whiteboard wiping, USB insertion, chip moving; Diffusion Policy head with tactile encoders frozen; 20 trials per task.
- Leakage/holdout note: paper specifies ToucHD Bench uses 10 unseen indenters, with 3 selected for testing. It does not establish a universal unseen-device or unseen-task holdout. Real-world results are only 20 trials per task. Treat each contact sequence/indenter/object/task as the relevant grouping unit, not individual frames.

## Dataset
ToucHD total: 2,426,174 contact samples, three official subsets:
- Sim: 1,118,896 multi-sensor contact frames; 5 optical tactile sensors; 6 structured actions; 1,043 3D objects; 548 GB.
- Mani: 584,842 contact frames; 46 real manipulation tasks using modified FastUMI and two grippers with different tactile sensors; 352 GB.
- Force: 722,436 touch–force pairs; 5 sensors and 71 indenters; 366 GB.
Total listed storage: approximately 1,266 GB (sum of HF-reported subset sizes; not a compressed archive checksum).
- Dataset collection page reports updated 2026-10-11. This is an observed collection update date, not a verified first-release date.
- Dataset version: no immutable version tag or commit hash established in this audit; use the current official HF repositories and record that limitation.
- License shown on all three official HF dataset cards: MIT.
- Access is gated: user must sign in and agree to share HF account/contact information before files are exposed. Do not call this anonymous unrestricted download.
- Official repositories: https://huggingface.co/datasets/BAAI/ToucHD-Sim ; https://huggingface.co/datasets/BAAI/ToucHD-Mani ; https://huggingface.co/datasets/BAAI/ToucHD-Force
- No binary data were downloaded in this run; no extracted subset, local byte count, or SHA-256 is claimed. Dataset is too large for opportunistic mirroring (over 1.2 TB).

## Attribution and reuse
Attribute the dataset and AnyTouch 2 authors as listed in the paper and BAAI dataset cards. Dataset cards show MIT, but preserve each repository's access gate and check upstream license files/third-party assets before redistributing any extracted files. The Sim subset incorporates ObjectFolder and OmniObject3D object assets; their upstream terms must be checked separately before repackaging those assets.

## Sources and checked facts
See sources.md. GitHub was used only to check duplicate status and deliver this audit/index update, not as a discovery source.
