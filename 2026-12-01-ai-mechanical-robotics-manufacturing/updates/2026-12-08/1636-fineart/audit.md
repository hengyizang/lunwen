# FineART audit — 2026-12-08 16:36 Asia/Shanghai

## Decision
Add D241 / P228. This is a new qualifying bimanual manipulation dataset and paper; exact-title/ID dedup against the current datasets.csv and papers.csv found no prior FineART entry.

## Primary sources and identity
- Paper: Jade Choghari et al., “FineART: Fine-Grained Annotated Robotic Trajectory Dataset and Vision-Language-Action Model for Bimanual Manipulation”.
- arXiv: 2609.36416 v1; first submitted 2026-09-29. DOI: 10.48550/arXiv.2609.36416. No journal/Version of Record DOI verified in this audit.
- Dataset: Hugging Face `lerobot/FineART`, LeRobot dataset v3.0. The public card does not expose a semantic dataset version tag; this record therefore fixes the observed card/schema snapshot to 2026-12-08 rather than inventing a v1.0 tag.
- Dataset license shown on the official HF card: CC BY 4.0. Attribution required.
- Scale AI Physical AI unit collected and annotated the data; co-release with Hugging Face LeRobot.

## Verified scale and units
- 40,543 teleoperated episodes; 185,534,500 frames; 1,718 hours; 533,913 human-written subtask annotations; 151 tasks.
- One Trossen Stationary AI / ALOHA-style bimanual robot embodiment, ALOHA2 grippers.
- Four synchronized RGB views (overhead, low, left wrist, right wrist), 360×640 at 30 fps.
- 14-dimensional state/action (seven dimensions per arm).
- Public dataset card reports 1.86 TB. The Lance-format mirror reports 1.89 TB; this is a repack/format-level storage figure, not a change in episode count.
- The full data is exposed as a single train split (0:40543); there is no official validation/test split.

## Actual AI experiments
FineART-VLA is a VLA initialized from the π0.5 family and trained to predict the next natural-language subtask and then produce actions. The paper reports:
- Spatial-instruction/disambiguation success: 32.0% baseline to 100.0% after mid-training on FineART subtask annotations.
- Unseen long-horizon task: 16.0% to 76.0% when step-by-step human subtask guidance is provided.
- Cross-embodiment transfer to I2RT YAM: after fixed 5k-step fine-tuning, FineART-midtrained initialization reaches similar performance with about one tenth the fine-tuning data of the compared baseline. Reported five-task YAM table varies by data budget; it must not be paraphrased as universal zero-shot success.
- Training recipe exposed by the official checkpoint card: 30% task-to-subtask prediction + 70% subtask-conditioned action training; 300,000-step schedule; AdamW peak LR 2.5e-5, 2,000 warmup steps, cosine decay to 5e-6; action chunk 50 steps and 10 flow-matching inference steps.
- The dataset card links the official model checkpoint and LeRobot training implementation. The checkpoint itself inherits Gemma/PaliGemma/π0.5 model-use terms; that is separate from the dataset's CC BY 4.0 license.

## Split, leakage and external validity audit
- Official data has only one train split. Do not claim the released dataset supplies a fixed benchmark split.
- The independent sampling unit is the complete episode, not a frame. All 185.5M frames are temporally correlated within 40,543 episodes; random frame splits would leak adjacent states, actions and repeated episode-level language annotations.
- For task generalization, hold out task IDs and, where possible, object/environment combinations; for embodiment transfer, hold out the entire robot embodiment and evaluate on YAM separately.
- The task mix is imbalanced: approximately 77% of hours are everyday pick-and-place/sorting, with the remainder a long tail of contact-rich tasks. Uniform frame sampling will further overweight long episodes and common tasks; use task-aware episode sampling.
- One source embodiment and one collection platform limit claims of broad cross-robot generalization. YAM is a separate downstream transfer experiment, not a new source-data embodiment.
- The headline success rates are author-reported physical evaluation results; the public dataset card does not provide a complete fixed episode-level test manifest or all raw rollout logs. Treat exact replication of every physical trial as limited by protocol/hardware access.

## Data handling
The dataset is 1.86 TB and not a small package. No download, extraction, cleaning, local subset, or checksum recomputation was performed in this run. No bytes were mirrored into this repository. The official HF access and streaming instructions are retained instead. The dataset card documents LeRobotDataset streaming and episode-index selection for reproducibility.

## Scope distinction
- FineART dataset: released LeRobot v3.0 artifact, snapshot audited 2026-12-08.
- FineART paper: arXiv v1 first submitted 2026-09-29.
- Model checkpoint: separately licensed under inherited Gemma terms; do not infer its license from CC BY 4.0 data.
