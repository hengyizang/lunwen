# Batch-distillation experimental anomaly dataset v1.1.2 audit

Candidate for AI × smart manufacturing/process engineering. The dataset is a real laboratory batch-distillation process release with 119 whole experiments and more than one million time steps. The current v1.1.2 record was published on 2026-07-24 and fixes simulation modality 13. The complete record is 95.2 GB and CC BY 4.0.

The Scientific Data paper first appeared on 2026-03-31 (DOI `10.1038/s41597-026-07124-3`) and evaluated contemporary forecasting-, reconstruction-, generative- and hybrid time-series anomaly detectors through TimeSeAD. Models used 1,000 normal points from each of operating points 001–003 for training, tested on anomalous runs, and were compared with AUPRC. The paper reports much poorer results than on synthetic Tennessee Eastman Process data.

Important evaluation limitation: the paper says hyperparameters were optimized for AUPRC with five-fold cross-validation for 24 hours per method, but does not identify a separate validation experiment set before evaluating all anomalous experiments. This is an unclear/high model-selection risk, not proof of direct leakage. The paper itself recommends experiment-level rather than time-point splits.

This folder retains six legal, small official components totaling about 2.64 MB: complete anomaly labels/metadata, ambient conditions, plant information, operation logs, simulation configuration, the 119-row modality matrix and root metadata. The five ZIP MD5 values match Zenodo. The 95.2 GB full release remains at the official record.

The current label archive contains 38 `train_normal` and 81 `test_anormal` experiments (695,006 label rows), whereas the March paper's Table 7 reports 40 normal and 79 anomalous experiments for its v1.0.1 snapshot. This is a version delta, so the paper result must not be represented as a direct evaluation of v1.1.2. There are 137,311 blank label cells in the current archive; blank must not be silently converted to normal. Twenty-six operating points occur in both filename-defined train and test groups, so confidence intervals should treat whole runs and operating points as clustered units.

Run `python audit.py` to regenerate the experiment audit and summary.

Primary sources:

- https://zenodo.org/records/21535243
- https://doi.org/10.1038/s41597-026-07124-3
- https://pmc.ncbi.nlm.nih.gov/articles/PMC13044305/

