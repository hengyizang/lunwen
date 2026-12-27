# CLAMP candidate audit — 2026-12-28 00:20 Shanghai

## Decision
Candidate only. No P/D identifier and no core-index insertion in this batch. The main index currently reaches P265/D476, while open PRs already reserve conflicting identifiers (notably P266 and D477–D479) and other stacked research PRs remain unmerged. Do not allocate an identifier until those PRs are reconciled.

## Primary research
Kevin Murray, Randolph Beauregard Robert III, Petar Z. Duric, Zoran Duric, “CLAMP: A Sim-to-Real Benchmark for Closed-Loop Kinematic Pose Estimation and Assembly Reasoning,” accepted at NeurIPS 2026, Evaluations & Datasets Track. The public dataset card identifies the conference publication; this audit does not infer a DOI where none was verified.

Official paper/benchmark record: https://huggingface.co/datasets/clamp-benchmark/clamp-benchmark
Official dataset card: https://huggingface.co/datasets/clamp-benchmark/clamp-benchmark
Official code and evaluation: https://github.com/overlab-kevin/clamp

## Data and release scope
- Seven equipment classes: Cartesian 3D printer, CNC router, delta 3D printer, hydraulic jack, 6-DOF robot arm + gripper, quadruped robot, table saw.
- Synthetic train: approximately 2M+ images; synthetic validation subsets by equipment.
- Real test: approximately 21,000 4K images from 210 scenes (about 100 frames/scene); dataset card lists roughly 60 GB real test data.
- Synthetic generation: approximately 1.14 TB, with RGB, segmentation, depth, NOCS correspondence maps and per-scene kinematic state.
- Baseline checkpoints: approximately 31 GB (RoboPEPP ~19 GB, HoRoPose ~11 GB, CRAVES ~0.7 GB).
- Preview archive: approximately 1.4 GB. No raw files were downloaded in this batch.
- No semantic dataset version or first-public data timestamp was confirmed from the current mutable Hugging Face main card; record the current card as an unpinned snapshot, not an immutable release.

## Actual AI experiments
The benchmark supports single-image kinematic pose estimation, part-presence/absence reasoning and object detection. Its baseline evaluation includes RoboPEPP (identified as the DREAM robot-pose state-of-the-art baseline); the NeurIPS listing and paper summary report that constraint-aware pose sampling matters for closed-loop equipment, while pose estimation under missing-part/assembly perturbations remains difficult. The released dataset card additionally exposes trained baseline checkpoints for RoboPEPP, HoRoPose and CRAVES, with configs and weights. Do not claim a numeric score from the card alone: the detailed paper result table and per-equipment metric export still need direct extraction and reconciliation before assigning a quantitative leaderboard entry.

## Split and leakage audit
- Train and validation are synthetic; test is real. This is a genuine sim-to-real evaluation rather than random image splitting.
- The real set is 210 scenes with about 100 adjacent orbit-video frames each. Those frames are strongly correlated; all frames from one physical scene must remain in one split. The released protocol keeps real data in test, avoiding train/test scene-frame leakage.
- Synthetic scenes should be grouped by equipment/configuration and generated scene UUID if constructing secondary splits. Do not randomly split near-duplicate frames.
- Pose ground truth is per-scene equipment state shared across frames, so treating frames as independent samples would inflate effective sample size.
- Real labels are recovered through multi-view constrained optimization and have mean RMS reprojection error 11 px on 4K images; this is annotation uncertainty, not exact metrology.

## Licensing and provenance
The dataset card states CC BY 4.0 for material the authors have rights to license: real/synthetic images, annotations, kinematic specifications and author-created meshes for the CNC router, hydraulic jack and robot arm. It explicitly excludes third-party trademarks, product designs and patents. Third-party CAD models are not redistributed; for Cartesian printer, delta printer, quadruped and table saw only images/annotations/specifications are supplied, because upstream terms allow rendered images only or require separate access/purchase. Therefore do not mirror external CAD meshes or imply that the entire underlying product design is CC BY.
Code is linked from the author project and must be checked against its own repository licence before reuse; dataset CC BY 4.0 does not automatically license code or upstream CAD.

## Reproducibility
The card documents per-frame formats, camera intrinsics/extrinsics, coordinate conventions, per-scene kinematic JSON, and provides baseline checkpoints/configs. Full data are very large (about 1.14 TB synthetic + about 60 GB real + about 31 GB checkpoints); the 1.4 GB preview is not the full training corpus. A reproducible study should pin the Hugging Face commit hash, model checkpoint hash, software dependencies, per-equipment split, random seeds and metric code. This batch did not download, extract, clean or checksum any files; no SHA-256 is claimed.

## Scope and limitations
CLAMP is especially relevant to AI × mechanical systems / robotics / mechatronics: kinematic perception of mechanisms with closed loops, prismatic joints, missing components and assembly-state changes. It is a known-object benchmark requiring kinematic model information, and equipment diversity is seven types only. It is not a general CAD generation dataset or a full robot manipulation policy benchmark.

## Sources
See sources.md.