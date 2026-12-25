# MSM milling dataset + experiment-disjoint Bayesian monitoring audit

Audit date: 2026-12-24 (Asia/Shanghai)
Status: candidate research increment; no formal P/D identifier assigned.

## Why this is an increment
A new peer-reviewed 2026-10-24 study evaluates the public Multi-Sensor and MTConnect (MSM) CNC milling dataset using experiment-disjoint nested evaluation and frozen cross-machine diagnostics. The dataset itself is older (first online 2026-04-24); do not misdate it as a December release.

## Primary paper
Shayakhmetova et al., “Bayesian Monitoring of Milling Processes: Experiment-Disjoint Evaluation and Cross-Machine Diagnostics,” Algorithms 19(11), 915 (2026), DOI: 10.3390/a19110915. Published 2026-10-24; received 2026-09-21, revised 2026-10-07, accepted 2026-10-20. Open access CC BY.

## Dataset provenance and access
Kim et al., “Multi-sensor and MTConnect dataset of metal cutting anomaly in milling from laboratory and industry settings,” Scientific Data 13, 945 (2026), DOI: 10.1038/s41597-026-07255-7. First online 2026-04-24; Version of Record valid 2026-06-30 (Crossmark).
Official dataset DOI: 10.34740/kaggle/ds/8392825
Kaggle landing page: https://www.kaggle.com/datasets/manufuturetoday/multi-sensor-for-metal-milling-anomaly
Dataset license stated in descriptor: CC BY 4.0.
Dataset duration: 8 h 12 min 23 s total; 4 h 44 min 38 s cutting time.
Machines: imi_vm20i (3:16:28), imi_vmx30ui (1:37:19), tmf_vf10 (3:18:35).
Modalities depend on machine: accelerometer CSV, sound WAV, MTConnect controller CSV, current-transformer CSV, lab NC programs, videos and expert label.csv; MTConnect XML information models and dataset_summary.xlsx are included. Industrial NC code withheld for confidentiality.
The dataset paper describes expert labels 0 normal, 1 abnormal requiring immediate stop, 2 tool defect.

## Actual AI experiment in the new paper
Observation unit: annotated cutting path, not individual temporal rows. The source machine imi_vmx30ui contains 927 paths from 19 experiments; second machine imi_vm20i contains 1,585 paths from 37 experiments.
Development assessment: 563 paths from 11 experiments, five repetitions of three experiment-disjoint outer folds and two group-disjoint inner folds. Frozen internal test: 172 paths from five experiments. The second-machine cohort is historically inspected and is descriptive transfer, not an independent sealed confirmation.
Primary binary target InterventionRequired merges abnormal + tool defect versus normal.
Inputs: MTConnect records, labels, XML descriptors and process context; high-frequency audio/video and separate raw sensor modalities are NOT included in this Bayesian paper's model.
43 semantically matched MTConnect channels retained (35 numerical, 8 state); feature extraction yields 29 statistics × 35 channels = 1,015 candidate features; top 64 selected inside each training fold by mutual information. Four path prefixes (25/50/75/100%) are assessed.
Models: Hierarchical Bayesian Adaptive Fusion (HBAF) of calibrated TabM and Gaussian Naive Bayes; 18 standalone model families include RF, ExtraTrees, HistGradientBoosting, XGBoost, LightGBM, CatBoost, TabM, FT-Transformer, Causal TCN, InceptionTime and PatchTST-style classifier. Direct controls include equal fusion, global fusion, MAP gate and no-hierarchy.

## Results and interpretation
Development OOF (563 paths): HBAF MCC 0.6383, PR-AUC 0.8552, AUROC 0.9548, Brier 0.0773. Equal fusion has better PR-AUC 0.8609 and Brier 0.0737; no-hierarchy has better MCC 0.6716 and macro-F1 0.8262. Expanded Holm-adjusted tests do not establish systematic benefit from hierarchy/posterior integration.
Frozen internal (172 paths): HBAF MCC 0.4587, PR-AUC 0.5820, AUROC 0.7603.
Frozen cross-machine (1,585 paths, 37 experiments; previously inspected): HBAF MCC 0.1040, PR-AUC 0.2809, AUROC 0.4871; recall only 0.0146 at specificity 1.0. XGBoost MCC 0.4068, CatBoost PR-AUC 0.9188. These are descriptive frozen results, not prospective independent confirmation.

## Leakage and reproducibility assessment
Positive: all partitions are experiment-disjoint; preprocessing, feature ranking, imputation and scaling are fitted within each training boundary; 5 repeated assessments are not treated as independent experiments.
Caveat: both machines' schema metadata are used for channel compatibility, so this is schema-aware transfer, not strict source-only domain generalization.
Caveat: second-machine data had historical inspection and cannot be called a sealed unseen target.
Caveat: model uses MTConnect path summaries rather than synchronized raw audio/accelerometer fusion; do not describe it as a multimodal raw-signal model.
Reproducibility: paper provides extensive supplementary materials (Tables S1-S32, Figures S1-S26); source code and supporting materials linked by the paper are available in the authors' public repository. Dataset has original synchronized raw modalities and XML metadata.

## Scope decision
This qualifies as a paper-level AI experiment on a publicly accessible manufacturing dataset. The dataset is not new; record dataset publication/version separately from the new paper. Candidate paper record only. No raw data were downloaded or redistributed in this update, so no checksum is claimed. No core index edit or formal P/D ID is made here.
