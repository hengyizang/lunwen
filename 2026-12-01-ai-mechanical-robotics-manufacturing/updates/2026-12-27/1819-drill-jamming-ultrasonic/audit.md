# Acoustic Anomaly Detection for Early Identification of Drill Jamming — audit

Date: 2026-12-27 (Asia/Shanghai)
Decision: **P266 / D477 — include as a qualified AI experiment + accessible source-data entry; raw mirror deferred because this runtime could not resolve the data host.**

## Paper and version
- Silva et al., *Acoustic Anomaly Detection for Early Identification of Drill Jamming*.
- arXiv:2611.07356v1, first submitted 2026-11-05; arXiv DOI: https://doi.org/10.48550/arXiv.2611.07356. Accepted for IEEE INDIN 2026; do not describe it as an already paginated IEEE journal article.
- AI task: early detection of drill-jamming / pre-failure from ultrasonic acoustic signals.
- Models: semi-supervised MLP autoencoder trained on normal operation vs supervised XGBoost with evolutionary hyperparameter optimization.
- Validation: leave-one-drill-out (LODO) across 17 physically distinct 4 mm carbide drills. Each drill is held out in turn; this is materially stronger than random overlapping-window splits.
- Reported consolidated metrics: autoencoder F1 0.81, recall 1.00, AUC 0.8294; XGBoost F1 0.55, recall 0.47, AUC 0.7559. Wilcoxon signed-rank p<0.001.
- The autoencoder confusion summary reports 17/17 anomaly cases detected but also 8 false alarms among 17 normal cases. Therefore recall 1.00 is not equivalent to operationally acceptable precision or low alarm burden.
- Critical limitations: only 17 physical tools; labels simplify continuous degradation into stable / critical pre-failure regions; thresholds are specific to 4 mm carbide drills and may not transfer to other geometries or cutting conditions. The aggregate 17+17 confusion entries are not 34 independent drills or production lines.

## Dataset provenance — separate from paper date
- Dataset title: *Ultrasonic Acoustic Dataset of Industrial Drill Degradation and Failure*.
- DOI: https://doi.org/10.26183/v7kh-b648
- Institutional record: Western Sydney University ResearchDirect; access condition marked Open.
- Temporal coverage: 2024-11-01 through 2025-01-31. This is older source data used by the 2026 paper, not a newly collected 2026 dataset.
- Physical units: 17 drills, each monitored through life until critical failure; 4 mm carbide drill bits; 18–30 holes (short life), 31–60 (medium), and one 107-hole long-life drill.
- Raw data format: WAV recordings, organised by drill ID 01–17. Experimental setup describes three standard microphones at 96 kHz and three ultrasonic microphones at 192 kHz; the paper's reported model uses the selected ultrasonic microphone channel.
- Institutional directory lists 17 ZIP archives, approximate displayed sizes (MB): 335, 707, 170, 213, 149, 342, 126, 114, 117, 145, 301, 122, 362, 229, 183, 156, 273; total approximately 4,044 MB (directory-rounded values, not exact byte count). Files show 2026-04-24 modification timestamps; parent dataset folder shows 2026-08-06. No immutable semantic dataset version is stated.
- Dataset licence: CC BY-NC-SA 4.0; rights statement: Western Sydney University copyright. Non-commercial, attribution and share-alike obligations apply. Do not treat the paper's IEEE personal-use statement as a data licence.
- Reproducibility: paper provides feature engineering and LODO protocol; author-linked code and dataset DOI are cited in the paper. Confirm exact code snapshot and audio-to-feature pipeline before claiming bitwise reproduction.

## Leakage / validity audit
- LODO prevents samples from one physical drill appearing in both train and test, addressing the principal inter-tool leakage risk.
- Within each fold, the autoencoder uses normal early-life portions; paper describes first 50% of tool life as stable modelling regime and final 20% as critical region. The middle region is not the critical positive target.
- Remaining concerns: only 17 groups; drill geometry and machining conditions are narrowly scoped; any threshold or feature normalisation fitted globally rather than inside each fold could leak. A reproduction should recompute scaling, threshold calibration and feature selection inside each training fold and publish fold-level predictions.
- False-positive cost is material: 8/17 normal cases alerted in the consolidated confusion summary. Report precision, false alarms per tool-hour / per hole, lead time, and calibration in addition to recall/F1/AUC.

## Download and redistribution status this run
- Official institutional directory was enumerated and individual archive sizes verified from its index.
- Attempted download of drill_08.zip (listed 114 MB) failed because the execution environment could not resolve the Western Sydney data host (DNS failure). No archive was received, extracted, cleaned, mirrored, or checksummed. No SHA-256 is claimed.
- Official source links are retained below. The user repository contains audit metadata only; it does not redistribute the source audio.
