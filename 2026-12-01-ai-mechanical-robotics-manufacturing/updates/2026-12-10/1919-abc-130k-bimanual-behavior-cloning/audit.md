# ABC-130K / Scalable Behavior Cloning — evidence audit
Date: 2026-12-10 (Asia/Shanghai)

## Decision
Add P245 / D459. This is a newly incorporated primary-source resource, not a newly published paper: arXiv v1 first submitted 2026-06-25. The dataset is a large real-world bimanual teleoperation corpus with open training/validation splits and an accompanying measured AI training/evaluation study.

## Paper
Arthur Allshire et al., “Scalable Behavior Cloning with Open Data, Training, and Evaluation,” arXiv:2606.27375 v1, first submitted 2026-06-25.
- Paper: https://arxiv.org/abs/2606.27375
- Author project/evidence page: https://abc-robot-dataset.github.io/
- Dataset card: https://huggingface.co/datasets/XDOF/ABC-130k

## Dataset identity and version caveat
The paper project page reports 134,806 episodes, 195 tasks, and 3,553 hours. The current official Hugging Face card reports the YAM subset as 130,703 episodes, 3,590.7 hours, with 42,980 annotated episodes. These totals do not match and must not be silently merged. This index uses the current dataset-card YAM counts and preserves the paper-level aggregate separately in this audit. The official card exposes train and val directories; no immutable semantic dataset version or first-release date is specified in the card metadata. The page is a live artifact and should be frozen by commit hash for a future reproducibility run.

## Dataset and license
- Repository: https://huggingface.co/datasets/XDOF/ABC-130k
- Declared license: Apache-2.0 (dataset card and LICENSE are referenced by the card).
- Robot: bimanual station, two 6-DoF YAM arms, parallel-jaw grippers.
- Cameras: top plus two wrist cameras; RealSense 640×480 or ZED-X 1920×1200.
- Format: MCAP episode files; optional separate annotation.mcap.
- Current card: 130,703 YAM trajectories / 3,590.7 hours / 42,980 annotated episodes.
- The paper page separately states 134,806 episodes / 195 tasks / 3,553 hours.
- Train and val are published; no independent test split is declared in the card.
- Absolute nanosecond timestamps; episode and annotation MCAP share a time base, but individual streams use independent clocks. Do not align video and robot state by frame index; use timestamps.
- No data downloaded, subset extracted, or checksum calculated in this run. Dataset is very large (HF size category n>1T); retain official entry point.

## Actual AI experiments
The author page documents:
- ABC-DiT: diffusion transformer with DINOv3 visual encoder; four model sizes. At 300k steps DiT-xL training loss 0.040 vs DiT-S 0.059.
- ABC-VLA: Gemma 3 4.3B backbone + 45M action head; repeated diffusion draws per VLM conditioning lower gradient variance and accelerate convergence.
- Data scaling: ABC-DiT trained on 1K, 3K, and 10K hours; held-out validation loss and validation action L2 error decline with scale.
- Physical evaluation: >100 hours; fixed rubric; 50 trials per task; real evaluation logs and rubrics said to be released.
- Sim-to-real correlation: 12 checkpoints over three matched tasks; r=.85 strict success and r=.91 task progress.
- DAgger: box-folding mean progress rose from 24% after 10h curated single-task finetuning to 85% after two intervention rounds (~1–1.5h each; intervention rates 30%, then 15%).

## Split and leakage audit
The dataset card exposes train and val, but the public summary does not specify whether the split is grouped by task, object, scene, teleoperator, session, or physical setup. Therefore it is not safe to claim held-out task/scene/robot generalization. Use complete episode/session groups; never split synchronized camera/state/action streams or MCAP annotations independently. The paper page calls the validation split held-out but does not give a complete immutable episode manifest in the public summary. The three-task sim-real correlation is checkpoint-level, not an independent randomized benchmark over many task families.

## Coverage and limitations
- Included: real YAM bimanual teleoperation corpus and paper-level AI study.
- Not mirrored: large MCAP/video dataset.
- Not added as a separate dataset row: 400-hour simulation collection, because this audit did not verify a distinct official downloadable dataset record and license/version lineage for that portion.
- Model checkpoints/code are separate artifacts; do not infer their licenses from the dataset's Apache-2.0 declaration.
