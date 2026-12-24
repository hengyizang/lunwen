# FactoryNet official release correction — 2026-12-25 05:19 Asia/Shanghai

## Status
Existing project record only; no new P/D identifier and no duplicate index entry. This is a substantive release-metadata correction against the earlier FactoryNet v1/v2-scale description.

## Primary-source findings
- Paper: Petersen et al., *FactoryNet: A Large-Scale Dataset toward Industrial Time-Series Foundation Models*, arXiv:2605.09081. First submitted 2026-05-13. The alphaXiv record surfaced here identifies a later v5 dated 2026-10-08; do not use the older v2 abstract's 51M / ~23k figure as current release size.
- Current official Hugging Face dataset card/repository (checked 2026-12-25): v4 card states 56,591 end-to-end task executions, 113M logged timesteps, 7 embodiments, 4 tasks, 27 anomaly types. Current viewer exposes 40.6M rows, while repository storage totals 25.6 GB; these are different counters and must not be conflated.
- Current file-tree view shows data/ 13.7 GB, real_csv/ 11.4 GB and sim_csv/ 421 MB. HF repo history identifies the v4 card commit and subsequent data-layout commits. Pin an immutable commit for reproducible work; 'main' is mutable.
- Dataset composition stated on the card: 14,847 real and 41,744 simulated executions. Do not infer all seven embodiments are real: UR5/UR10/UR30 are simulation-only; several source subsets are adapted from upstream datasets.
- Per-subset license: novel laboratory and synthetic subsets MIT; voraus-AD CC BY-NC-SA 4.0; AURSAD CC BY 4.0; CNC subset follows its upstream source terms. No blanket MIT claim is valid for the whole corpus.

## AI experiments reported in the paper
- S-E-F-C schema: Setpoint, Effort, Feedback, Context; anomaly detection predicts effort/torque from commanded setpoints and flags residuals.
- MLP anomaly detector: mean AUROC 83.2%; miscommutation AUROC 99.2% in the paper's reported experiment.
- TCN-Transformer multi-step forward-dynamics prediction: per-joint error below 0.01 rad for mean 156.7 steps of a 200-step horizon.
- Cross-embodiment zero-shot test: Yu-Cobot Pick & Place source to UR3e Screwdriving target, mean-centered MAE 0.339 ± 0.006 versus kinematic baseline 0.373 ± 0.005. This is one evaluated source-target pair, not broad proof of universal transfer.
- Sim-to-real batch replay: 1,155 paired episodes; reported joint RMSE 3.65 and TCP position RMSE 13.16 mm. End-effector mismatch (sim Robotiq 2FG85-style vs real OnRobot 2FG14) is an explicit confound.

## Split, leakage and interpretation risks
- Current card explicitly warns recording context (program, day, speed override) partly predicts fault labels on real robots. Real fault evaluation should be restricted within a single recording session or use a carefully grouped session holdout; random row/time-step splits risk leakage.
- Synthetic UR5/UR10/UR30 results are sim-to-sim, not physical transfer. Synthetic fault validity gate favours detectable faults; simulated motor current is not calibrated to real robots out of the box.
- KUKA KR10 KSS 8.3 lacks joint velocity, commanded TCP pose and TCP force/torque over RSI; these channels are null, not zero-valued measurements.
- Adapted subsets inherit upstream provenance and license. Keep source IDs and episode grouping intact; do not combine adapted duplicate records across splits.

## Reproducibility / access
- Official dataset: https://huggingface.co/datasets/Forgis/FactoryNet
- Official code/configs: https://github.com/Forgis-Labs/FactoryNet
- Current page says Parquet; dataset card and file tree provide schema and subset layout. Use immutable HF commit SHA and report exact subset/license, split manifest, source episode IDs, and software commit in any experiment.
- No raw data were downloaded, transformed, mirrored, or checksummed in this run. No SHA-256 is claimed.

## Other surfaced manufacturing resources (not new main-list records in this batch)
- 3D-ADAM is an earlier dataset: arXiv first public 2025-07-10; ICRA 2026 proceedings added to IEEE Xplore 2026-09-30. Current HF card reports CC BY-NC-SA 4.0 and 669 GB; its 9k viewer rows are not scan count. The paper reports 14,120 scans of 217 parts and 27,346 defects. Do not call this a newly released 2026 dataset.
- AMVOS is already covered by earlier project audit. ORNL/Harvard Dataverse record says 90 clips / 900 annotated frames, made available 2026-05-15; five process streams are named, while publication summary says four process families. Avoid treating frames as independent videos or clips.
- Open IIoT Datasets (arXiv:2612.16578, first submitted 2026-12-10) describes six open 24-hour plant scenarios with time-aligned IIoT messages, asset positions/states and AGV faults, plus digital model and generator. The inspected abstract provides no concrete trained AI benchmark or quantitative model result; therefore it does not meet the main-list AI-experiment gate in this audit.

## Sources
See sources.md for publisher/author/dataset evidence and checked dates.
