# Liaohe-CobotMagic-PnP — candidate audit (2026-12-29, 22:19 Asia/Shanghai)

## Decision
Candidate only; do not assign a permanent P/D identifier or add to the qualified main list yet. The paper reports real AI policy experiments and the ModelScope dataset URL is public, but the dataset's exact licence, immutable revision, full package size, and reproducible train/test manifest could not be verified from the accessible primary dataset page.

## Primary publication and date correction
- Chen et al., “Liaohe-CobotMagic-PnP: an Imitation Learning Dataset of Intelligent Robot for Industrial Applications.”
- arXiv:2509.23111, v1 submitted 2025-09-27 (not a new December 2026 paper).
- The December 2026 dates shown by some secondary mirrors/search aggregators are misleading metadata and must not be used as the first-publication date.
- arXiv-issued DOI: 10.48550/arXiv.2509.23111. No separate publisher DOI verified in this audit.
- Public dataset entry: https://modelscope.cn/datasets/Liaohe_LAB/Liaohe-CobotMagic-PnP

## Dataset scope (paper-reported)
- 2,320 multimodal samples; approximately 18.6% failure cases.
- 432 annotated failure instances.
- Three task categories: object capture, placement, detection.
- RGB camera 640x480 at 30 fps; six-axis force sensing; dual-arm Cobot Magic.
- Modalities include visual, torque/force and joint-state measurements; ROS timestamps are discussed.
- Disturbances include lighting changes, colour ambiguity, geometrically similar distractors and imposed platform displacement (±0.5 mm).
- The paper reports 392 helium-detection instances and multiple placement/area tasks.

## Actual AI experiments
- ACT (Action Chunking with Transformers): paper reports >60% task success under dynamic disturbances.
- π0 VLA: paper reports >40% task success.
- These are policy/task success results, not classification accuracy. The paper's abstract and result text do not supply a sufficiently complete per-task denominator, confidence interval, fixed train/validation/test manifest, or seed protocol for independent reproduction.
- The paper describes mixed-task training and dynamic interference levels. Exact episode-level separation across repeated task variants is not established in the accessible report; possible scene/object/trajectory leakage must be treated as unresolved.

## Data access, licence, reproducibility
- ModelScope dataset landing page is publicly reachable, but its file listing/card could not be parsed in this audit session. Therefore package size, exact immutable revision, file-level checksums and dataset-specific licence remain unverified.
- The arXiv record's document reuse metadata is not a substitute for the dataset's own licence. Do not infer that the data itself is CC BY 4.0 from the paper licence.
- No data were downloaded, extracted, cleaned, mirrored or checksummed. No local SHA-256 is claimed.
- ROS/hardware setup is described, but no fully pinned training environment, code repository, random seeds, or complete split manifest was verified.

## Qualification
Useful industrial dual-arm multimodal candidate with nontrivial ACT and π0 policy experiments. Keep outside the qualified main list until the dataset card/licence, versioned downloadable contents, and leakage-resistant split/reproduction protocol are verified.
