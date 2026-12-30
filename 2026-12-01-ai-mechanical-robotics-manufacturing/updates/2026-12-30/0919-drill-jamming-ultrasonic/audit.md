# Candidate audit — Acoustic Anomaly Detection for Early Identification of Drill Jamming

Audit date: 2026-12-30 09:19 Asia/Shanghai
Disposition: candidate-only pending immutable dataset version and exact file-manifest verification; no P/D identifier assigned.

## Scholarly identity and dates
- Maria Beatriz Silva, Lucas Edson Silva de Araújo, Sergio F. Chevtchenko, Ermeson Andrade, Danilo Araujo, Saeed Afshar, “Acoustic Anomaly Detection for Early Identification of Drill Jamming”.
- arXiv:2611.07356 v1 first submitted 2026-11-05.
- Accepted for IEEE International Conference on Industrial Informatics (INDIN 2026), according to the arXiv manuscript. A final proceedings DOI / publication date was not independently verified in this audit.
- Dataset is a separate earlier release: Western Sydney University, “Ultrasonic Acoustic Dataset of Industrial Drill Degradation and Failure”, DOI 10.26183/v7kh-b648; data made available 2026-04-24; acquisition period 2024-11-01 to 2025-01-31. The institutional record does not expose an explicit semantic version number; do not invent v1.

## Original data and scale
- Official institutional repository record: https://research-data.westernsydney.edu.au/published/eb7b78503f7f11f1a4923741fec30ff7/
- Official directory listing: https://rds.westernsydney.edu.au/Centres/ICNS/2026/Drill_Dataset_17_Drills_2026/
- 17 physically distinct 4 mm carbide drills, each monitored through tool life to critical failure while drilling iron plates.
- WAV ultrasonic recordings organised by drill ID 01–17. Short-life tools: 18–30 holes; medium-life: 31–60 holes; one long-life tool: 107 holes.
- Official directory lists 17 ZIP files, one per drill, with displayed sizes totalling approximately 4,044 MB (directory units shown as M; approximate aggregate, not a downloaded byte count). Individual displayed sizes: 335, 707, 170, 213, 149, 342, 126, 114, 117, 145, 301, 122, 362, 229, 183, 156, 273 MB.
- Dataset licence recorded by Western Sydney University: CC BY-NC-SA 4.0; rights statement: Copyright Western Sydney University. Non-commercial and ShareAlike conditions apply. The article itself is a separate IEEE-copyrighted accepted manuscript; do not conflate article rights with dataset rights.
- Access condition is listed as Open. The official directory was readable, but this run did not download the WAV archives; no extraction, cleaning, mirror, or locally computed checksum is claimed.

## Actual AI experiments
- Sensor: ultrasonic MEMS microphone inside CNC enclosure; 192 kHz ultrasonic recording. Paper states three audible-range microphones at 96 kHz and three ultrasonic microphones at 192 kHz were installed; the highlighted ultrasonic channel is used in the study.
- Per-hole segmentation: 1,024-sample frame, 512-sample hop (50% overlap).
- Features: 46-dimensional vector from mean and standard deviation of 20 MFCC coefficients, RMS energy, spectral centroid and spectral bandwidth.
- Semi-supervised MLP autoencoder: hidden widths 32–16–32, ReLU; trained only on healthy data. For each LODO fold, use the first five holes from 16 training drills; threshold set at the 99.5th percentile of training reconstruction MSE.
- Supervised XGBoost: same 46-dimensional features; class-weight adjustment; GA hyperparameter search (population 20, 10 generations, GroupKFold with five partitions) before final LODO evaluation.
- Labels: first 50% of each drill life = normal; middle 30% = unlabeled transition zone; final 20% = pre-failure/anomalous. This is a paper-defined relative-life label, not an independent sensor-confirmed onset timestamp.
- Evaluation: Leave-One-Drill-Out (17 folds), with the held-out physical drill absent from training. Reported consolidated results: AE F1 0.81, recall 1.00, AUC 0.8294; XGBoost F1 0.55, recall 0.47, AUC 0.7559. Wilcoxon signed-rank test reports p<0.001.
- Important interpretation: AE's recall 1.00 comes with 8 false alarms among 17 normal drill cases in the consolidated confusion matrix (9 true negatives); it is not a zero-false-alarm detector. The 17 drills, not the overlapping windows, are the independent generalization groups.

## Leakage, validity and reproducibility
- LODO is a strong design choice: it prevents windows from one physical drill appearing in both train and test. GA tuning uses GroupKFold, also grouping by drill.
- Overlapping 50% windows are highly correlated; never randomly split windows. Reproduction must preserve complete drill IDs as groups.
- Label boundaries are defined by relative tool life (first 50%, final 20%) and leave a 30% unlabeled transition. Reported recall is therefore conditional on this constructed definition.
- Only 17 drills, one drill diameter/material family, one CNC environment and one sensor placement are represented. External factory, machine, material and sensor transfer remain unproven.
- The article links code and data. The author-linked code repository appears to include raw and segmented data plus scripts, but the authoritative institutional data source remains the Western Sydney University repository. The repository's code/data licence is not assumed to supersede the institution's CC BY-NC-SA 4.0 dataset terms.
- The official directory gives archive sizes and drill-level file layout but not an explicit version tag or checksum manifest in the visible index. No immutable release hash was verified. This is the outstanding reason for candidate-only status.
- No raw WAV files were copied to the user's repository. No local SHA-256 is claimed.

## Decision
High-value AI × mechanical machining / predictive maintenance candidate with a concrete cross-tool validation experiment and open institutional data route. Keep candidate-only until the institutional record exposes an immutable release version and a verifiable file manifest/checksum. Do not assign permanent P/D IDs or alter the core index in this batch.
