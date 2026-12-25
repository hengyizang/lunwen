# Candidate audit — Learning-Augmented Robotic Automation (LARA)

Audit date: 2026-12-25 23:19 Asia/Shanghai
Status: candidate only; NOT eligible for the public-data main list.

## Bibliographic identity and dates

- Yunho Kim, Van Quan Nguyen, Taewhan Kim, Young Jin Heo, Joonho Lee, “Learning-augmented robotic automation for real-world manufacturing.”
- arXiv:2604.22235; first submitted 2026-04-24. This is the preprint first-public date.
- Nature Communications early online publication: 2026-12-12; received 2026-04-24; accepted 2026-10-21.
- DOI: 10.1038/s41467-026-79488-4. The publisher marks this early-access accepted article as citable and says it may be further edited before Version of Record.
- Publisher OA licence: CC BY 4.0 for the article, subject to third-party material exclusions.

## Actual AI system and experiments

LARA is a hybrid factory automation architecture, not a single end-to-end VLA. A task scheduler and pre-taught motions handle structured workflow segments; learned controllers handle deformable cable insertion and soldering; a neural 3D safety monitor observes the shared workspace.

The project describes three learned components: visual-servoing controller, imitation-learning controller, and neural 3D safety monitor. It compares task controllers with (i) naive imitation learning that removes the structured image-processing pipeline and learns directly from full-resolution stereo RGB, (ii) a fine-tuned π0.5 VLA, and (iii) conventional image-segmentation/depth or RGB pose-estimation plus rule-based waypoint pipelines. For motor-core functional grasping, cable insertion and soldering/tool-tip alignment, the proposed controllers report >99% success across 150 trials per subtask. Generic learning variants grasp nearly as often but less frequently in the required pose and need multiple cable-insertion recovery attempts. Do not interpret the 150 trials as 150 production units.

Real production-line deployment at Neuromeka's Pohang electric-motor factory ran continuously for 5 h 10 min and produced 108 motors. The robot performed 324 cable insertion-and-solder operations; two failed due to premature insertion termination, i.e. 322/324 = 99.38% per-operation success (reported as 99.4%). Product-level tensile and electrical QC passed for the produced motors. The study also reports a blind solder-joint preference test with 50 people. The deployment was performed without physical fencing; the neural 3D safety monitor slowed/paused when workers approached and resumed autonomously.

## Data and reproducibility boundary

- The article says less than 20 minutes of real-world data per task were used. This is a training-data budget, not a publicly released dataset size.
- Supplementary Data 1 contains only source data underlying Figure 5: individual human/robot cycle-time measurements and participant-level blind Top-2 preference-test results.
- The authors explicitly state model weights and training datasets are not publicly available because they are specific to the dedicated hardware setup and have limited standalone utility without it.
- Reusable software modules are released separately under Apache-2.0 at https://github.com/neuromeka-robotics/neuromeka-il; code availability does not make the private training data or weights public.
- Therefore this paper has substantial real-world AI evidence but fails the user's main-list requirement for accessible original training data, immutable dataset version, and complete reproducible split/recipe. Keep as a research candidate only; do not assign P/D IDs or mirror data.

## Evaluation interpretation and risks

- The 5 h 10 min / 108-motor deployment is one factory deployment, not repeated independent factory/site validation.
- 99.4% refers to 324 cable insertion-and-solder operations, not 108 independent robot episodes.
- Subtask comparison is 150 trials per subtask; exact split construction and trial-level data are not publicly downloadable in the cited materials.
- Product QC (tensile/electrical) is distinct from robot task success and from the human preference test.
- No public raw camera/robot-state training trajectories, checkpoint, full dataset manifest, or public train/validation/test split was verified.

## Primary sources

1. Nature Communications article and date/licence/data statement: https://www.nature.com/articles/s41467-026-79488-4
2. arXiv preprint and first submission: https://arxiv.org/abs/2604.22235
3. Author laboratory project page with controller comparisons and production deployment: https://lee-robotics.github.io/projects/solder/
4. Apache-2.0 reusable software modules: https://github.com/neuromeka-robotics/neuromeka-il

No source code or dataset from this user's repository was used to identify or substantiate the research.
