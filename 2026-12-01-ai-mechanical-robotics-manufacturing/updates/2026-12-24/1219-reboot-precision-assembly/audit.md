# Candidate audit — REBOOT precision assembly and failure recovery

Audit date: 2026-12-24 12:19 Asia/Shanghai
Disposition: high-priority candidate; no P/D identifier and no core-index edit in this run.

## Paper and first-public date

Nana Yaw Owusu Ofori-Ampofo, Samira Ebrahimi Kahou, Joseph Thekinen, “REBOOT: From Failure to Recovery - A Dataset and Benchmark for Precision Assembly,” arXiv:2609.22591, v1 first submitted 2026-09-18. DOI: https://doi.org/10.48550/arXiv.2609.22591.

Author project page: https://nanayawoa.github.io/REBOOT/
arXiv: https://arxiv.org/abs/2609.22591

This is a real-robot bimanual precision-assembly dataset. It extends NIST Assembly Task Board #1 with nine object types, each in install/remove form (18 tasks). It is not the unrelated RoboBuilder benchmark.

## Dataset release and units

Author page reports:
- 2,160 demonstrations total.
- 1,080 expert demonstrations and 1,080 recovery episodes.
- 18 precision-assembly tasks; nine objects × install/remove.
- 60 teleoperated demonstrations per task in each of the two demonstration categories.
- Bi-manual Trossen WidowX AI follower robot.
- Four synchronized RGB-D camera views, 30 Hz, 640×480; proprioception also recorded.
- Five shared phases: Align(pick), Engage(pick), Transport, Align(place), Engage(place).
- Mechanical metadata: rotational symmetry (continuous/C2/C1), engagement clearance, install/remove pairing, failure phase and categorical failure mode.
- Clearance examples span 0 mm interference-fit RCA to 2.73 mm HAN 10E.

The project page describes the dataset as CC BY 4.0. Individual author-published Hugging Face task repositories declare Apache-2.0, creating a licence-metadata discrepancy that should be clarified by the authors before bulk redistribution. Example task pages:
- https://huggingface.co/datasets/REBOOT26/rca_install
- https://huggingface.co/datasets/REBOOT26/USB-A_recovery_install
- https://huggingface.co/datasets/REBOOT26/m12_recovery_install

The individual repositories expose LeRobot v3.0 metadata and train-only episode ranges; no single immutable dataset release tag or complete dataset-wide manifest was confirmed. Example HF cards show 60 episodes and ~53.9k frames for rca_install; USB-A_recovery_install shows 60 episodes and 53,878 frames; one other task-specific repo differs. File sizes are tens of GB per task repository, so the 2,160 demonstration count is not a frame count or a total byte size.

## Actual AI experiments

The paper evaluates three policy families: ACT, Diffusion Policy (DP), and π0-FAST.

The policies are evaluated through autonomous rollouts, with 15 rollouts per task per policy family (18 tasks × 3 families × 15 = 810 policy rollouts). These rollouts characterize failure locations and inform the empirical failure distribution used when collecting recovery demonstrations.

Reported findings:
- 54% of installation-task failures occur in Align(place) and Engage(place).
- Transport accounts for 8% of installation failures.
- Mean full-task rollout success is 16% for installation variants versus 56% for matched removal variants.
- Engage-phase failure rates are 14%, 19%, and 22% for continuous, C1 and C2 symmetry classes, respectively.

Important limitation: the paper benchmarks ACT, DP and π0-FAST on the task suite and analyzes their failures; it does not demonstrate that policies trained on the recovery demonstrations improve subsequent recovery performance. The utility of learning from the recovery data is a future research question. The dataset's value is phase-resolved failure/recovery supervision, not a proven recovery-trained policy gain.

## Reproducibility, split and leakage risks

- Individual task HF cards expose only a train split (e.g. episode range 0:60); the 1,080 expert / 1,080 recovery categories are not an independent train/test split.
- The 15 rollout/task/policy-family evaluation is a separate closed-loop policy evaluation, not a dataset test partition.
- Do not randomly split frames: adjacent video frames, proprioception and action states from one episode are highly correlated.
- Keep all synchronized RGB/depth views, phase annotations, recovery continuation and associated metadata from a source episode in one partition.
- For cross-task generalization, hold out whole object/task pairs; for physical generalization, additionally hold out collection sessions, object instances or camera/workcell configurations where available.
- Paper/project pages do not establish a public episode-level train/validation/test manifest, seeds and complete policy training hyperparameters sufficient for exact independent reproduction.

## Admission decision

REBOOT is a high-value AI × robotics / AI × mechatronics / AI × manufacturing candidate: it records both expert success and operator recovery after policy-induced failures, on real precision assembly, with explicit mechanical tolerance metadata and multimodal observations.

No formal P/D ID is assigned in this run because:
1. The author project page and per-repository Hugging Face cards disagree on the declared licence (CC BY 4.0 vs Apache-2.0).
2. The public task repositories do not expose a single immutable dataset release or complete cross-task split manifest.
3. The benchmark's 810 policy rollouts are evaluation trials, not additional dataset demonstrations, and recovery-data training benefit has not yet been demonstrated.

No raw data were downloaded, extracted, cleaned, mirrored or checksummed in this run.