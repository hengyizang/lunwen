# LocoMan — whole-body humanoid loco-manipulation candidate audit

Audit date: 2026-12-14 (Asia/Shanghai)
Status: candidate only; do not assign a formal P/D identifier yet.

## Research identity
- Title: LocoMan: A Large-Scale Dataset and Benchmark for Whole-Body Humanoid Loco-Manipulation
- Authors: Tengjie Zhu et al.
- First public version: arXiv:2612.01678 v1, submitted 2026-12-01.
- DOI: 10.48550/arXiv.2612.01678 (arXiv DOI, not a journal DOI).
- Paper: https://arxiv.org/abs/2612.01678
- Author project page: https://zhutengjie.github.io/LocoMan_page/
- Official code/evaluation: https://github.com/LocoManBench/LocoMan
- Official data: https://huggingface.co/datasets/Zhutengjie/LocoMan

## Actual AI experiments
The author project page reports six policy comparisons on the six-category benchmark:
WB-WAM overall 62.95%; GR00T N1.7 48.88%; pi0.5 48.02%; MotionWAM 37.20%; OpenWAM 30.85%; Psi0 27.28%.
Category scores expose substantial weakness in long-horizon execution (WB-WAM 42.04%) and whole-body coordination (55.67%). The repository documents fine-tuning GR00T N1.7 and WB-WAM on the same released dataset and evaluating each on 20 fixed initial scenes per task, for 720 trials per policy across 36 tasks.
Project page: https://zhutengjie.github.io/LocoMan_page/
Evaluation protocol/code: https://github.com/LocoManBench/LocoMan

The paper abstract describes four downstream evaluations: policy capability, high-/low-level policy integration, sim-to-real transfer and unseen-task generalization. Real-world demonstrations are shown on the project page. Do not infer that every policy/result in the table is a real-robot result: the 720-trial comparison is the documented MuJoCo benchmark.

## Public data release — distinguish paper scope from released subset
The paper abstract describes 121 tasks, six capability categories, 14,510 human demonstration trajectories, 301 objects, 42.37 hours, and 384 3D Gaussian Splatting scenes.
However, the December 2026 public release is explicitly narrower:
- 36 of the 121 tasks, across six categories.
- Raw replayable trajectories with MuJoCo scene snapshots.
- LeRobot v2.1 MuJoCo subset: 4,549 episodes, 2,574,111 frames, 50 Hz.
- Public repository README says 62,496 files / 115.2 GB across four folders; Hugging Face page currently reports 241 GB total including further assets/checkpoints and 13,434,799 rows. These are different page/package accounting scopes and must not be conflated.
- HF viewer displays one train split; current viewer subset shows 2.57M rows. The full README describes 4,549 MuJoCo episodes. No formal held-out test split is declared in the HF viewer.

The author repository TODO list still marks release of all 121 tasks, all Isaac Sim data and Isaac Sim evaluation code as incomplete. It states that the current release has 36 tasks. The HF card describes additional Isaac Sim content (18,000 episodes / 10,860,688 frames) and backgrounds, so pin a repository revision and enumerate files before treating the entire mutable HF page as a reproducible release snapshot.

## Licensing / redistribution gate
The dataset repository page does not expose a clear dataset license field, and the author code README only says third-party components retain upstream licenses while linking SONIC and model license notices. This does not establish a blanket license for raw trajectories, rendered videos, scene snapshots, robot assets or checkpoints. Therefore:
- Do not mirror or redistribute any raw data.
- Do not label the dataset Apache/MIT/CC without explicit author confirmation or a license file covering the data.
- Keep as a candidate; no D identifier.

## Leakage and reproducibility risks
- HF currently shows only a train split; no independent episode-level validation/test manifest was found.
- Evaluation uses fixed initial scenes and is useful as a benchmark, but train/evaluation scene separation and object/task overlap should be audited from manifests before claiming OOD generalization.
- Paper abstract's 121-task scope differs from the 36-task public code/data release. Record release coverage as 36 tasks, not 121.
- The Isaac Sim description says some episodes reuse a demonstration with a different background; background variants must remain grouped with their source demonstration when constructing splits.
- Use complete source recording / episode / object / task / scene groups, never random frame splitting.
- Real-world transfer claims must be kept separate from the 720-trial MuJoCo policy comparison.

## Extraction / integrity
No source bytes were downloaded, extracted, cleaned, mirrored or re-distributed in this audit. No local SHA-256 was computed. The official code README documents SHA256SUMS for model files, but that is not a locally verified hash for this dataset release.

## Decision
High-value humanoid robotics benchmark candidate with actual policy comparisons and public downloadable data, but not eligible for the formal main list until the dataset license is explicitly established and the release revision/file manifest is pinned.