# P309 — ActuatorTwin: Physics-Guided Actuator Modeling for Sim-to-Real Transfer and Diagnosis

Audit date: 2026-12-20 (Asia/Shanghai)  
Domain: AI × mechatronics / robot joint actuation  
Paper first public: 2026-12-06, arXiv v1 (record timestamp 22:23:11 UTC)  
arXiv DOI: https://doi.org/10.48550/arXiv.2612.10060  
Paper: https://arxiv.org/abs/2612.10060

## Contribution and actual experiments

ActuatorTwin identifies reusable actuator dynamics from commanded inputs and encoder trajectories without external force/torque sensors or live actuator telemetry. It maps torque- and position-controlled robots into a common torque domain; separates gravity and reflected rotor inertia; learns compact per-joint static and dynamic asymmetric stick-slip friction MLPs; and uses validation-residual-matched Gaussian randomization during policy training.

Real platforms: Franka Research 3 (7-DOF, 1 kHz), SO-101 (6-DOF, 50 Hz), and OpenManipulator-X (position-controlled). The paper reports one frozen model per robot and task-agnostic reuse.

Quantitative evidence:
- Public NeuralActuator benchmark: 29 motion/payload tasks, 4-seed test means. On SO-101, ActuatorTwin has mean EE MAE 2.08 mm (worst-task 5.48 mm) and sliding external-force MAE 0.32 N; the compared NeuralActuator checkpoint reports 8.74 mm mean EE MAE and 0.41 N force MAE. On OMX weight tasks, ActuatorTwin mean EE MAE is 1.60 mm and force MAE 0.33 N.
- Physical hardware: FR3 EE RMSE 0.86 mm over 15 closed-loop validation rollouts (2-seed mean; no state resets); SO-101 fingertip EE RMSE 0.75 mm over 78 arm runs. These are trajectory-fidelity metrics, not task success rates.
- Transfer/diagnosis: SO-101 five-shape peg-in-hole completes 5/5 continuous assemblies in 406 s; FR3 plate insertion reaches 8/8 after diagnosing and fixing a 10–20 mm camera-to-simulation alignment error. These are small task demonstrations, not broad statistical task benchmarks.

## Data lineage and access

The public benchmark referenced by the paper is the already registered Neural Actuation Dataset (NAD), D51:
https://huggingface.co/datasets/frankzydou/NAD

Current official dataset card snapshot inspected 2026-12-20:
https://huggingface.co/datasets/frankzydou/NAD/blob/main/README.md
Current visible revision: 88838bc (full SHA recorded in the existing D51 row). License: MIT.

The current card enumerates 350 OpenManipulator-X trajectory assignments, 100 SO-101 assignments, and 35 Franka assignments = 485 assignments. Twenty nominal OMX condition assignments reuse trajectories listed in other categories, so the unique trajectory count remains 465. It reports approximately 319k OMX frames, 66k SO-101 frames and 33k Franka frames; 430 trajectories have video. This paper reuses D51; it does not establish a new dataset ID or a new dataset release.

The D51 data card specifies per-task train/validation/test repetitions for OMX and SO-101, and train/test payload trials for Franka. These are repeated trials of the same commanded task/payload, not held-out tasks, embodiments, or machines. The ActuatorTwin paper separately reports a 29-task public benchmark with 4 seeds; do not interpret this as a cross-robot held-out dataset test.

## Reproducibility and leakage/interpretation risks

- The method is calibrated per robot from generic motions; the paper does not claim one universal parameter set transfers unchanged across all robot embodiments.
- The 29-task benchmark is a public NAD task/payload benchmark. The paper reports 4-seed means, but task/trajectory grouping must be preserved; adjacent telemetry frames are highly correlated.
- SO-101/OMX force labels in NAD are payload-derived or sentinel-coded in some subsets; force MAE from the ActuatorTwin paper is specifically sliding-load estimation without force labels, not a supervised ground-truth score for every frame.
- FR3 measured joint torque channels are present in NAD, but ActuatorTwin emphasizes command/encoder identification; avoid mixing the separate NeuralActuator telemetry-supervised model's results with ActuatorTwin.
- Hardware trial counts differ by metric: FR3 15 closed-loop rollouts; SO-101 78 arm runs; task demonstrations 5/5 and 8/8. They are not interchangeable independent samples.
- The paper is an arXiv v1 preprint; no separate journal DOI or later peer-reviewed version was verified in this audit.

## Decision

Admit as P309 and link to existing D51. Do not create a new D number, mirror duplicate NAD data, or claim a new checksum. No source data were downloaded or modified in this audit.
