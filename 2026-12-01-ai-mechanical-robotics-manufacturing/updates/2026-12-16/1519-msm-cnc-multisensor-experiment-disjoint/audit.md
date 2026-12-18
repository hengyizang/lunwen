# MSM CNC milling dataset and AI experiment audit

Date: 2026-12-16 15:19 Asia/Shanghai

## Decision
Qualify as a dataset + linked applied-AI experiment record. Keep the dataset descriptor and the later AI evaluation as separate publication events. This is not a claim that the data descriptor itself trained an AI model.

## Dataset publication
- Eunseob Kim et al., “Multi-sensor and MTConnect dataset of metal cutting anomaly in milling from laboratory and industry settings”, Scientific Data.
- First online: 2026-04-24; DOI: https://doi.org/10.1038/s41597-026-07255-7.
- Dataset DOI: https://doi.org/10.34740/kaggle/ds/8392825 (Kaggle).
- Licence explicitly stated by the data descriptor: CC BY 4.0.
- Signals: sound, accelerometers, current transformers, MTConnect controller records; synchronized time axes; laboratory and industrial production settings; expert three-level labels (normal, anomalous intervention, defective tool).
- Industrial NC program is withheld for production confidentiality. Files include acc.csv, sound WAVs, mtc.csv, ct.csv as available per machine configuration, label.csv and lab NC/video context.
- Exact full dataset byte size and immutable dataset revision were not independently confirmed in this run.

## AI experiment (separate later paper)
- Assem Shayakhmetova et al., “Bayesian Monitoring of Milling Processes: Experiment-Disjoint Evaluation and Cross-Machine Diagnostics”, Algorithms 2026, 19(11), 915.
- Publisher date: 2026-10-24; DOI https://doi.org/10.3390/a19110915; article CC BY.
- Uses MTConnect records, labels, XML descriptors and process context, not all raw high-frequency modalities.
- Observation unit is annotated cutting path, not individual temporal rows. Development: 563 paths from 11 experiments; frozen internal test: 172 paths; second-machine cohort: 1,585 paths.
- HBAF (calibrated TabM + Gaussian Naive Bayes) development MCC .6383, PR-AUC .8552, Brier .0773; frozen internal MCC .4587, PR-AUC .5820; cross-machine MCC .1040, PR-AUC .2809. CatBoost cross-machine PR-AUC .9188.
- The second-machine pool had been historically inspected; authors explicitly state it is not independent confirmation. Cross-machine transfer is weak. HBAF does not establish general superiority over simpler fusion / standalone comparators.
- Experiment-disjoint and path-level partitioning reduce leakage compared with random temporal-row splitting. Small number of development experiments (11) and only five positive-containing experiments limit inference.

## Reproducibility and risk
- Re-run from raw Kaggle data with exact experiment/path groups; freeze machine/experiment splits before feature engineering and threshold selection.
- Report raw-signal modality availability separately: the later model uses MTConnect/context rather than the entire synchronized sensor corpus.
- Add a genuinely untouched machine/site cohort before claiming cross-machine generalization.
- Dataset descriptor states no custom code was used for acquisition/processing; the later paper links supplementary materials and source code. Verify current supplement files before reproducing exact pipeline.

## Data handling
No files were downloaded, extracted, cleaned, mirrored or re-distributed. No local SHA-256 was computed. Official Kaggle source retained. No claim of local data verification.
