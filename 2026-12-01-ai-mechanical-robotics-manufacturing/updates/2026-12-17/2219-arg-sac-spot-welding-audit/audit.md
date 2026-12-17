# ARG-SAC robotic spot-welding study — evidence and claim audit

Audit date: 2026-12-17 (Asia/Shanghai)

## Primary source and chronology
- Omarov & Ibrayev, “Adaptive Reliability-Guided Reinforcement Learning for Robotic Manipulator Path Planning in Dynamic Industrial Environments.”
- DOI: 10.32604/cmc.2026.090141
- Publisher PDF: https://file.techscience.com/files/onlinefirst/2026/12.9/TSP_CMC_90141/TSP_CMC_90141.pdf
- Published online: 2026-12-09; received 2026-07-31; accepted 2026-11-23.
- Article is CC BY 4.0. This license applies to the article, not automatically to undisclosed training logs or code.

## Actual AI experiment
The method is Adaptive Reliability-Guided Soft Actor-Critic (ARG-SAC). It combines a distributional critic ensemble, a five-model dynamics ensemble, obstacle prediction, sensor-health and weld-quality predictors, separate motion/weld reliability estimates, reliability-balanced replay, CVaR-conditioned risk and an adaptive safety shield.

Publisher appendix reports:
- Webots + Open Dynamics Engine; 32 ms simulation step / 31.25 Hz.
- Six-DOF manufacturer-neutral manipulator, resistance spot-welding gun.
- 42-dimensional state and 7-dimensional action (six joint velocities + desired force).
- 1.0 million environment steps, five random seeds, maximum 500 steps/episode.
- ARG-SAC actor MLP 256-256; five distributional critics, 32 quantiles each; five dynamics models; replay buffer 1,000,000 transitions; batch 256.
- Baselines: PPO, DDPG, TD3, SAC, SAC + fixed shield, Multi-Level TD3 and Transformer Actor-Critic.

Reported abstract results: 98.1% task success, 0.16 ± 0.06 mm positioning error, 1.8 ± 0.6 N contact-force RMSE, 0.2% collision rate, weld-quality score 0.96. The paper also reports robustness to unseen workcell layouts, disturbances and sensor noise. These headline values must be interpreted against the evaluation protocol and not as a dataset-level benchmark result.

## Critical physical-validation correction
The paper itself states (discussion around Figure 11) that the physical setup is a **proof-of-concept integration, not a statistically powered production validation**. It describes one representative recorded execution. Aggregate endurance trials, manufacturer-specific payload qualification and cross-platform failure statistics were not retained in the experiment set.

Therefore:
- Do not describe 98.1% as a real-factory or physical-robot success rate; it is the algorithmic evaluation result, not a powered real-world estimate.
- The real robot evidence supports functional integration of perception, policy inference, motion and contact control only.
- The paper's abstract wording “industrial validation” is materially broader than the physical evidence described in the discussion.
- The unseen-workcell evaluation excludes static geometry, target coordinates, obstacle initial poses and random trajectory seeds from training/validation, but disturbances and sensor-noise families were part of domain randomization. This is withheld-layout robustness, not arbitrary factory transfer.
- The five-seed simulation protocol is reported, but the exact number of independent evaluation episodes per condition and confidence intervals for aggregate success/collision figures need a reproducibility supplement.

## Data and reproducibility status
- The publisher PDF provides architecture, hyperparameters and simulation configuration.
- No public raw trajectory archive, fixed train/validation/test episode manifest, code repository, model weights or machine-readable run logs were identified in the publisher article/PDF during this audit.
- The paper does not provide an independently accessible raw-data DOI in the inspected source.
- Consequently this is **not eligible for the user's main literature+dataset inventory** under the rule requiring accessible original data and reproducible split/version/licence. Keep as a research candidate only; do not allocate a P or D identifier.
- No data were downloaded, transformed or redistributed; no checksum is claimed.

## Reproduction checklist
1. Publish the Webots world, robot/spot-welder model and exact ODE/Webots versions.
2. Publish all five training seeds, evaluation seeds and per-episode logs.
3. Freeze the layout-level split and explicitly list excluded layouts.
4. Separate in-domain randomized disturbances from genuinely out-of-domain disturbance magnitudes.
5. Report real-robot trial count, failures, safety stops, weld inspection ground truth and operator interventions.
6. Compare against the fixed-shield SAC and non-RL industrial baseline on the same physical workcell.

## Decision
Candidate only; no new P/D number. The key contribution for this repository is the evidence correction distinguishing simulated aggregate performance from the single physical proof-of-concept execution.
