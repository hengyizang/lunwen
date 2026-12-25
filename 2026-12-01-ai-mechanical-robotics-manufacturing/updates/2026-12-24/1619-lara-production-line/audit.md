# Candidate audit: Learning-augmented robotic automation for real-world manufacturing

Audit date: 2026-12-24 (Asia/Shanghai)
Status: literature candidate; not a dataset-main-list admission.

## Identity and publication timeline
- Title: Learning-augmented robotic automation for real-world manufacturing
- Authors: Yunho Kim, Van Quan Nguyen, Taewhan Kim, Young Jin Heo, Joonho Lee
- arXiv: 2604.22235; v1 2026-04-24, v2 2026-11-06.
- DOI: 10.1038/s41467-026-79488-4
- Nature Communications published online: 2026-12-12; received 2026-04-24; accepted 2026-10-21. Do not use a later issue assignment as first-publication date.
- Publisher article is CC BY 4.0, subject to third-party-material exclusions.

## Actual system and experiments
Hybrid industrial automation system on an electric-motor production line:
- explicit task scheduler and pre-taught waypoint motions for structured steps;
- learned visual-servoing controller for motor grasp/pose correction;
- ACT-based imitation-learning controller for cable insertion and soldering/tool-tip alignment;
- neural 3D safety monitor for worker proximity, speed reduction/stop and autonomous resume.
- A fine-tuned pi0.5 VLA baseline and naive ACT-IL baseline were compared, along with conventional pipelines.
- Authors report <20 minutes real data per task (about 8 min grasping, 20 min insertion, 4 min soldering; wording in paper distinguishes task data budgets).
- Subtask evaluations: 150 trials per subtask. Their learned controllers report >99% success on the three subtask evaluations; generic baselines perform worse on precision-sensitive insertion/soldering.
- Production deployment: 5 h 10 min continuous operation, 108 motors, 324 cable insertion/solder operations, 2 early-termination failures; 99.4% per-operation success. Product QC included tensile and electrical tests.
- Blind top-2 preference test: 50 participants; robot solder joints in top two 78% (source project page).

## Data and reproducibility boundary
- Supplementary Data 1 (XLSX) is public and contains source data underlying Figure 5: individual human/robot cycle-time measurements and participant-level blind preference results.
- Training datasets and model weights are explicitly not public; authors say these are specific to dedicated hardware and have limited standalone utility without it.
- Reusable controller/data-collection/training/deployment/DAgger code is released in Neuromeka-IL under Apache-2.0; this does not substitute for missing training data or checkpoints.
- Therefore this is a strong real-world deployment paper with limited public supplementary evaluation data, not a fully reproducible open dataset entry.

## Leakage / interpretation risks
- 108 motors and 324 operations are production outcomes, not independent training examples.
- 150 trials/subtask are controlled evaluations; do not combine these with factory deployment totals.
- 99.4% is per cable insertion/solder operation, not a universal product pass rate; the publisher abstract separately reports product-level QC.
- The deployed controller is hybrid, not an end-to-end VLA. Do not attribute the production result to pi0.5.
- The VLA baseline is fine-tuned pi0.5; baseline comparisons are task/data-budget specific.
- No public training episode manifest, per-operator split, fixed data hash, or model checkpoint was found.

## Admission decision
Keep as a high-value paper candidate for AI × robotics / mechatronics / manufacturing. Do not assign a formal dataset D-number: the core training trajectories and weights are unavailable. Do not mirror proprietary production data. The public XLSX is supplementary evaluation data only.

## Primary sources
- Nature Communications: https://www.nature.com/articles/s41467-026-79488-4
- arXiv version history: https://arxiv.org/abs/2604.22235
- Author lab project page: https://lee-robotics.github.io/projects/solder/
- Supplementary and data availability statement: https://www.nature.com/articles/s41467-026-79488-4
- Reusable code: https://github.com/neuromeka-robotics/neuromeka-il
