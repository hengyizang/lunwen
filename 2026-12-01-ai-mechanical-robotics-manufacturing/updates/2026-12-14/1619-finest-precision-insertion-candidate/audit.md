# FINEST — candidate audit (not admitted to the main P/D register)

Audit timestamp: 2026-12-14 16:19 Asia/Shanghai

## Decision
Candidate-only. The paper has a substantial, reproducible AI/robotics experiment, but the authors' own project and challenge pages still label the dataset and starter kit "Coming soon". Therefore the required public raw-data access, dataset version and dataset licence cannot yet be verified. Do not assign P/D identifiers or update the core index in this batch.

## Paper identity and dates
- Pengwei Zhang et al., "FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback".
- arXiv:2612.04960v1; first submitted 2026-12-03 (not a journal DOI).
- arXiv DOI: https://doi.org/10.48550/arXiv.2612.04960
- Project/paper page: https://awilekong.github.io/FINEST-Paper/
- Official docs: https://awilekong.github.io/FINEST/
- Challenge page: https://awilekong.github.io/FINEST-Challenge/

## Research and experimental evidence
- Ten insertion tasks: five peg-in-hole geometries (circle, triangle, square, pentagon, octagon), Type-C, USB-A, two-prong charger, gear meshing, peg-gear assembly.
- Peg-in-hole per-side clearance levels: 2.0, 1.0, 0.5, 0.1, 0.05, 0.01 mm.
- Authors report 7,500 successful expert trajectories / 5,032,287 trajectory steps. Each peg-in-hole task contributes 1,000; each other task 500.
- Observations: global and wrist RGB, end-effector position and continuous 6D rotation; force-aware variants also receive 6-axis wrist F/T. Actions are incremental end-effector poses at 50 Hz; Cartesian controller 500 Hz.
- Five policy families: ACT, Diffusion Policy, pi_0.5, ViTacFormer, Reactive Diffusion Policy.
- Each task/regime uses 100 demonstrations, 3 training seeds, 100 evaluation rollouts per seed. At 0.5 mm per-side clearance, ten-task macro-average success rises from direct-demo 10.3–15.5% to exploratory-demo 68.1–77.7%, depending on policy.
- Real robot: Flexiv Rizon 4s + six-axis wrist F/T sensor; Triangle, Type-C and Peg-Gear Assembly; 20 trials per task/condition. Average success: direct/no F/T 16.7%; direct/F/T 23.3%; exploratory/no F/T 51.7%; exploratory/F/T 66.7%.
- Important scope limit: paper's reported policy evaluation starts with the part already grasped above the target; full grasp-transfer-insertion is not the evaluated main protocol. The 0.01 mm result is an extreme-precision exploration analysis, not the standard task suite.
- These results are benchmark-specific; the challenge's hidden evaluation is simulation-only and future-dated.

## Data access, version, licence
- Paper project page explicitly shows "DatasetComing soon".
- Challenge page (checked 2026-12-14) says starter resources will include 7,500 trajectories and separates public train/development manifests from a private final-test manifest, but its page still says "DatasetComing soon" and "Starter kitComing soon".
- Therefore no publicly downloadable raw dataset package, immutable dataset revision, archive size/checksum or dataset-specific licence could be verified in this audit.
- Do not infer dataset licence from arXiv paper licence or code repository licence. Do not redistribute paper figures/videos as raw trajectory data.
- Code/docs are linked from the official pages, but code availability does not satisfy raw-data availability.

## Split/leakage and reproducibility risks
- Paper's controlled policy experiments use task-specific specialists and matched demo budgets; results are not evidence of cross-task unified-policy generalization.
- The 100 demonstrations per task/regime are training budgets; evaluation is 100 rollouts × 3 seeds. Keep trajectory as the sampling unit, not individual 50 Hz timesteps.
- Once manifests are released, split by episode/seed/initial-pose perturbation and keep all frames/steps from an episode together. Check whether expert checkpoint, geometry variant, friction and randomization seeds leak across train/test.
- The challenge's hidden final test is private and random seeds/instances are held out, but its own rules say test conditions are not guaranteed to be outside the training distribution.
- Force/torque is an input but does not contribute directly to challenge ranking; report insertion success and contact-load metrics separately.
- Reproducibility assets to verify at release: exact commit/tag, MuJoCo/MJLab versions, expert checkpoints, 7,500-trajectory manifests, policy adapters, normalization/calibration, force-torque transforms, seed lists and test harness.

## Admission checklist
1. Downloadable official dataset archive or dataset hosting page.
2. Immutable release/revision and complete file manifest.
3. Explicit dataset licence and upstream asset rights.
4. Verify trajectory counts and step counts against manifests.
5. Verify episode-level train/dev separation and hidden-test governance.
6. Re-run at least one baseline under the published evaluation protocol.
7. Only then consider a P/D entry and any legally permitted small subset extraction.

No data was downloaded, extracted, cleaned, mirrored or hashed in this run.
