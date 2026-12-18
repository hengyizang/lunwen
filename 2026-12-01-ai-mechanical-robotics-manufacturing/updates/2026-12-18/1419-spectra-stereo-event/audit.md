# SPECTRA — stereo event-camera multimodal driving dataset (candidate audit)

**Disposition (2026-12-18):** qualified research/data candidate for mobile-robot and autonomous-vehicle perception; not assigned a formal P/D identifier in this batch because concurrent open PRs already reserve overlapping P/D ranges. This is an audit note, not a new main-index row.

## Identity and dates
- Paper: Jihed Dachraoui, Anass El Moudni, Elsa Planterose, Sébastien Kramm, Hind Laghmara, Fabio Morbidi, Rémi Boutteau, “SPECTRA: A Stereo Event Camera Driving Dataset for Multimodal Perception”.
- First public paper version: arXiv:2612.26043 v1, submitted 2026-12-16. No journal DOI identified at this check; do not confuse the arXiv identifier with a journal DOI.
- Dataset release: announced in the same paper on 2026-12-16; no independent semantic dataset version/DOI was identified.
- Prior workshop version: IROS 2025 NeuRobots workshop, explicitly released no data and reported no quantitative evaluation. The 2026 paper is the first public data release and adds depth labels, QA, and baselines.

## Dataset scope and units
- 26 curated driving sequences, 24.8 minutes, 10.2 km; recorded on four days between October 2024 and July 2025.
- 29,553 stereo RGB pairs; 29,656 LiDAR scans; 25.7 billion asynchronous events; 27,648 depth-labelled frames.
- Sensor suite: two 1280×720 event cameras, stereo RGB pair, 32-beam OS1 LiDAR, RTK-aided GNSS/INS; GPS-aligned 20 Hz trigger is recorded in event streams.
- Per-frame products: measured sparse LiDAR points, densified depth, support map, moving-object layer, stereo disparity; per-sequence calibration and geo-referenced trajectory.
- Total release reported as 367.3 GB, split by sequence and data type. It is not a 367.3 GB monolithic file.

## Actual AI/algorithm experiments
- Monocular metric depth: Depth Anything 3 metric checkpoint, evaluated on 1,099 frames (every 25th image).
- Stereo event depth: SE-CFF public DSEC checkpoint evaluated zero-shot and after fine-tuning for 8 epochs on 18 training sequences; test uses 8 sequences not used for training (432 sampled frames).
- Stereo event network MAE: 3.89 px zero-shot → 2.60 px fine-tuned (33% reduction); RMSE 8.01 → 5.46 px. On measured sparse LiDAR points alone, MAE 3.57 → 2.56 px (28% reduction), reducing concern that gains merely imitate the densification fill.
- LiDAR odometry baselines are also reported against the GNSS/INS-anchored trajectory.
- The paper is a dataset paper with baseline evaluations, not a new robot policy or an autonomous driving control benchmark.

## Split, leakage and evaluation limits
- For the stereo-event network experiment, 18 sequences are used for fine-tuning and 8 held-out sequences for testing. The paper says test sequences were not used for training.
- The release does **not** yet provide an official train/validation/test split. The authors say official splits and further sequences will be added in a future release.
- Some conditions absent from training (2024 daytime and night) appear in the test set; these are condition-held-out observations, but the dataset is short and from one city. Do not generalize this as broad cross-city or cross-sensor validation.
- Only one night sequence and two tunnel sequences; no rain, fog or snow. Results for those conditions have limited independent sequence count.
- Densified depth is partly interpolated from accumulated LiDAR maps. Evaluate with support masks and sparse measured LiDAR as a separate check; the authors provide both.
- Label QA: 91% of compared supported pixels are within 10% of the nearest raw LiDAR scan; trajectory stays within 0.13 m of withheld INS according to the paper.

## Access, license and reproducibility
- Official data portal: https://litis-spectra.univ-rouen.fr/
- Paper: https://arxiv.org/abs/2612.26043
- Paper HTML: https://arxiv.org/html/2612.26043v1
- Toolkit/documentation: https://github.com/jiheddachraoui/SPECTRA
- Data license: CC BY-NC-SA 4.0. This permits non-commercial sharing/adaptation subject to attribution and ShareAlike; do not treat it as unrestricted commercial training data.
- Toolkit license: BSD 3-Clause; distinct from the data license.
- Authors publish archive sizes and SHA-256 values in FILES.json and unpacked-file checksums in SHA256SUMS.
- Reproducibility: public checkpoints and per-sequence calibration; paper provides baseline metrics. Full official split, semantic/object-detection labels, and additional weather conditions are future work.

## Acquisition / mirroring status
No raw archive was downloaded or mirrored in this audit. The official portal could not be fetched through the available web reader in this run, and the complete release is 367.3 GB. No subset was extracted and no local SHA-256 was computed. Use the official FILES.json/SHA256SUMS and select only a sequence/type archive after confirming the portal's current file manifest and license notice. Do not copy the paper's reported checksum as a locally computed checksum.

## Classification
**Mobile robotics / autonomous vehicle perception (adjacent robotics)**. Relevant to stereo event perception, depth estimation, odometry, localization and sensor fusion; not a mechanical design or industrial manufacturing dataset. Kept as a qualified candidate for the robotics stream, pending a later official split/version update and local file-level validation.
