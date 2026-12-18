# P294 / D502 addendum — PAMM code and harness release

Audit date: 2026-12-17 (Asia/Shanghai)

## Material update
The authors' project page records a dated 2026-12-15 release of the PAMM codebase, including four separately described components:
- simulation data collection;
- π0.5 behavior cloning and inference;
- evaluation benchmark;
- Agent Harness.

This is a reproducibility/access update to existing P294/D502, not a new paper or dataset. The paper remains arXiv:2612.02116 v1, first submitted 2026-12-01 16:04:46 UTC. Do not treat the 2026-12-15 code release as a new paper publication date.

## Experimental scope retained from P294
The project page describes four process preferences (functional, categorical, greedy, safety), evaluation of imitation learning, process-reward RL and VLM-guided harnesses, and both RoboCasa simulation and physical Unitree G1D evaluation. Its reported benchmark includes 2,284 RoboCasa trajectories and 400 Unitree G1D trajectories/demonstrations; 11.48M control steps are reported for the overall trajectory corpus. The 402 G1D VR demonstrations are a distinct training release (1,087,587 frames, LeRobot v3.0); do not add these to the 400 physical trajectory headline without preserving the source's different units.

The project page's current headline reports 234 evaluated test tasks (161 seen kitchens, 73 unseen kitchens), while the benchmark page and paper distinguish held-out layouts and training trajectories. A task count is not an episode count. For independent evaluation, keep all trajectories from the same layout/request/source scene in one split and preserve the paper's held-out kitchen protocol.

## New access and licence facts
The official project page announces the code release on 2026-12-15 and links collection, π0.5 BC/inference, benchmark, and Agent Harness repositories. This confirms public code entry points, but the project page itself does not state the code repositories' licences; do not infer an open-source licence from the existence of a GitHub link. Verify each repository's LICENSE and pinned commit before claiming code is redistributable.

The official Hugging Face real-world G1D dataset card labels the dataset MIT and reports LeRobot/parquet format. Its viewer currently exposes a categorical subset of 377k rows, not the entire 1.09M-frame dataset. The 377k viewer subset must not be reported as total corpus size. The simulation dataset has a separate card; its data licence and upstream RoboCasa asset terms must be evaluated independently. The paper's 80 physical evaluation recordings are a separate evaluation component; do not assume the training dataset licence covers those recordings.

## Reproducibility and leakage controls
- Pin the 2026-12-15 code release to immutable repository commits before reproducing.
- Record exact π0.5 checkpoint, robot embodiment, camera setup, simulation asset revision, and environment versions.
- Keep augmented trajectories grouped with their original source layout/request; do not split derived frames randomly.
- The 402 physical VR demonstrations are training data, not an independently held-out test set.
- Use the paper's held-out kitchen/layout protocol for simulation evaluation.
- Count physical robot trials, not videos or frame rows, as the independent evaluation unit.
- The paper/project page reports a significant sim-to-real gap: the 80 physical G1D trials did not complete all object returns. Report partial progress and preference compliance separately from full task completion.

## Data handling
No upstream archives were downloaded, extracted, cleaned, mirrored, or re-distributed in this run. No local SHA-256 was computed. The existing D502 record remains the canonical dataset entry; no duplicate D-number is assigned.
