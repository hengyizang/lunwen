# TouchAtlas release and access audit — 2026-12-17

## Decision
Substantive release/licence update to existing P260 (arXiv:2612.13532); no duplicate paper ID and no D ID allocated in this batch. The HF dataset card now states CC BY-NC 4.0 and gated access by sign-in/request approval. This is stronger evidence than the earlier unlicensed/unclear snapshot, but the raw data are not openly downloadable without approval.

## Research and dataset
- Paper: *Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation*, arXiv:2612.13532 v1, first submitted 2026-12-08; DOI 10.48550/arXiv.2612.13532.
- Dataset: TouchAtlas, 32,081 multimodal trajectories, 105 tasks, 26 contact behaviors. It retains success, recovery, partial-success and failure episodes.
- Collection platform described by the paper: xArm 7, Robotiq 2F-85 parallel gripper, bilateral Xense G1-WS tactile sensors. The HF card describes per-episode Zarr v2 archives and synchronized vision, tactile, robot, gripper and wrist force/torque streams.
- Access: HF requires sign-in and access request; ModelScope OXT package route is documented, with up to 50 trajectories per ZIP. CC BY-NC 4.0 is stated on the HF card. No commercial reuse should be inferred.
- Release/version: no immutable HF commit or complete ModelScope published_manifest snapshot was independently captured in this run. Therefore do not represent the collection as a fully open, frozen public download.

## Actual AI experiments
TouchCompass integrates three time scales:
1. Slow visuo-tactile world action model jointly predicts future visual observations, tactile signals and actions.
2. Fast Contact-Reactive Action Correction (CRAC) corrects the executing action chunk from live tactile feedback.
3. Streaming Interaction Modulation (SIM) aggregates touch and corrections into an interaction state that conditions ongoing denoising of the next chunk.

The paper reports eight real-robot tasks, 20 trials per method/task in the detailed result table. Mean score: TouchCompass 73.75/100 vs strongest baseline N0-TWAM 50.75/100; pretraining on TouchAtlas raises mean to 79.75. Gear assembly: 85 vs 35. Only three task-level gains survive Holm correction (gear assembly, cucumber peeling, brush writing); bottle uprighting is 60 vs 65, so gains are not uniform. SIM reduces action-chunk boundary jump from 5.391 mm to 1.079 mm and RMS jerk from 47,380.54 to 6,411.76 mm/s³ in the reported comparison.

## Reproducibility and leakage cautions
- Keep each complete trajectory/episode, task, object instance and collection batch in one split; never split adjacent frames or synchronized sensor streams across train/test.
- The paper's public project page and HF card do not yet expose a verified immutable dataset revision plus complete package manifest in this audit.
- The reported 32,081 count is trajectories, not frames, independent objects or physical trials.
- Real-robot evaluation is on one xArm 7 / parallel-jaw gripper configuration; do not infer cross-embodiment generalization.
- Scores are task scores, not automatically binary success rates. The eight task results are not uniformly improved; only three per-task differences pass Holm correction.
- This run did not obtain gated approval or download raw data. No extraction, cleaning, local checksum or binary mirror is claimed.

## Admission
Update existing P260 only. Defer D registration until an immutable release snapshot, complete raw file inventory, and actual approved download are verified. Do not redistribute: CC BY-NC 4.0 permits non-commercial use subject to attribution and licence conditions, not unrestricted commercial use.
