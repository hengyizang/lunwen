# P289 / D499 — AIRoA-0 and YUBI 16K dataset audit

Audit date: 2026-12-15 (Asia/Shanghai)

## Primary sources and chronology
- AIRoA-0 technical report: arXiv:2611.03815 v1, first submitted 2026-11-02: https://arxiv.org/abs/2611.03815
- Author project page/report and results: https://a-0.airoa.io/
- AIRoA dataset release announcement: 2026-12-14: https://airoa.org/updates/20261214/925/
- Five-part Hugging Face collection: https://huggingface.co/collections/airoa-org/yubi-a0-16k
- Examined part 3/5 card: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-03-2k0

Paper/model chronology is separate from dataset chronology: the A-0 technical report was first submitted on 2026-11-02; the full five-part YUBI-A0-16K dataset release was announced on 2026-12-14. Do not call the dataset a November release.

## Dataset scope and units
AIRoA reports 16,151 recorded hours, approximately 10.65 million subtask segments (mean 5.5 seconds), and approximately 1.74 billion timesteps at 30 Hz. Two wrist-mounted RGB cameras are used, one on each gripper; actions contain each gripper's pose and opening width; language is provided at task and subtask levels. Format: LeRobot v3.0.

The five-part collection totals approximately 59 TB according to the Data Sharing Schedule. The inspected part 3/5 card reports 961,059 episodes, 217,424,428 frames, 2,013.2 hours at 30 Hz, 805 tasks, two 480x640 RGB H.264 views, 78 features, and approximately 7.8 TB. These part-specific counts must not be mistaken for the whole collection. Access to each part is separately requested; approval for one part does not grant access to the others.

## Actual AI experiments
A-0 starts from π0.5 and uses a common bimanual model across supported robot embodiments. The system uses two wrist views, a learned visual evidence budget, task/subtask language, stage prediction and recent-motion memory, and streaming action generation.

On ten bimanual tasks on a Franka at a site where none of the training data was recorded, A-0 reports 78% average success, compared with 14–27% for four other VLA models post-trained on the same task demonstrations. Each task averages 15 trials; partial completion receives partial credit. The author page also reports demonstrations on TX-G2, OpenArm and UR with the same weights/gripper-camera interface.

Scaling experiment: pretraining on 6.25%–100% of the corpus, same batch size and full-run schedule; checkpoints at 100,000 steps are post-trained on the same 16 task sets, whose demonstrations were not sampled by any pretraining run. Held-out demonstration action loss falls with more pretraining data. This is a held-out demonstration/action-loss study, not a substitute for the 10-task physical-robot success evaluation.

## Split and leakage audit
- Positive: the physical evaluation site is explicitly distinct from all data-collection sites.
- Positive: the scaling study says the 16 post-training task sets were not sampled by the pretraining runs.
- Unresolved: the public report page does not expose a complete immutable episode-level train/validation/test manifest, nor enough participant/session-level split metadata to independently reconstruct all corpus splits.
- Unresolved: the ten-task real-robot score is based on 15 trials/task and partial-credit scoring; report it as task-level physical evaluation, not a large independent test set.
- Cross-embodiment demonstrations do not by themselves establish a controlled leave-one-robot-out evaluation.

## Access and legal terms
The Hugging Face repositories are gated. Each part requires login, a form, and acceptance of:
- AIRoA Common Dataset Terms of Use D-01 v1, effective 2026-10-07 (Japanese text is controlling);
- Data Sharing Provisions (Philippines) v1, effective 2026-12-11, applying as individual conditions to the five-part YUBI-A0-16K release.

The terms allow an authorized user commercial and non-commercial research/development use, subject to conditions. They do not grant an open CC/OSI license. Redistribution of all or part of the dataset and derived datasets is prohibited without AIRoA's prior written approval. Raw data designated as requiring a separate agreement is outside the general D-01 grant; model weights, checkpoints and source code have their own terms. Access is per part. The Philippines provisions identify personal data in operators' physical appearance/body parts/movements in images/video, masking where practicable, impose security and privacy duties, and require 24-hour incident notification. No data was accessed, downloaded, mirrored, extracted or redistributed in this audit; no SHA-256 is claimed.

## Decision
Qualifies as a major source-grounded robotics dataset/model release for the research index because the official gated raw-data access path, scale, terms, and actual AI evaluations are documented. Preserve only the official collection/part links. Do not copy any raw or derived dataset files into this repository unless written redistribution permission is obtained. This record is metadata and research audit only.
