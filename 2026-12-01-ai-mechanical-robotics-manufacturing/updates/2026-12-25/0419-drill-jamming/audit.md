# Ultrasonic Acoustic Dataset of Industrial Drill Degradation and Failure — audit

**Status:** qualifying public dataset + reproducible AI experiment; candidate pending identifier allocation because multiple open PRs already reserve overlapping P/D numbers.

## Primary records and chronology
- Dataset: Chevtchenko, Ibnul & Afshar, *Ultrasonic Acoustic Dataset of Industrial Drill Degradation and Failure*, Western Sydney University, DOI [10.26183/v7kh-b648](https://doi.org/10.26183/v7kh-b648).
- Dataset made available: 2026-04-24. Data production: 2024-11-01 to 2025-01-31.
- Paper: Silva et al., *Acoustic Anomaly Detection for Early Identification of Drill Jamming*, arXiv:2611.07356v1, first submitted 2026-11-05. The paper states ©2026 IEEE and accepted for INDIN 2026; this is not a journal DOI.
- Keep dataset publication date and paper preprint/acceptance status separate.

## Physical dataset
- CNC machining centre drilling iron plates with 4 mm carbide drills, each run to critical failure.
- 17 physically distinct industrial drills, foldered by drill ID 1–17; lifetimes: 9 short-life drills (18–30 holes), 7 medium-life drills (31–60 holes), and one long-life drill (107 holes).
- Raw files are ultrasonic microphone WAV recordings. MEMS ultrasonic microphone is inside the CNC enclosure; the paper also describes standard microphones at 96 kHz and ultrasonic microphones at 192 kHz, but only the highlighted ultrasonic channel is used for the reported model.
- Acoustic phenomena of interest are above 20 kHz. Data publisher says the corpus is organised by drill ID.
- Access condition: Open. Dataset licence: CC BY-NC-SA 4.0; non-commercial redistribution only, with attribution and share-alike. Do not apply this licence to unrelated code or paper assets.

## Actual AI experiment
- 46 features per segmented hole/window: mean and standard deviation of 20 MFCCs (40 values), RMS energy (2), spectral centroid (2), spectral bandwidth (2).
- Segmentation: continuous recording segmented into individual holes; 1,024-sample frame, 512-sample hop (50% overlap).
- Semi-supervised MLP autoencoder: 46-D input, hidden layers 32-16-32, ReLU; trained on stable first five holes from each of 16 training drills. Threshold = 99.5th percentile of training reconstruction MSE.
- Supervised comparator: XGBoost on same 46-D descriptors; class imbalance handled using scale_pos_weight; genetic hyperparameter search (population 20, 10 generations), GroupKFold 5-fold for tuning.
- Labels: first 50% of tool life normal; middle 30% transition/unlabelled; final 20% pre-failure anomaly.
- Evaluation: Leave-One-Drill-Out (LODO), each complete drill held out. Consolidated AE F1 0.81, recall 1.00, AUC 0.8294; XGBoost F1 0.55, recall 0.47, AUC 0.7559. AE detected the critical region on all 17 test drills but generated 8 false alerts among 17 stable regions; report this safety/false-alarm trade-off, not merely perfect recall. Wilcoxon signed-rank p<0.001 is reported by authors.

## Split/leakage and validity audit
- Strong point: drill-level LODO avoids leakage from adjacent windows or the same physical drill appearing in both train and test. XGBoost hyperparameter tuning also uses GroupKFold by drill.
- AE threshold is derived from training reconstruction errors, not test errors.
- The first-five-hole normal baseline is specified for training drills; ensure all feature scaling/normalization is also fit only within each fold when reproducing.
- Limitations: only 17 drills, one nominal drill diameter/tool type (4 mm carbide), one machining setup/material context; thresholds likely not portable to other geometries/cutting parameters. The 50/30/20 lifetime labels are operationally convenient but simplify continuous wear and can make the anomaly region relative to each drill's eventual lifetime rather than an online-known failure horizon.
- The 17 drills are the independent experimental units; overlapping 1,024/512 windows are not independent samples.
- This is an offline benchmark, not evidence of deployed real-time controller integration.

## Reproducibility and coverage
- Paper reports public scripts and dataset; the WSU repository page lists open access and the WAV hierarchy. Hyperparameter search ranges and model architecture are described in the paper.
- Data DOI is stable; no semantic dataset version number was found on the metadata page.
- Exact total WAV bytes, file count, per-drill recording duration, and raw sample counts are not stated in the retrieved repository metadata; do not infer them from the 17 drill count.
- Runtime extraction was attempted from the WSU data host in this environment but DNS resolution failed. No files were downloaded, subset extracted, cleaned, mirrored, or checksummed. No SHA-256 is claimed.

## Decision
This qualifies as a main-list candidate because it has an openly accessible, specifically licensed raw dataset and a verifiable AI experiment with a physically grouped leave-one-drill-out evaluation. Formal P/D numbering and README index insertion are deferred: current open repository PRs already reserve overlapping P/D identifiers (including P266/D477 and P267/D478), so assigning another number now would create an avoidable collision. No existing file was overwritten.
