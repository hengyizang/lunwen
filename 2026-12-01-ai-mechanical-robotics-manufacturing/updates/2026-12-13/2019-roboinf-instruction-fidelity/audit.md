# RoboInF — instruction-fidelity benchmark audit

Audit date: 2026-12-13 (Asia/Shanghai)

## Decision
Admit as P266 / D477. This benchmark distinguishes terminal task completion from compliance with execution-level constraints.

## Primary sources and dates
- Paper: Jiawei Guo, Yu Huang, Dijiang Dong, Yue Liu, Peiran Ren, Wei Shen, RoboInF: A Benchmark for Instruction Fidelity in Robotic Manipulation, arXiv:2611.30555 v1, first submitted 2026-11-23. DOI 10.48550/arXiv.2611.30555; no journal DOI verified.
- Official project/leaderboard: https://sjtu-deepvisionlab.github.io/RoboInF/
- Official dataset: https://huggingface.co/datasets/JGuo666/RoboInF-4K
- Official code/evaluator v1.0.0: https://github.com/SJTU-DeepVisionLab/RoboInF
- Dataset version: RoboInF-4K v1.0.0, identified by the official release/evaluator. Exact immutable HF commit hash was not captured; main is mutable.
- Official repo says v1.0.0 released in Nov 2026 but no exact day verified. Keep separate from paper first-submission date.

## Data
- 4,242 expert demonstrations; 8 base tasks; 63 instruction-branch types; 566 eligible scenes.
- Per-task split totals: 2,520 train, 861 validation, 861 test episodes/branches. Test contains 861 instruction branches, each evaluated in clear and randomized appearance domains. Test expert trajectories and official judgments are withheld.
- Dataset card reports 955,781 sample times and 3,823,124 synchronized images across four views (head, front, left wrist, right wrist); also robot states/actions, camera calibration, object/robot keypoints, task annotations, contact events and segmentation IDs. Image count is not episode count.
- Simulation-generated with RoboTwin 2.0. Released recordings and annotations: CC BY 4.0. Simulator, robot and scene assets retain third-party licenses and are not covered by the dataset license.
- Data URL: https://huggingface.co/datasets/JGuo666/RoboInF-4K

## Actual AI experiments
- Evaluated π0.5 and OpenWAM (zero-shot and trained settings), plus inference-only GPT-6 Astra and Qwen3.8-Flash.
- Task Success (TR) checks terminal goal only; Joint Success (JR) requires TR plus every applicable instruction constraint.
- Official 8-task clear-test macro mean: π0.5 c2c TR 79.3%, JR 52.4%; OpenWAM c2c TR 70.0%, JR 34.0%. Zero-shot means: π0.5 TR 0.6%, JR 0.3%; OpenWAM TR 9.0%, JR 2.1%. The π0.5 26.9-point TR–JR gap shows task completion is not instruction fidelity.
- Example: Press Buttons in Order, π0.5 c2c TR 92.6%, JR 62.0%; Sort Blocks in Order, π0.5 c2c TR 99.1%, JR 97.2%. Open Laptop remains difficult: π0.5 c2c TR 17.9%, JR 16.2%.
- Test-random changes textures/background/lighting while preserving geometry, objects, robot configuration, physics and camera.

## Split and leakage audit
- Split is scene-level, not random frames/windows. Official task page reports 566 eligible scenes and train/val/test counts 2,520/861/861. Validation and test use separate sets of 115 scenes. All sibling branches and derived views from one scene must remain in one split.
- Clear and randomized test domains reuse the same test cases; they are paired appearance conditions, not independent samples.
- Test expert trajectories and judgments are withheld. Score each evaluated policy using judgments from its own rollout; do not reuse expert labels.
- All evidence is simulation, not real-robot safety or sim-to-real evidence. Dataset docs caution that file-integrity checks do not prove complete annotation accuracy against acquisition records.

## Reproducibility
- Evaluator v1.0.0, Python >=3.10. Official download procedure and SHA-256 checks: https://sjtu-deepvisionlab.github.io/RoboInF/usage/install/
- Scoring semantics: https://sjtu-deepvisionlab.github.io/RoboInF/usage/scoring/
- Policy interfaces: https://sjtu-deepvisionlab.github.io/RoboInF/usage/policies/
- Reproduction requires matching RoboTwin runtime, simulator assets, physics, rendering, policy checkpoints and inference-server settings. Repo does not include model weights, training code or hosted scoring service.
- Runner emits executed actions; task-specific checker/replay creates judgments; score aggregates TR/JR. A one-case smoke test is not a benchmark result.

## Limitations / coverage
- Strong benchmark for language-conditioned procedural fidelity and physical execution constraints, not a real-world industrial dataset.
- No raw data was mirrored or redistributed in this update. No local extraction, cleaning or SHA-256 was performed; only the official release's checksum procedure is documented.
- No mechanical, mechatronics or smart-manufacturing candidate met the same complete evidence threshold in this run.