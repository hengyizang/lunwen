# BLDC multimodal fault classification: DUDU-BLDC re-analysis and external-unit validation

**Status:** candidate paper-level experiment; not a new dataset ID or a new dataset release.  
**Audit date:** 2026-12-29 (Asia/Shanghai).

## Bibliographic identity and chronology

Marek Karbowniczyn and Jerzy Baranowski, “Data Fusion and Machine Learning for Diagnosing Electrical and Mechanical Faults in BLDC Motors,” *Machines* 14(6), 680 (2026), DOI: [10.3390/machines14060680](https://doi.org/10.3390/machines14060680). Publisher first-publication date: 2026-06-11. MDPI version notes separately list file updates on 2026-06-16 and 2026-09-04; these are not the first-publication date.

This 2026 paper uses the older DUDU-BLDC v1 dataset, Zenodo DOI [10.5281/zenodo.15522163](https://doi.org/10.5281/zenodo.15522163), published 2025-05-26. Do not conflate it with the separate DUDU-BLDC 1.5 March-2026 campaign audited elsewhere.

## Data and experimental units

The paper segments steady-state current and rotational-speed recordings into 0.8-second windows, producing 184 rows (46 per class): healthy, mechanical imbalance, permanent-magnet/electrical degradation, and mixed faults. The paper describes original acquisition at 50 kHz and derives 26 statistical/spectral features (13 current + 13 speed). Critically, the 184 rows come from only four controlled measurement campaigns; they are not 184 independent motors or fault-injection experiments.

The Zenodo v1 landing record reports a 293.6 MB archive, CC BY 4.0, and describes five CSV tables of derived time/frequency feature vectors (including a merged labelled table). The landing-page description does not establish that original 50-kHz waveform files are included. Do not call this raw waveform access unless the archive contents are independently inspected. The dataset is an older resource; the 2026 paper is the new research experiment.

## Models and reported evaluation

The proposed homogeneous stacking model uses three Random Forest base learners (shallow, dense, standard) and Logistic Regression as the meta-classifier. The publisher paper also compares Logistic Regression, SVM, Random Forest and XGBoost, each on raw fused features and PCA-reduced features. Feature selection is fitted within each training fold.

- Best reported accuracy: 97.30% (SD 0.017), with raw rotational features and raw fused features.
- Raw fused features after PCA: 89.19% in the publisher table; the paper also reports 91.89% for a separate PCA configuration/summary. Preserve table-specific metric definitions rather than treating these values as interchangeable.
- Ten random split seeds are described for stability; the main comparative protocol reports five stratified folds.
- The 15-feature selection retains the reported 97.3% within-benchmark accuracy.
- The article is open access under its publisher article licence; this does not extend to any third-party material beyond its own terms.

## External validation — the critical qualification

The authors evaluated five additional BLDC motors (two healthy and three with permanent-magnet damage), each measured in baseline and with an added zipcord mechanical imbalance. This yields ten unit-condition cases. The classifier was applied without retraining:

| External condition | Cases | Correct final predictions |
|---|---:|---:|
| Healthy | 2 | 1 |
| Healthy + imbalance | 2 | 2 |
| PM fault | 3 | 1 |
| PM fault + imbalance | 3 | 0 |
| **Total** | **10** | **4** |

Thus, the strong 97.3% benchmark-window result does not transfer cleanly to unseen motors, especially for electrical and mixed faults. The paper reports 20-kHz external acquisition and a 10-kHz downsampling check in which all ten unit-level decisions remained unchanged. It explicitly states this is not full harmonization with the 50-kHz benchmark acquisition. The accelerometer was recorded externally but not used by the classifier.

## Leakage, validity and reproducibility assessment

The publisher's review report explicitly raised the risk that window segmentation from a small number of physical campaigns could leak motor- or campaign-specific signatures. The authors revised the paper to acknowledge that the 184 windows do not represent 184 independent physical experiments and that the headline scores are within-benchmark discrimination, not broad cross-unit generalization. The additional five-motor check is valuable but small (ten condition cases) and weak for PM/mixed faults.

The article provides methods and a Zenodo dataset pointer. The cited DUDU-BLDC v1 archive is CC BY 4.0 and is 293.6 MB; it is a feature-table-oriented public record, not proven raw-waveform coverage. No new raw data were downloaded, extracted, mirrored or checksummed in this audit.

## Decision

Retain as a distinct **paper-level experiment** linked to the already audited DUDU-BLDC dataset. Do not create a duplicate dataset ID or claim a new dataset release. Do not promote the 97.3% headline without the four-campaign limitation and the 4/10 external validation result shown alongside it.