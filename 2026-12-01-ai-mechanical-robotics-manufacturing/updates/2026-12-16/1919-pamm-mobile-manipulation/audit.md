# P294 / D502 — PAMM preference-aligned mobile manipulation audit

Audit date: 2026-12-16 (Asia/Shanghai)

## Identity and chronology
- Paper: Xinshuai Song et al., “How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation.”
- arXiv:2612.02116v1, first submitted 2026-12-01 16:04:46 UTC; arXiv-issued DOI 10.48550/arXiv.2612.02116. This is a preprint identifier, not a journal DOI.
- Dataset releases are later than the paper: RoboCasa simulation trajectories and 80 real-robot evaluation recordings announced 2026-12-08; Unitree G1-D VR demonstrations announced 2026-12-09; code/collection/evaluation harness released 2026-12-15.
- Three data components are grouped under D502 as one PAMM benchmark suite but must not have their counts added indiscriminately.

## Official data components and units
1. **pamm-franka-simulation** — 2,284 successful Franka Panda + Omron mobile-base trajectories, 11,479,248 control steps. The 2,284 comprise 491 original + 1,793 newly executed augmentations; these are episodes, not independent physical robot trials. Four preference subsets: functional 501, categorical 569, greedy 603, safety 611. Dataset card describes the public release as training demonstrations; paper separately reports 204 held-out trajectories from 8 kitchens (20 train kitchens, 8 held-out kitchens). Do not claim those 204 are in the public train repository.
2. **pamm-g1d-realworld** — 402 human VR-teleoperated Unitree G1-D demonstrations, 1,087,587 robot frames/time steps at nominal 30 Hz, about 10.1 h and 25.07 GB decimal. Three RGB camera streams per frame plus state/action and preference metadata. All 402 are in the train split; there is no training-dataset validation/test split.
3. **RealRobot_G1D_Evaluation** — separate 80-trial evaluation set: two trials for each of 4 preferences × 5 layouts × 2 control modes; 240 first-person robot videos and 80 third-person videos; 90.4 GB total. This is evaluation evidence, not additional training demonstrations.

Dataset cards identify MIT for the demonstration/evaluation datasets. The paper's arXiv HTML is CC BY 4.0, but that paper licence does not supersede the separate dataset-card licence. Simulator assets are explicitly distributed under their own terms; do not assume all RoboCasa assets are MIT.

## Actual AI experiments
- Simulation: behavior cloning/fine-tuning of π0.5 and SmolVLA (30,000 updates, seed 42), GR00T N1.5, Light-WAM; Flow-SDE PPO adapts π0.5/Mix using dense history-aware process rewards. Five generalist action models and language-guided agent harnesses are benchmarked.
- Core task: long-horizon mobile manipulation across 2–4 surfaces and 4–6 objects under four process preferences: functional, categorical, greedy, safety. Metrics include SR, SPL, ISR, CSR, continuous preference compliance (PC), terminal preference satisfaction (PS), collisions and step-budget use.
- Reported simulation result: Flow-SDE PPO raises π0.5/Mix Safety PC from 8.62% to 76.04%; independent subgoal success after RL is 52.04% functional, 52.35% categorical, 48.33% greedy, 56.50% safety. Important counterexample: in a paired Safety comparison full-task success fell from 20% (2 episodes) to 10% (1 episode), despite ISR increasing 45%→54%.
- Real Unitree G1-D: π0.5 fine-tuned on 402 demonstrations; 10 tasks × 4 preferences × 2 modes = 80 trials. **Zero of 80 trials returned every object to its designated destination**. Partial completion and preference scores are reported; e.g. categorical PS 25% direct vs 35% harness, but ISR 15.5% direct vs 6.5% harness. Do not present this as successful end-to-end task completion.

## Split and leakage / reproducibility risks
- Simulation public training corpus is 2,284 episodes; paper's held-out 204 episodes are drawn from 8 reserved kitchens and have greater five/six-object complexity. Keep the kitchen-level holdout; do not randomly split frames or augmented trajectories. All augmentations from a source layout/request must remain grouped when constructing a stricter independent evaluation.
- Real-world 402 episodes are all train; no held-out demonstration split is supplied. The separate 80 evaluation trials are distinct captures, but only five physical layouts and two rollouts per preference/layout/mode limit statistical power. Do not treat 320+ video files as independent trials.
- Simulator and real-robot embodiments differ (Franka+Omron vs Unitree G1-D); cross-domain performance is not equivalent to a controlled cross-embodiment test unless task, cameras, action spaces and preference annotations are aligned.
- The 20 Hz simulator control and nominal 30 Hz real robot control should not be conflated.
- The benchmark reports 234 simulated test task configurations (161 unseen layouts in seen kitchens and 73 layouts in unseen kitchens); this count is not the same unit as the 204 held-out demonstrations.

## Redistribution and local handling
- Official dataset cards: MIT. Reuse attribution and retain upstream notices. Simulator assets are separate and retain upstream licences.
- No archive was downloaded or mirrored in this run. The smallest clearly documented raw-data component is still 25.07 GB; the separate real evaluation repository is 90.4 GB. No local extraction, cleaning, or SHA-256 was performed. The metadata viewer preview is not represented as a locally verified file.
- Reproduction entry point: LeRobot v3.0; the real demonstration card specifies lerobot==0.7.0 and AV1-capable PyAV. Code/harness and benchmark scripts were released 2026-12-15; pin their repository revisions before experiments.

## Recommended follow-up experiments
1. Reproduce behavior cloning baselines using the official 20/8 kitchen split; report per-preference SR and PC, not only aggregate completion.
2. Evaluate augmentation leakage by grouping original_request_id and scene_augmentation lineage.
3. Run leave-one-layout-out and leave-one-object-category-out tests on the real 80-trial evaluation corpus, treating trial as the unit and reporting binomial intervals.
4. Compare learned π0.5 execution with planner/code-as-policy under identical action budget and thermal constraints; separate planner quality from low-level motor controllability.
