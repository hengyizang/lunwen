# RoboPRO evidence and audit — 2026-12-07 02:47 Asia/Shanghai

## Decision
Added D220 and P206. This is a qualifying benchmark/data addition: the official Hugging Face training dataset exposes a CC BY 4.0 Parquet train split (2.91M rows), while the paper reports concrete policy experiments on the associated 80-task benchmark. No raw binary was copied into this repository in this run: the official dataset is multi-million-row, and the separately published baseline-results collection is 96.2 GB; the latter's license/third-party asset provenance was not independently established.

## Provenance and dates
- Benchmark project page labels its leaderboard/results snapshot **2026-09-10**. This is the earliest precise public snapshot date verified here, not an inferred upload timestamp.
- The full arXiv paper was first submitted **2026-11-20**, arXiv:2611.26971v1. It also acknowledges an earlier version at the RSS 2026 Data-Centric Robotics Workshop; the workshop version is not counted as a separate paper.
- HF training dataset card declares **CC BY 4.0**, Parquet, one `train` split, 2.91M rows. No conventional validation/test split is shown.

## Actual AI experiments
- Policies: π0, π0.5 and X-VLA.
- Benchmark: 80 bimanual tasks (60 atomic + 20 compositional), four SAPIEN simulated furnished scenes, dual-arm ALOHA-Agilex.
- Training demonstrations: 16,000 scripted cuRobo trajectories, 100 clean + 100 cluttered per task.
- Paper protocol: 20 clean and 20 cluttered evaluation episodes per task/model; separate held-out pool of 4,000 language perturbation instructions, disjoint from the 1,600 training paraphrases.
- Official project leaderboard clean snapshot: π0.5 SR/HSR 70.3/65.7%; π0 60.1/55.9%; X-VLA 49.5/46.7%; 1,600 trials per method over 80 tasks.
- Metrics: success rate (SR), collision rate (CR), hard success rate (HSR = success without unsafe contact). Paper also tests visual, language and object perturbations and clutter density.

## Leakage, validity and limitations
- HF exposes only `train`; do not describe it as a fixed train/test benchmark split.
- Evaluation instructions are disjoint paraphrases, but they share task semantics, the same four simulated scenes and the same task set. This supports robustness-to-perturbation claims, not held-out-task or cross-environment generalization.
- The 16,000 demonstrations are scripted planner trajectories, not human teleoperation or 16,000 independent physical experiments.
- Multiple episodes share task/scene/configuration structure; frame-level random splitting would leak temporal and scene information. Group by task, scene, and episode for any new split.
- Simulation-only (SAPIEN), no real robot/physical-site validation. Do not extrapolate directly to production manipulation safety.
- The project site says 1,600 trials/method for the leaderboard snapshot; paper methods describe 20 clean + 20 cluttered rollouts per task. Keep snapshot table and paper protocol distinct rather than mixing result vintages.
- Separate HF baseline repository reports 96.2 GB; it is not the same as the RoboPRO_data training repository. Its licence and any bundled third-party model/data rights were not verified, so no mirroring.

## Reproduction
Use the official project page for environment/install instructions, task definitions, perturbation configs, and per-task results. Use the official HF dataset for the CC BY 4.0 training Parquet data. Record exact downloaded HF revision and simulator/model checkpoints at experiment time; this audit does not pin a dataset commit hash because the rendered dataset card did not expose one during verification.

## Sources (primary)
1. Paper and full text: https://arxiv.org/abs/2611.26971 and https://arxiv.org/html/2611.26971
2. Official project page and leaderboard snapshot: https://robopro-bench.github.io/RoboPRO/
3. Official training dataset card: https://huggingface.co/datasets/RoboPRO/RoboPRO_data
4. Separate baseline evaluation bundle (96.2 GB; not mirrored): https://huggingface.co/datasets/JackLiu0406/RoboPro-Baselines
5. Official code/environment for reproduction only: https://github.com/robopro-bench/RoboPRO

## Local extraction
No local subset generated. The HF viewer showed example rows, but a page-rendered preview is not treated as a byte-faithful extracted source artifact. Full dataset is multi-million-row and not a small package; the 96.2 GB baseline bundle was excluded pending separate rights and reproducibility audit.
