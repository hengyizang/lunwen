# MotorSense — candidate audit (2026-12-30 02:19 Asia/Shanghai)

## Disposition
Candidate-only; do not assign P/D identifiers and do not edit the core index in this batch. The paper has real, reproducible AI experiments and an accessible dataset landing page, but the dataset's applicable research-use licence/terms are not exposed clearly in the current public HF metadata (which says `other`) and the current project page, paper, and HF card disagree on the headline duration/annotation counts. No files were downloaded, mirrored, or redistributed; no SHA-256 is claimed.

## Primary research record
Dessalene et al., “MotorSense: A Video-EMG Dataset of Motoric Representations for Action Understanding,” arXiv:2610.41127v1, submitted 2026-10-30; NeurIPS 2026. The arXiv v1 history is the publication-date authority. DOI shown by arXiv is the arXiv-issued DOI 10.48550/arXiv.2610.41127 (registration pending in the page snapshot); no separate proceedings DOI verified.

## What it contributes
Paired egocentric RGB video with bilateral forearm surface EMG and IMU. Each arm has an 8-channel dry-electrode EMG armband; EMG is 500 Hz / 24-bit, IMU is 6-axis at 50 Hz. Video is 10–30 fps and shares a clock with EMG. The dataset also has audio, camera pose/hand boxes for applicable Aria recordings, verb–noun action segments, and per-hand mesh contact intervals. This is human motoric evidence for hand-object manipulation representation learning, not robot joint/action trajectories and not a robot-control benchmark.

## Dataset scale — preserve conflicting official counts
- Current UMD project page / HF card: 370 recordings; 70.4 h; 5.97M JPEG frames; ~0.9 TB / HF 885 GB. 5,209 action segments on 85 recordings; 4,700 contact intervals on 57 recordings. The current project page says 18 Aria Gen1 recordings (22.0 h), 19 Gen2 (10.0 h), and 333 smartphone recordings (38.4 h).
- arXiv v1 abstract and Appendix 6.2 instead say 100 h; Appendix reports Aria 22.0 + 10.0 h and smartphone 68.0 h; 5,209 action segments and 4,700 contact intervals. The project page’s smartphone count is 333 recordings and 38.4 h, while the paper appendix describes 68.0 h. Do not silently reconcile 70.4 h and 100 h; current project page and HF card agree on 70.4 h.
- An earlier project-page summary at the top of the page exposes 10,418 action segments and 9,400 contact intervals, exactly double the current detailed HF/project-card values. Treat those as a likely two-hand/interval counting convention or stale page summary, not as a second independent dataset. The paper appendix and HF detailed card both support 5,209 and 4,700.
- HF viewer shows a 3.58k-row train table and 1.6k validation table (metadata/annotation rows, not video frames or raw signal rows). Do not treat viewer row count as dataset size.

## Actual AI experiments
1. Sensorimotor alignment: CLIP-style symmetric InfoNCE between Hiera-Base video and temporal-convolution + BiLSTM EMG/IMU towers; 1.5 s windows (random 1–4.5 s), 1024-D shared embedding, 180 epochs, global batch 328, AdamW; 4×H200, 512 GB RAM. The EMG/IMU branch is privileged supervision during pretraining; only the visual backbone is used downstream.
2. Action recognition: EPIC-Kitchens-100, Something-Something v2, Ego-Exo4D, and MotorSense. Frozen Hiera-B EPIC verb top-1 59.85 versus best RGB-only baseline 43.99 (+15.86 pp); noun 29.79 vs 24.73 (+5.06); action 21.29 vs 13.79 (+7.50). End-to-end EPIC verb 74.09 vs best baseline 70.42 (+3.67); MotorSense action 47.51 vs best baseline 42.83 (+4.68).
3. 3D hand reconstruction: ResNet-50 ArcticNet-SF. MPJPE reduced from 24.29 to 21.71 mm on ARCTIC; 24.28 to 19.65 mm on H2O; 30.85 to 28.39 mm on HOT3D. A-MPJPE also improves in each case.
4. Contact reconstruction: per-vertex IoU and contact AP on MotorSense contact-annotated recordings; three seeds are reported in Table 3 (details in paper).
5. Generative application: VQ-VAE motor codes (64 codes/s, 256-D, 64-entry codebook) condition CogVideoX-Fun I2V via HyperNetwork-predicted lightweight LoRA; 30k steps, 4×H200, batch 1. Paper's qualitative examples demonstrate fine-grained hand-motion conditioning; avoid presenting qualitative samples as a numerical benchmark.

## Split, leakage, and generalization
- Paper says held-out validation recordings exist for action and contact annotations; the project card links action train/validation CSVs and contact split JSON. Pretraining draws unlabeled windows from all recordings, so downstream validation is not a fully untouched corpus-level test.
- Contrastive batches are sampled from one recording at a time specifically to prevent the model exploiting recording/session identity as a shortcut; this is an important design choice.
- The paper states cross-subject evaluation is limited to motor-code prediction, not subject-disjoint downstream action recognition or 3D reconstruction. Activity-domain shift (assembly, cleaning, laundry) causes a larger drop than subject shift.
- Small convenience sample and device-fit selection bias: bands slip on slender wrists; authors explicitly state it is not population-representative. Avoid broad human-generalization claims.
- Video/EMG windows must be split by recording/session before overlapping-window generation; do not random-split adjacent windows or frames. Annotation counts are not independent participant counts.

## Licensing and release
- Current Hugging Face dataset page declares `license: other`; it does not expose a clear standard licence name in the visible metadata.
- The paper's NeurIPS checklist says the dataset is released under research-use terms stated in the appendix and alongside the data; it does not name a standard OSI/Creative Commons licence in the visible checklist. The anonymous 4open.science release and current public project page should be checked for the operative terms before any redistribution.
- Paper states written consent for research use/public release and documents de-identification; it also flags physiological EMG and egocentric home video as privacy/biometric-sensitive. It says faces were targeted by EgoBlur and manual review. Do not mirror raw media or create derivative subsets until the exact terms and data-release safeguards are inspected.
- Current project page offers download instructions and a 0.9 TB total; metadata/annotations can be requested separately and a single recording can be fetched. This does not itself establish redistribution permission.

## Reproducibility
Project page links paper, code, dataset, checkpoints. Paper appendix supplies architecture, preprocessing (10 Hz fourth-order zero-phase high-pass, per-record z-score), optimizer/schedule, seeds where used, and compute. EMG signal gaps/saturation/artifacts remove about 4% of candidate training windows. The paper reports raw EMG/IMU release and loader preprocessing.

## Decision
Strong candidate for the robotics/human–robot manipulation representation track, but not a formal dataset master-list addition yet. Required before promotion: inspect the live release's research-use terms and confirm whether current canonical total is 70.4 h or 100 h; reconcile the 333 smartphone recording / 38.4 h vs 68.0 h discrepancy; record immutable HF revision and per-file hashes if any legally redistributable subset is later selected. No source file or dataset subset was copied in this audit.
