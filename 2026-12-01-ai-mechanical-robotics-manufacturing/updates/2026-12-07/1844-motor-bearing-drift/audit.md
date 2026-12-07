# 2026-12-07 18:44 — Motor-Bearing drift-detection replication dataset

## Decision
新增 D229 / P215。该条目是 KU Leuven RDR 发布的真实电机—轴承台架数据及其对应的 2026 年 LSDD+ 漂移检测论文复现实验资源。它不是新采集数据论文；数据公开日期与期刊论文上线日期分开记录。

## Dataset identity and provenance
- Dataset: Motor-Bearing Dataset: Replication Data for “Efficient drift detection and model adaptation for edge MLOps leveraging class separability in the latent space”
- Author: Lara Luys; KU Leuven RDR, version 1.0
- Dataset DOI: https://doi.org/10.48804/AZC8LR
- Publication date: 2026-10-02 (Dataverse citation metadata and file timestamps)
- Access: public, 1.8 GB ZIP / Globus
- License: CC BY-SA 4.0 (dataset-level declaration)
- 24 CSV files, 4 bearing conditions (ideal, misaligned, faulty, weighted) × 3 speeds (10, 20, 30 rev/s) × 2 vibration-sensor positions. Each file has 600,001 samples except one 600,000-sample file: total 14,400,023 sample rows by the dataset description.
- The page exposes per-file MD5 values; no whole-ZIP SHA-256 was independently computed in this run.

## AI experiment and associated paper
- Paper: Lara Luys, Prangon Ghose, Mathias Verbeke, “Efficient drift detection and model adaptation for edge MLOps leveraging class separability in the latent space.”
- DOI: https://doi.org/10.1016/j.future.2026.108872
- Venue: Future Generation Computer Systems, volume 188 (2026); KU Leuven institutional publication record describes it as published online.
- Method: LSDD+, a latent-space drift detector with model-adaptation strategy, compared against state-of-the-art drift detectors on three semi-synthetic datasets. KU Leuven's publication record confirms the task and comparative evaluation; the Dataverse record explicitly identifies this motor-bearing collection as replication data for this paper.
- Metric caution: accessible abstract/institutional summary states efficiency improves significantly while drift-detection ability remains comparable; detailed numeric table and exact per-dataset scores were not independently verified in this run, so no numeric score is asserted.
- Reproducibility: dataset files are public; the paper DOI is stable. Exact paper code/commit and a per-file experiment manifest were not confirmed.

## Split/leakage audit
The dataset varies speed and sensor position, both of which deliberately induce distribution drift. Randomly splitting overlapping windows from the same continuous CSV would produce severe temporal leakage. Recommended evaluation: hold out complete CSV recordings and report (a) unseen speed, (b) unseen sensor position, and (c) joint unseen speed+position. Keep all windows from a recording in one partition. The publisher metadata does not expose a canonical train/validation/test split; do not describe a random window split as cross-condition generalization.

## Important distinction
A separate 2026 Springer paper on localized induction-motor bearing faults (DOI 10.1007/s00202-026-03825-5; published 2026-11-24) is a model-based parameter-estimation study, not the AI experiment associated with this dataset. It uses voltage/current measurements and estimates motor parameters; it must not be conflated with the LSDD+ replication dataset.

## Scope and limitations
This is a mechatronics / motor condition-monitoring dataset. It is real bench vibration data, not an industrial field fleet. No sampling frequency, sensor calibration, independent machine count, or repeated-run count was verified from the accessible metadata. The four labels are rig conditions; they should not be generalized as a complete bearing fault taxonomy.

## Evidence
See sources.md. No raw data were mirrored because the 1.8 GB archive is unnecessary to establish the index entry and no small official representative sample with a clear per-file subset citation was extracted in this run.
