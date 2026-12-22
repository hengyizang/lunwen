# ArmnetBench v0.1 — labelled real-robot rollout corpus (2026-12-22 23:19 Asia/Shanghai)

**Status: high-quality candidate; formal P/D identifiers and core-index edit deferred because multiple same-day PRs contain conflicting pending identifier allocations.** This batch audits the public release of all labelled rollouts and its dataset licence/version details.

## Study and AI evaluation

Selvaraj, P., Uttini, L. & Kuosmanen, V. (2026), *Rollout then Recycle: 3,718 Labelled Real-Robot Episodes from Benchmarking 7 Policies on 12 Tasks*, arXiv:2611.03168v1, first submitted 2026-11-02. DOI: https://doi.org/10.48550/arXiv.2611.03168.

Seven policies were trained or fine-tuned per task on the same 50 teleoperated demonstrations and rolled out on the same cell: ACT, Diffusion Policy, SmolVLA, π0, π0.5, GR00T N1.7 and MolmoAct 2. The evaluation covers 12 tabletop tasks on low-cost SO-101 hardware, including eight single-arm and four bimanual tasks.

Across 3,118 policy rollouts: 724 strict successes (23.2%), 106 suboptimal completions (3.4%) and 2,288 failures (73.4%). Policy counts: π0.5 359 rollouts / 171 successes; π0 359 / 126; GR00T N1.7 360 / 106; Diffusion Policy 360 / 96; ACT 480 / 70; MolmoAct 2 720 / 92; SmolVLA 480 / 63. These are observed rollout counts, not a balanced, fixed-size per-policy test split.

## Original dataset release and version

Two official Hugging Face dataset repositories, both tagged v1.0 and both declaring Apache-2.0:

- Single-arm SO-101: https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101 — 2,499 episodes, 1,127,881 frames, ~15.7 h, 8 tasks; 915 successful / 1,532 failure / 52 suboptimal.
- Bimanual SO-101: https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_bimanual_so101 — 1,219 episodes, 743,964 frames, ~10.3 h, 4 tasks; 409 successful / 756 failure / 54 suboptimal.

Combined: 3,718 episodes, 1,871,845 frames, approximately 26 hours, three cameras per cell at 20 fps. The single-arm and bimanual releases are complementary partitions of the same ArmnetBench v0.1 corpus; do not add the paper's 600 teleoperated demonstrations again to the 3,718 total because they are included in it.

Native format is LeRobot v3.0. Each episode contains synchronized camera video, robot joint state/action and task text. Single-arm state/action are 6-D; bimanual state/action are 12-D. Both releases expose per-episode policy identity and human-assessed outcome labels. Dataset cards show v1.0 as the finalized release and advertise a small sample tag for inspection, but this run did not download it.

## Reproducibility and split / leakage audit

- The source paper says each task has 50 teleoperated demos. Seven policies were trained/fine-tuned on those demos and evaluated on the same cell.
- Target protocol was 30 rollouts per task-policy pair, but additional repeat sessions make some pairs 29–60 rollouts. Object placement was manually randomized before each rollout; no formal randomized seed or initial-pose manifest is described.
- The public corpus contains 600 demonstrations plus 3,118 policy rollouts. Dataset cards split the release into 2,499 single-arm and 1,219 bimanual episodes.
- This is not a conventional train/validation/test split: the evaluation rollouts are the benchmark outcomes and the demonstrations are the common per-task training data. For downstream reward-model or failure-classifier work, split by complete episode and preferably hold out policy identity and/or task. Never split video frames or the RoboMeter per-camera rows independently.
- Critical leakage risks documented by the authors: successful and suboptimal rollouts are trimmed at completion while failures continue until operator stop, so episode duration and trailing motion leak labels; clip or length-match inputs. The RoboMeter export duplicates each episode once per camera, so split by episode. One operator labelled all outcomes; initial object positions were not recorded; collection occurred in three co-located cells in one room. Camera misalignment/blurring may reveal policy identity.
- The paper notes the metadata does not mark which 2,518 rollouts form the original benchmark; extra MolmoAct 2 sessions are separable by policy repo ID, so the exact original leaderboard cannot be reproduced exactly from the release.

## Rights and redistribution

Both official dataset cards explicitly declare Apache-2.0. The complete data are large (single-arm card reports 60.6 GB; bimanual card 43.3 GB), so preserve official links rather than mirroring bulk videos. A small sample tag is advertised, but its exact file inventory/size and payload checksum were not verified in this run. No local SHA-256 is claimed.

## Decision

High-quality candidate for the formal robot dataset list: actual seven-policy real-robot evaluation, episode-level human labels, explicit v1.0 release and Apache-2.0 licence are all verified. Formal P/D identifiers and core-index edits are deferred solely because open same-day PRs currently reserve overlapping identifier ranges; do not allocate a speculative number or modify another PR's branch.
