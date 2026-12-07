# REBOOT precision-assembly benchmark audit

Audit date: 2026-12-07 (Asia/Shanghai)

## Decision
Admit as D224 / P210. This is a newly indexed benchmark and paper, not a claim that its data were first released on the paper date. arXiv v1 was submitted 2026-09-18; the author project page and Hugging Face episode repositories were checked on 2026-12-07.

## Dataset identity and scope
- Name: REBOOT (Recovery Episode Benchmark for Bi-Manual Precision Assembly).
- Paper: arXiv:2609.22591v1; no DOI identified in the inspected author/arXiv records.
- Robot: bimanual Trossen WidowX AI.
- Scope: 9 physical objects, 18 install/remove tasks, 2,160 real-robot demonstrations (1,080 expert + 1,080 recovery), four synchronized RGB-D viewpoints, proprioception, 30 Hz.
- Five phases: Align(pick), Engage(pick), Transport, Align(place), Engage(place).
- Mechanical labels: rotational symmetry (continuous/C2/C1), engagement clearance, install/remove pairing, failure phase and failure mode.
- Engagement clearance spans 0.00 mm (RCA interference fit) to 2.73 mm (HAN 10E).

## Actual AI experiments
Authors report evaluation of ACT/action-chunked transformer, Diffusion Policy and pi0-FAST using per-phase completion rather than terminal binary success alone. The author page reports 54% of installation failures in Align(place)+Engage(place), 8% in Transport; install-to-remove mean rollout success changes from 16% to 56%; Engage-phase failure rates are 14%, 19%, 22% for continuous, C1 and C2 symmetry respectively. These are author-reported aggregate task/policy analyses; the accessible page does not expose a full per-policy numerical table, trial-level confidence intervals or seed-level variance. Do not infer a statistically significant ranking among policy families from these aggregates.

## Access, versions, licensing
- Author page links an openly browsable Hugging Face organization with 38 per-task/per-condition repositories.
- Inspected example: REBOOT26/m12_recovery_install, LeRobot v3.0, 60 episodes, 53,887 frames, 30 fps, four RGB-D views, 14-dimensional action/state, 35.4 GB repository size. This is one subset only, not the aggregate dataset size.
- Author project page says CC-BY-4.0; inspected Hugging Face per-repository card says Apache-2.0. This is a material license metadata conflict. Record both claims; do not redistribute data or derived subsets until the authors clarify the governing license for the exact repository/files. Keep the official download links only.
- The per-task dataset exposes a train split; no unified cross-task train/validation/test protocol was verified. Random frame splitting is invalid because adjacent frames within episodes are temporally dependent. Episode-level grouping is the minimum; stronger transfer tests should hold out object families and install/remove pairs.

## Reproducibility and caveats
- LeRobot v3.0 format; repository metadata provides frame counts, FPS, robot type, feature names, action/state dimensions, video codec and camera dimensions.
- The official page documents 60 teleoperated demonstrations per task and four fixed views (overhead, front, left wrist, right wrist).
- Public data and task descriptions mean the benchmark is not a hidden test set. Future evaluations should freeze repository revisions and report task-level grouping.
- The paper date (2026-09-18) is not asserted as the dataset's first release date. The HF page showed per-repository update dates in April–May 2026; exact first publication date for the full collection was not established.
- No raw data or representative subset copied to this repository because of the license discrepancy. No checksum claimed.

## Duplicate check
The current core CSVs were searched for REBOOT, Recovery Episode Benchmark, and the paper title; no existing record was found. Distinct from RoboBuilder and other precision-assembly benchmarks.
