# 2026-12-13 00:19 Shanghai — motor vibration and CNC milling audit

## Executive decision

No new formal P/D master-list entry is admitted in this batch. Two papers contain genuine AI experiments, but the primary-data access gate is not met; one open dataset candidate has no paper-level benchmark result yet.

## Candidate A — synchronized induction-motor vibration dataset

**Paper:** Tuan M. Le et al., “Synchronized Vibration Data Collection for Fault Diagnosis of Induction Motors under Varying Rotating Speeds and Loading Conditions,” *Scientific Data* (2026), DOI [10.1038/s41597-026-08143-w](https://doi.org/10.1038/s41597-026-08143-w). First online publication: 2026-09-14 (received 2026-03-23; accepted 2026-08-12).

**Reported raw resource:** 60 CSV files, 1.72 GB total; six synchronous vibration channels from two triaxial ADXL355 accelerometers; 4 kHz sampling; five drive frequencies (10–50 Hz), two load conditions (5 kg / no-load), six physical fault conditions. The abstract reports 12 fault classes in the ML evaluation.

**AI evidence:** Random Forest 99.79%, XGBoost 96.73%, MLP 92.96% accuracy. These are author-reported benchmark figures; the abstract does not establish a cross-speed held-out protocol or independent-motor holdout.

**Access/licence gate:** This audit did not establish a stable direct download record with version identifier, file manifest and explicit dataset licence. The article itself is open access, but that does not by itself prove that the underlying 1.72 GB dataset may be redistributed. Keep as a high-priority candidate, not a formal downloadable dataset entry.

**Leakage/generalization questions:** Verify whether windows from the same physical recording or same motor/fault instance occur in both train and test; determine whether test folds hold out entire speed bands, load regimes, fault instantiations, or only random segments. The 99.79% figure must not be interpreted as cross-speed generalization until the split is documented.

Primary evidence: Nature publisher article https://www.nature.com/articles/s41597-026-08143-w

## Candidate B — multi-location CNC milling vibration classification

**Paper:** Muhammed İşci, “Evaluation of multi-location accelerometer sensor configurations for vibration-based classification of CNC milling conditions,” *Scientific Reports* (2026), DOI [10.1038/s41598-026-74456-w](https://doi.org/10.1038/s41598-026-74456-w). First online publication: 2026-10-06; received 2026-07-29; accepted 2026-09-29.

**Experiment and data scale:** 16 physical machining runs (two aluminium materials × eight conditions), 39,949 raw rows and 288 derived windows per sensor configuration. Five channels from two machine-bed accelerometers and one triaxial tool-holder accelerometer. The 288 windows are not independent experiments.

**AI evidence:** SVM achieved 0.9062 accuracy for depth-of-cut classification using all five channels; an equal-channel cross-location two-channel ablation reached 0.9306. Feed-rate best accuracy 0.8403 (F1 0.8401); material classification best accuracy 0.6181. RF, Extra Trees, SVM, 1D-CNN, GRU and CNN-GRU were compared.

**Split audit:** Four-fold experiment-ID grouped CV; each fold tests four whole runs. This prevents overlapping windows from the same run crossing train/test. The held-out combinations are interpolation within the tested factorial parameter levels, not extrapolation beyond the tested range. Authors explicitly acknowledge only one physical run per material-condition combination and call for independent repeated trials.

**Access/licence gate:** Crucial correction: the article's Data Availability statement says the data are available from the corresponding author upon reasonable request; code is also available on request. The article is CC BY 4.0, but the raw dataset is not presently a public downloadable release. Therefore do not admit it as an open dataset or redistribute any data.

Primary evidence: publisher full text/PDF https://www.nature.com/articles/s41598-026-74456-w_reference.pdf

## Candidate C — metal additive process–property harmonized dataset

**Dataset:** Fangxing Lin, “Curated Process–Property Dataset for AI-Enabled Minimal Viable Testing in Metal Additive Manufacturing,” Mendeley Data V1, published 2026-09-03, DOI [10.17632/p724gncswg.1](https://doi.org/10.17632/p724gncswg.1), CC BY 4.0.

**Contents:** Harmonized literature/public-dataset records linking material, process, build orientation, porosity, surface/post-processing attributes and mechanical outcomes (UTS, yield strength, elongation, modulus, fatigue life where reported). Provenance is retained; LLM-assisted extraction/auditing is described.

**AI experiment gate:** The dataset page describes intended ML use (prediction, feature importance, sensitivity, uncertainty and minimal testing), but does not itself document a specific evaluated model, benchmark split or quantitative held-out performance. It is a useful open resource, not a qualifying master-list paper+dataset pair yet. Also audit source-level reuse terms and correlated records before any train/test split: multiple rows may originate from the same source paper, build, alloy/process combination or reused public dataset.

Primary evidence: Mendeley Data record https://data.mendeley.com/datasets/p724gncswg/1

## Other watch item

A 2026-11-25 arXiv preprint, “LLM-coupled interpretable tool wear monitoring with multi-evidence reasoning in CNC machining” (arXiv:2611.34270 v1), reports PCA-loading feature selection + optimized GRU with 98.38% macro-F1 on PHM2010, LLM-generated maintenance reports, engineer assessment and cross-dataset testing on NASA milling data. This is a paper-level experimental lead, not a new dataset: PHM2010 and NASA milling are older resources. Before admission, inspect the full methods for exact PHM2010 split, tool/run-level grouping, leakage controls, LLM identity/prompting, engineer sample size and NASA transfer protocol. arXiv: https://arxiv.org/abs/2611.34270

## Batch disposition

- Formal new dataset entries: 0.
- Formal new paper entries: 0.
- Raw data extracted/repackaged: none; no primary raw package passed the access + licence verification gate.
- SHA-256 generated: none.
- Existing index intentionally unchanged.
- This audit is a candidate-screening and access-status correction only.
