# P266 / D477 — DextraVerse tactile-rich bimanual manipulation

**Audit date (Asia/Shanghai):** 2026-12-19. **Status:** new main-list entry; dataset not mirrored or downloaded; no local SHA-256 computed.
**Scope:** AI × robotics / mechatronics: bimanual manipulation, dexterous hands, tactile sensing and control.

## Paper identity and date
- Xiangyu Chen, Chuhao Zhou, Jiaxiao Shi, Yuxuan Hu, Yue Yang, Jianfei Yang, “DextraVerse: A Unified Platform for Tactile-Rich Bimanual Dexterous Manipulation”.
- arXiv [2612.25982v1](https://arxiv.org/abs/2612.25982v1), first submitted 2026-12-16 06:25:52 UTC.
- arXiv DOI [10.48550/arXiv.2612.25982](https://doi.org/10.48550/arXiv.2612.25982); preprint DOI, not a journal DOI.
- [Author project](https://ntumars.github.io/DextraVerse/); [full paper HTML](https://arxiv.org/html/2612.25982v1).

## Dataset, version, size and license
- Author [dataset specification](https://ntumars.github.io/DextraVerse/dataset/); official HF card [ntumars/DextraVerse_OXT](https://huggingface.co/datasets/ntumars/DextraVerse_OXT). The project download button also points to [ntumars/DextraVerse](https://huggingface.co/datasets/ntumars/DextraVerse): record the actual repo ID and immutable revision because these slugs differ.
- Author page lists 617 episodes and 290,533 frames across five tasks: real pick-cube/place-box 261 episodes (138,382 frames); real unscrew-bottle-cap 56; simulated handover, pick-and-place and stack-cube 100 each.
- Modalities: camera images, joint states, end-effector poses, actions and tactile maps for both hands. Real cameras: head and both wrists, 320×240; tactile maps 24×24 for all ten fingertips with per-finger force vectors. Simulation cameras 224×224 and synthetic deformation maps/contact forces.
- HF card declares CC BY 4.0. Attribute the authors and retain license notice; do not infer that third-party assets or software dependencies inherit this license.
- Author page lists task Zarr archives around 3.5–42 GB and a SHA256SUMS.txt verification procedure. No archive was downloaded in this run, so no local checksum is claimed.
- Dataset version/date: the inspected page exposes the current dataset size but no independent immutable version identifier or verifiable first-release timestamp. Record this as the author’s current public snapshot accessed 2026-12-19; do not conflate the paper’s 2026-12-16 first-submission date with dataset publication.

## Verifiable AI experiments
### Imitation learning tactile ablation
- Simulated pick-and-place, handover and cube-stacking; 30 teleoperated demonstrations per task.
- Flow-matching policy, 1,000 epochs, seeds 42, 123 and 456. Six settings: no tactile; force magnitude; force magnitude+direction; deformation maps; maps+force magnitude; all three.
- Force magnitude+direction improves mean success over no tactile on all three tasks: pick-and-place 36.7→42.2%; handover 16.7→18.9%; stacking 1.1→2.2%. Authors note some differences are small relative to variability.
- Deformation maps alone reach 52.2% on pick-and-place but fall below baseline on handover and stacking; richer tactile input is not a universal gain.

### Reinforcement learning
- PPO/asymmetric PPO. Cube grasping, in-hand rotation and bimanual rod lifting use 8,192 / 8,192 / 4,096 environments and 300M steps each; tool-use uses 6,144 environments and 5B steps.
- Evaluation uses 256 environments and 600 rollout steps. Within each task, settings hold task configuration, rewards and curriculum fixed, while input dimensions/encoder capacity vary.
- Force magnitude+direction exceeds the no-touch baseline on all three single-stage task means. Deformation-map benefits depend on task and checkpoint. In tool use, all map variants exceed baseline at reward-best checkpoint, but T5 drops from goal-reaching 2.50 to 0.48 at final checkpoint; two of three T5 runs show collapse near 3.58–3.95B steps.
- Map inputs increase peak VRAM about 13–33% versus no-touch; force features change it by at most about 1%.

### Real robot
- Dexmate Vega: two 7-DoF arms and two 22-DoF Sharpa hands, 58 DoF total.
- Simulation-trained RL hand skills assist real teleoperation; authors report about 75 demonstrations/hour per operator.
- A policy trained on 261 real cube-to-box demonstrations succeeds in 5/20 physical trials (25%). This real test has no matched no-tactile policy and only 20 trials; it does not establish a causal real-world tactile benefit. The 56-episode bottle-cap dataset must not be confused with the reported 5/20 cube task.

## Split, leakage and reproducibility risks
1. Public project page reports task-level episode totals, but the inspected public material did not establish a complete episode-ID train/validation/test manifest for every paper experiment. Never randomly split adjacent frames from one episode.
2. The 30 demonstrations per simulated IL task are the experiment’s training count, not the 617-episode dataset size.
3. Real and simulated data share robot/action conventions but differ in cameras and tactile sensing; report domain explicitly in cross-domain experiments.
4. Real tactile sensing and simulated deformation maps are not identical physical measurements; naive fusion risks sensor-domain shift.
5. RL reproduction must record environment count, steps, reward/curriculum, seeds and checkpoint-selection rule.
6. HF viewer currently reports a schema/streaming CastError. This alone does not prove underlying Zarr archives are corrupt; download and verify against the author checksum file.
7. Dataset download slug differs between the project button and paper/HF card. Pin repo ID, commit SHA and file hashes before replication.

## Actions in this run
- Searched the repository for DextraVerse / 2612.25982 and checked the latest 100 user PRs; no prior record found.
- No raw data copied: archives are multi-GB and were not downloaded or hash-verified.
- This record contains source-grounded paper/dataset audit only; no claim of data cleaning or local SHA-256 verification.