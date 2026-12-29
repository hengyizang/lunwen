# AIRoA-0 / YUBI 16K — qualified dataset and robot-policy audit
Checked: 2026-12-30 00:19 Asia/Shanghai

## Decision
Add as P266 / D477. This is a distinct release from AIRoA MoMa (the earlier 5,025-hour dataset) and from YUBI 16K's robot-embodied test episodes. The public dataset is access-gated by click-through terms; it is not an OSI-style open licence and must not be mirrored or redistributed. The main-list entry preserves the official access route and exact contractual limits.

## Publication and release chronology
- Technical report: Wu et al., *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*, arXiv:2611.03815; first arXiv posting 2026-11-02 (technical report labelled November 2026). No journal DOI verified; cite the arXiv identifier, not a fabricated DOI.
- AIRoA model announcement: 2026-11-06.
- Full YUBI AIRoA-0 16K dataset announcement/release: 2026-12-14. This is the dataset release date, not the paper's first-publication date.
- Five-part Hugging Face collection; LeRobot v3.0. The opened Part 2 shard card identifies 1,672,464 episodes, 224,146,300 frames, 2,075.4 hours at 30 Hz, 921 tasks, two 480x640 RGB wrist-camera streams and 78 features. These are Part 2 figures, not totals for the whole collection.

## Dataset scope
- Whole collection: 16,151 hours, approximately 10.65 million subtask segments (mean 5.5 s), approximately 1.74 billion 30-Hz timesteps.
- Two wrist cameras; per-gripper pose and opening width; task-level and subtask-level language instructions.
- Collected with YUBI handheld grippers operated by people; no robot teleoperation data in this corpus.
- Five separate HF dataset repositories; access approval to one part does not grant access to the other four.

## Actual AI experiments
- A-0 is built from the π0.5 base, with corpus pretraining, task post-training, visual-evidence gating learned from action loss, stage prediction and streaming action decoding.
- Ten bimanual real-robot tasks on a Franka at a site where no training data were recorded; each task averaged over 15 trials, with partial credit for partial completion. Mean reported success: 78%.
- Four comparison VLA models, post-trained on the same task demonstrations, scored 14–27%; the paper reports A-0 highest on every task. Comparator numbers are each model's best over multiple tested action horizons, frequencies and update counts, whereas A-0 used one recipe across tasks; retain this comparison asymmetry.
- Same weights demonstrated on Franka, TX-G2, OpenArm and UR with the YUBI gripper/cameras. These demonstrations are not equivalent to a balanced cross-embodiment statistical benchmark.
- Scaling experiment pretrains on 6.25%–100% of the corpus; uses held-out demonstrations for action-loss evaluation. The same 16 task sets are excluded from each pretraining sample before post-training. This is evidence for a data-scaling relationship, not a full user-level/scene/object leakage audit.

## Access, licence and redistribution
- HF dataset card requires login, request form and explicit acceptance before files are accessible.
- Governing terms: AIRoA Common Dataset Terms of Use D-01 v1, effective 2026-10-07; Japanese text is controlling. Individual Data Sharing Provisions (Philippines) v1 effective 2026-12-11 also apply.
- Commercial and non-commercial research/development use is permitted for the legal entity that accepts the terms; permission is not automatically extended to affiliates, collaborators or contractors.
- Dataset and derived datasets may not be redistributed, publicly served or made available to third parties without AIRoA's prior written approval. The personal-data provisions cover physical appearance/body parts/movements of Philippine data-collection operators; do not attempt identification/re-identification or tracking.
- Therefore no raw file, subset, frame, derivative dataset, or checksum-bearing mirror was downloaded or uploaded to this repository. Retain the official HF collection links only. A checksum is not claimed.

## Reproducibility and caveats
- Official page links technical report, pre-trained weights, post-training code and YUBI collection hardware/software.
- Authors state new-task post-training takes under four hours on one node of eight H200 GPUs.
- Main real-world evaluation uses a new collection site; the public page states 10 tasks × 15 trials and partial credit. Per-task raw trial outcomes and a machine-readable test manifest were not independently verified in this audit.
- Exact subject/collector, object-instance and episode grouping for the corpus pretraining holdout is not fully documented in the accessible summary; possible person/object/session leakage remains an unresolved audit question.
- This dataset is distinct from AIRoA MoMa's previously audited 5,025-hour resource and from other YUBI releases. Do not merge their counts or terms.
