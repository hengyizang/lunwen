# RoboValue — fine-grained sim-and-real robot value-model benchmark audit

**Batch:** 2026-12-25 19:19 Asia/Shanghai  
**Status:** Candidate only; no P/D identifier and no core-index change. No data files mirrored.

## Bibliographic identity and chronology
- Shengbang Liu et al., *RoboValue: A Fine-Grained Sim-and-Real Benchmark for Unified Evaluation of Robotic Value Models*.
- arXiv:2610.26663 v1, first submitted **2026-10-19**. No separate journal/conference DOI verified; the arXiv DOI is not a publisher DOI.
- The project leaderboard records subsequent model additions: Flora (Nov), GPT-6.1 Sol / Gemini 4 Argon / Claude Opus 5.5 / DeepSeek-V4.1-Flash (Nov), and Qwen4-Max (Dec 2026). These are benchmark-site updates, not a new paper version.
- The currently linked training dataset repository is `wzlllong/value-model-benchmark-training-data`; the `RoboValue/robovalue-dataset` HF repository exposes the two small public diagnostic test subsets. Keep these endpoints and their distinct purposes separate.
- The test-set example is pinned to HF revision `578593ef28ee7a2d861ebf38162c928291b0d4a9`. The training-data README currently instructs users to pin `main` to its current commit, but the exact training commit and first-publication date were not established in this audit.

## Dataset scope and units
- 15 simulation tasks on ARX, adapted from RoboDojo and selected demonstrations re-recorded by the team; 25 FPS.
- 20 real-world manipulation tasks on AgiBot Genie02; 30 FPS.
- Full-shot training: 100 expert episodes per task = 1,500 simulation + 2,000 real-world episodes.
- One-shot references: 15 simulation + 20 real-world episodes.
- Across four training subsets: **3,535 episodes, 2,348,375 synchronized time steps, 10,605 camera videos**.
- Four training subset sizes in the dataset card: simulation full-shot ~45.47 GB; simulation one-shot ~0.50 GB; real full-shot ~23.13 GB; real one-shot ~0.22 GB (sum ~69.32 GB; page-level total differs by rounding/auxiliary files).
- The two public diagnostic test subsets contain 30 real + 30 simulation trajectories, 44,647 time steps and 180 videos. They cover only four tasks per domain and are not the complete leaderboard test set.
- The organizer-run private test set contains 2,792 annotated trajectories, disjoint from training; it is not publicly downloadable.
- Three synchronized RGB views per episode. Simulation state/action are float32[14]/float32[14]; real-world state/action are float32[290]/float32[52]. These are episode/time-step units, not independent robot trials.
- HF dataset card says all data were authorized before public release. However, neither the training nor test dataset card exposed an explicit dataset licence in the inspected metadata. The code/documentation MIT licence does not grant data redistribution rights.

## Actual AI experiments and evaluation evidence
- Four capability dimensions: task-state understanding, temporal progress monitoring, failure/recovery reasoning, and value consistency.
- Ten metric families include SA, cross-task/counterfactual task grounding, subtask identification, forward/cycle/memory value-order correlation, failure-point localization, trajectory recovery reasoning, value stability, and cross-solution value consistency.
- Separate Zero-Shot and One-Shot tracks; One-Shot uses one fixed expert reference episode per task. Full-Shot training data are available, but this release does **not** report Full-Shot leaderboard results.
- The project leaderboard reports model evaluations. Current visible Zero-Shot examples: Flora overall 52.95; GPT-6.1 Sol 48.33; Gemini 4 Argon 41.94. The Dec 2026 news log adds Qwen4-Max to Zero-Shot. These aggregate scores average four capability dimensions; they are not robot task-success rates.
- The paper/leaderboard identify characteristic weaknesses: strong terminal outcome or forward-progress scores can coexist with poor counterfactual instruction grounding, history-dependent progress, recovery reasoning, and consistency across valid subtask orders.
- The benchmark evaluates value estimators on recorded trajectories; it should not be described as a direct closed-loop manipulation-policy benchmark.

## Split, leakage and reproducibility audit
- Training roots: full-shot has 100 episodes per task; one-shot contains one per task.
- Organizer private test set is explicitly disjoint from training. The public 30+30 diagnostic subsets are separate directories, with their own local task/episode indices; they are partial in-domain diagnostic samples, not the organizer's complete test.
- One-shot reference demonstrations are selected from the standard-scenario training set. Keep them distinct from test trajectories.
- The public test README explicitly says not to feed success flags, trajectory types, metric memberships, frame references, or evaluation annotations into model inputs. Load annotations separately and expose only model-allowed images/instructions/history.
- Simulation source is RoboDojo-derived and team-reviewed/re-recorded; preserve source attribution and do not treat the RoboDojo upstream licence as automatically covering all transformed assets.
- Reproduction: LeRobot v3.0; dataset card tested with Python 3.12, LeRobot 0.4.2, PyAV 15.1.0. Each subset includes checksums.sha256. Public test example pins revision `578593ef28ee7a2d861ebf38162c928291b0d4a9`; training revision must be pinned at download time.
- The private 2,792-trajectory evaluation and public 60-trajectory diagnostic subset are different statistical populations. Do not present the latter as a full reproduction of leaderboard results.
- Exact training-repository immutable revision, dataset-specific redistribution licence, and independent provenance/rights statement for source-derived simulation assets remain unresolved.

## Access and redistribution decision
- Official project/leaderboard: https://robovalue-benchmark.github.io/
- Official data overview/download: https://robovalue-benchmark.github.io/doc/get-started/data/overview/ and https://robovalue-benchmark.github.io/doc/get-started/data/download/
- Diagnostic test data: https://huggingface.co/datasets/RoboValue/robovalue-dataset
- Training data endpoint named in the official card: https://huggingface.co/datasets/wzlllong/value-model-benchmark-training-data
- Code repository: https://github.com/RoboValue-Benchmark/RoboValue (MIT applies to code/scripts/docs only; third-party model/data terms remain separate).
- **No dataset licence was visible on the inspected HF dataset card.** The statement that publication was authorized is not a redistribution licence. Do not mirror or redistribute training/test data until the dataset owner publishes explicit terms.
- No raw files were downloaded, extracted, cleaned, or copied; no local checksum was computed.

## Decision
High-value candidate for AI × robotics execution monitoring / value-model reliability. It has real and simulated robot trajectories, a useful multi-axis AI evaluation, public diagnostic samples, and an organizer-run private test. Keep candidate-only until dataset-specific licensing, immutable training revision, and source asset terms are verified.