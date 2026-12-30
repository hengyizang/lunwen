# HandsOn: post-paper data and evaluator release update

Audit time: 2026-12-31 02:19 Asia/Shanghai

Primary source: https://github.com/TsinghuaC3I/HandsOn

## Confirmed additions in current author repository
The current author README records the following 2026-12-12 release/update items:
1. Privileged PhysX/Wuji1 poses, velocities, and joint states for all 6,053,555 frames, with a three-view RGB-D reconstruction tool and checks against original videos.
2. Newton visual replay for Wuji Hand 2 and Sharpa Wave W02 across all 50 Core tasks, using the same task scenes and calibrated cameras.
3. A separate 10,000-trajectory Newton release for ROKAE AR5 + Sharpa Wave W02, recorded with SolverSteel at 30 Hz.
4. A folding-fan example and task-coverage/occlusion notes for the AR5 + W02 release.

The repository also reports a GPT-6.3 Astra zero-shot EEF controller result of 110/660 (16.7%) with a 100-call budget per trial. This is distinct from earlier GPT-6 and GPT-6.2 runs and must be kept as a separate model/version result.

## Evaluator version
HandsOn v1.1 is dated 2026-12-21 and revises seven tasks' interaction or scoring rules. The repository explicitly states that existing leaderboard scores/ranks remain unchanged and correspond to the evaluator versions recorded at submission. Do not retroactively compare v1.1 task results with older scores without rerunning under a common evaluator.

## Corpus separation and leakage controls
- Original paper corpus: 18,000 PhysX/Wuji1 demonstrations, 15,178 train / 2,822 validation.
- Newton/Wuji2 release: separate 10,000 raw trajectories.
- Newton/AR5 + Sharpa W02 release: separate 10,000 raw trajectories.
- These releases must not be concatenated into the paper's original 18,000-episode split without a new documented split and deduplication protocol.
- Transfer-16 remains evaluation-only with no target-task demonstrations.
- The 10k Newton releases are 200 trajectories per Core task and selection details are release-specific; do not assume they are unbiased random samples.

## Reproducibility
Author repository documents Isaac Sim 5.1.0.0, Isaac Lab v2.3.2 / package 0.54.2, Python 3.11 for default PhysX, and a separate Python 3.12 / Isaac Sim 6 environment for optional Newton evaluation. Exact task/model commands and archived paper-trial input restoration are documented in the repository.

## Disposition
Update existing HandsOn audit PR #459; do not create a duplicate P/D record. No raw trajectories downloaded, mirrored, or locally checksummed in this run.
