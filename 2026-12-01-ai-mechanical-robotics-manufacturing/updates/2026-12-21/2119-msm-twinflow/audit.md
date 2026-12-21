# Candidate audit: MSM milling dataset + experiment-disjoint HBAF evaluation

Date: 2026-12-21 (Asia/Shanghai)
Status: candidate only; no P/D identifiers assigned.

## Primary research and dataset lineage

**Dataset descriptor:** Eunseob Kim et al., “Multi-sensor and MTConnect dataset of metal cutting anomaly in milling from laboratory and industry settings,” *Scientific Data* 13, 945 (2026-04-24), DOI: [10.1038/s41597-026-07255-7](https://doi.org/10.1038/s41597-026-07255-7). This is the dataset paper's publication date, not the date of all underlying experiments.

**Dataset access:** Kaggle dataset DOI [10.34740/kaggle/ds/8392825](https://doi.org/10.34740/kaggle/ds/8392825). The descriptor reports synchronized audio, accelerometer, current-transformer and MTConnect controller streams from laboratory and industrial CNC milling, expert-reviewed three-level labels, NC programs for laboratory runs, and videos for laboratory experiments. The industrial TMF-VF10 NC code is withheld for production confidentiality. Dataset package size, immutable version and explicit redistribution licence were not established from the publisher record reviewed here; do not mirror or redistribute until the Kaggle record's terms and owner permission are checked.

## Actual AI experiment on the dataset

Assem Shayakhmetova et al., “Bayesian Monitoring of Milling Processes: Experiment-Disjoint Evaluation and Cross-Machine Diagnostics,” *Algorithms* 19(11), 915 (published 2026-10-24), DOI [10.3390/a19110915](https://doi.org/10.3390/a19110915). This is a later research paper using the older MSM dataset, not a new dataset release.

The study evaluates Hierarchical Bayesian Adaptive Fusion (HBAF), combining calibrated TabM and Gaussian Naive Bayes experts, and compares it with simpler fusion/non-hierarchical controls. The paper reports 927 source-machine cutting paths and 1,585 paths from a historically inspected second machine. Nested development used 563 paths from 11 experiments; frozen assessment used 172 internal-test paths plus the second-machine cohort.

Reported HBAF:
- Development: MCC 0.6383; PR-AUC 0.8552; Brier score 0.0773.
- Frozen internal assessment: MCC 0.4587; PR-AUC 0.5820.
- Cross-machine cohort: MCC 0.1040; PR-AUC 0.2809.

The authors explicitly report that equal fusion and a non-hierarchical control outperform HBAF on several measures. The study is valuable primarily as a careful negative/generalization result, not evidence that hierarchical fusion is superior. The second-machine cohort is historically inspected and should not be described as an independent prospective field validation.

## Split, leakage and reproducibility

The unit is a labelled cutting path nested within experiment/machine, not a raw sensor sample. Preserve experiment grouping for development and machine grouping for transfer tests. Randomly splitting overlapping windows or synchronized sensor frames would leak run/tool/material/cutting-condition signatures. The paper's nested development (563 paths/11 experiments), 172 frozen internal paths and second-machine cohort should remain separate in any reproduction.

The paper links supplementary material with extended dataset audit, schema compatibility, feature diagnostics, complete comparator configurations, component/sensitivity analyses, posterior diagnostics, selective-risk statistics and frozen evaluations. The source paper says no new primary experimental data were collected. Dataset package licence and stable version remain unresolved, so this is not yet eligible for formal dataset registration or redistribution.

## Separate screened candidate: HSU TwinFlow

Nemanja Hranisavljevic et al., “HSU TwinFlow: A Living Benchmark for Evaluating Anomaly Detection and Diagnosis Methods in Cyber-Physical Production Systems Using Digital-Twin-Generated Data,” DX 2026 / OASIcs 148, 7:1–7:14, DOI [10.4230/OASIcs.DX.2026.7](https://doi.org/10.4230/OASIcs.DX.2026.7), published 2026-09-28. Paper licence: CC BY 4.0. Dataset DOI [10.5281/zenodo.23516670](https://doi.org/10.5281/zenodo.23516670), Zenodo catalogue rights CC BY 4.0.

It simulates a CPPS with conveyors, industrial robots, AMRs and workstations, hundreds of components and thousands of signals. The paper describes Range Monitoring and a vanilla autoencoder for anomaly detection, plus structural-knowledge-based and case-based fault diagnosis. However, its Table 2 directs readers to the repository for numerical anomaly-detection results, and the paper does not provide enough quantitative results in the article itself to meet this project's strict evidence threshold. The dataset is simulated rather than measured from an operating factory. Keep as a candidate, not a main-list addition in this batch.

## Decision

- No formal P/D IDs: concurrent open PRs already occupy overlapping identifiers and MSM raw-data rights/version remain unresolved.
- No raw files downloaded, extracted, cleaned, mirrored or checksummed.
- This batch records a substantive new evaluation of an existing open dataset and a screened CPPS benchmark, without changing the core index.
