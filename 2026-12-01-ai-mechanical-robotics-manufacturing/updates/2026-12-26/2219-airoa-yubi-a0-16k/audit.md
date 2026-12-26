# AIRoA YUBI-A0-16K — candidate audit
Checked: 2026-12-26 Asia/Shanghai

## Decision
High-priority newly released robotics dataset candidate. AIRoA confirmed public release on 2026-12-14. Keep dataset release distinct from the associated A-0 paper (arXiv:2611.03815 v1, submitted 2026-11-02). Do not assign permanent D/P IDs until per-file version, license metadata and split protocol are verified.

## Primary sources
- AIRoA announcement: https://airoa.org/updates/20261214/925/
- Official dataset collection: https://huggingface.co/collections/airoa-org/yubi-a0-16k
- A-0 technical report: https://arxiv.org/abs/2611.03815
- Project/assets: https://a-0.airoa.io/
- AIRoA resources: https://airoa.org/resources/

## Dataset facts (release dated 2026-12-14)
- Name: yubi-a0-16k.
- 16,151 collection hours.
- Approximately 10.65 million subtask segments, mean 5.5 seconds.
- Approximately 1.74 billion timesteps at 30 Hz.
- Two wrist-camera videos (one per gripper), gripper pose and opening-width actions, task- and subtask-level language instructions.
- LeRobot format.
- Collected with YUBI handheld grippers; AIRoA explicitly says this release contains no robot teleoperation data.
- AIRoA says it is available for commercial and research use. The announcement does not state a standard SPDX/CC identifier; inspect each HF dataset card and notice before redistribution.

## Actual AI experiment (separate paper)
AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data, arXiv:2611.03815v1, submitted 2026-11-02. It reports ten real-robot tasks, mean success 78%, versus 27% for the strongest of four other VLA models post-trained on the same task demonstrations. Demonstrated platforms: bimanual Franka, TX-G2, OpenArm and UR. The authors state no robot teleoperation data, RL or on-robot corrections were used in training. Data, pretrained weights and post-training recipe are announced as released. The paper states post-training can be done in under four hours on one node with eight H200 GPUs.

The 2026-12-14 release note also says A-0 action-prediction error on held-out data decreases with increasing pretraining data volume. Exact held-out grouping, per-task success table, immutable dataset revisions and split manifests still require direct extraction from the full report and HF cards.

## License / redistribution
Official announcement explicitly permits commercial and research use, but does not specify a standard license identifier. Treat use as announced-permitted; redistribution terms are not fully normalized here. Do not mirror files until individual dataset cards/notices are checked. No data downloaded or re-hosted in this audit.

## Leakage / validity questions
- Verify held-out separation by collection session/task/object, not random adjacent timesteps or segments.
- Distinguish YUBI handheld human demonstrations from robot execution evaluation.
- Four embodiments show cross-embodiment deployment, but the aggregate 78% across ten tasks does not establish equal performance per platform.
- Check task/object/instruction overlap between post-training demonstrations and evaluation.

## Reproducibility
Promising: LeRobot format, public dataset collection, pretrained weights and post-training recipe announced; 8x H200 and <4h post-training stated. Incomplete: per-shard immutable revisions, checksums, full split manifest, exact evaluation table and machine-readable license metadata not independently captured.

## Date distinction
The dataset release is 2026-12-14. The associated A-0 preprint was first submitted 2026-11-02. These dates must not be conflated.
