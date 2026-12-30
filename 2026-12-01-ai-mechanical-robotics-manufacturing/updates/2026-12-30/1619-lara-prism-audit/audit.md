# 2026-12-30 16:19 — LARA / PRISM evidence audit

## Scope and decision
This batch records two materially relevant public research findings in AI × industrial robotics/manufacturing. Neither is promoted into the formal main list in this batch because the required reproducibility/access/rights conditions are not fully met. No raw third-party data was copied.

## A. Learning-augmented robotic automation for real-world manufacturing (LARA)

- Journal: Nature Communications (Article in Press / early access).
- Online publication: 2026-12-12. Received 2026-04-24; accepted 2026-10-21.
- DOI: https://doi.org/10.1038/s41467-026-79488-4
- Earlier preprint: arXiv:2604.22235; v1 2026-04-24, v2 2026-11-06. Do not confuse preprint date with journal publication date.
- Real factory task: deformable cable insertion and soldering on an electric-motor line, plus motor grasping and neural 3D safety monitoring.
- Architecture: explicit FSM/task scheduler and pre-taught motions combined with learned visual-servoing and imitation-learning controllers, plus a neural 3D occupancy/safety monitor.
- Baselines: task-specific conventional geometry/perception pipeline, naive ACT-style imitation learning without structured image pipeline, and fine-tuned π0.5 VLA.
- Task-controller evaluation: 150 trials per subtask; cable insertion and soldering split evenly across three PCB holes (50 per hole); five cable variants per hole for insertion. Proposed controllers reported >99% on the three subtasks; conventional pipeline was about 65% on insertion/soldering. This is task-specific evaluation, not a held-out cross-factory benchmark.
- Production run: 5 h 10 min, 108 motors, 324 cable insertion/solder operations, 2 premature-termination failures; 99.4% operation success and product QC passed. This is a single production-line deployment, not 108 independent dataset units.
- Data budget: approximately 8 min motor grasping, 20 min cable insertion, 4 min soldering, 9 min PCB-hole mask predictor. Safety monitor trained with simulation plus <8 min real LiDAR without human presence; simulation obstacles provide positive occupancy examples.
- Safety occupancy prediction runs at 10 Hz.
- Data availability limitation: Supplementary Data 1 contains source data for Fig. 5 (cycle-time measurements and participant-level blind preference results). Model weights and training datasets are explicitly NOT public, due to hardware-specific setup and limited standalone utility.
- Code availability: reusable imitation-learning controller code (data collection, training, deployment, DAgger and FSM example) released under Apache-2.0 at https://github.com/neuromeka-robotics/neuromeka-il. Deployment interface currently targets Neuromeka robots.
- Article license: CC BY 4.0.
- Decision: high-value real-world evidence, but not a fully reproducible open dataset/model benchmark. Candidate/reference only; do not claim public training data or weights.

## B. PRISM: Precision and contact-rich Real-world Industrial Skill Dataset with Multimodal Sensing

- Paper: arXiv:2608.17962, first submitted 2026-08-18; IROS 2026 paper.
- Authors: Tengbo Yu et al.; Peking University and collaborators.
- Author project page: https://tengbo-yu.github.io/PRISM/
- Scale: >5,000 robot trajectories and >5,000 paired human demonstrations; >45 hours; >25 tasks; approximately 27M images reported on the author project/data listing. Modalities include multi-view RGB-D, 6DoF force/torque, robot state, tactile for a subset. Three robot platforms and three gripper types.
- Data modalities/frequencies in paper: RGB/depth 15 Hz; visuotactile 30 Hz; joint and gripper state 15 Hz; 6DoF force/torque 100 Hz.
- AI experiment: ACT, Diffusion Policy and π0 behavior-cloning baselines. Pretrain on full 5,000-demo PRISM corpus then task fine-tune. Three real-robot tasks: electronic plug/unplug, vernier-caliper packaging, conveyor sorting. 100 vs 200 task demonstrations; each configuration evaluated for 20 trials.
- Reported with 200 task demonstrations: π0 success 20% plug/unplug, 80% caliper packaging, 75% conveyor sorting. With full-dataset pretraining plus task fine-tuning: π0 25%, 85%, 85%, respectively. ACT/DP results also in paper.
- Experimental caveat: evaluation platform/layout kept consistent with data collection environment; no demonstrated cross-site or unseen-workcell generalization. The 20-trial estimates have substantial uncertainty. Training/test split details and a rigorous held-out operator/scene split need further inspection before strong generalization claims.
- Access: author project page links the data; ModelScope listing reports 53.02 GB and Apache License 2.0, updated 2026-09-29. However, the author project page/paper excerpt does not independently state a dataset license. Treat ModelScope metadata as a platform-provided license claim, not yet reconciled with upstream rights. No mirror or redistribution in this batch.
- Decision: strong open-data candidate with actual robot experiments, but rights provenance and split details require clarification before formal main-list promotion.

## Duplicate and integrity policy
- This batch is a new date/time-stamped audit directory; it does not overwrite prior entries.
- No formal P/D identifier assigned.
- No core index change because neither item passes every mandatory main-list gate.
- No downloaded or redistributed dataset; therefore no dataset checksums are claimed.
