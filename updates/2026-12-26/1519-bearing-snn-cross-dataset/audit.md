# Candidate audit — AI-based bearing fault classification across motor datasets

**Audit date:** 2026-12-26 (Asia/Shanghai)  
**Status:** candidate research update; no new raw-dataset identifier assigned.

## Publication identity and dates

- Ramazan Güngüneş, “AI-Based Bearing Fault Classification Using Vibration Sensor Data: Effects of Signal Representations and Decision Thresholds.”
- *Sensors* 26(24), 7947.
- DOI: https://doi.org/10.3390/s26247947
- Publisher first-publication date: **2026-12-16** (received 2026-11-20; revised 2026-12-12; accepted 2026-12-14). Do not substitute issue number/date for first publication.
- Reproducibility archive: Zenodo record https://doi.org/10.5281/zenodo.24396872, v2, published 2026-11-20. The record is public but its files are marked restricted; this is not an anonymously downloadable software bundle.

## Actual AI experiments

The paper studies vibration-based binary bearing-fault classification, not merely a dataset description.

- Primary model: multichannel 16-feature physical-time spiking neural network (SNN); controls include a memoryless SNN, alternative nine-feature representation, Extra Trees, SVM, envelope CNN and conventional indicators.
- Source: 59 vibration recordings from MCC5–THU.
- Main external target: 32 original University of Ottawa Electric Motor Dataset (UOEMD-VAFCVS) recordings (16 healthy, 16 bearing-fault). The target cohort has only two physical motors, one per bearing condition; motor identity and bearing label are therefore confounded.
- Additional fixed-model external checks: UODS-VAFDC, KAIST and NLN-EMP V4. NLN-EMP primary evaluation unit is 26 speed–experiment conditions (9 healthy, 17 bearing-fault), with 805 nested segments only a secondary descriptive unit.

Reported primary results:
- M16 SNN source pooled outer-OOF ROC-AUC 0.9504; UOEMD-VAFCVS ROC-AUC 0.7285.
- Source-derived threshold 0.8766 improves correct Ottawa classifications from 21/32 to 25/32, retaining all 16 bearing-fault detections while reducing healthy alarms from 11 to 7.
- Exploratory Ottawa-selected Extra Trees reaches 31/32 on Ottawa but alarms on all 96 Ottawa non-bearing-fault controls; this is a diagnostic-specificity failure, not evidence of broadly transferable fault diagnosis.
- On NLN-EMP V4, SNNs correctly classify 17/26 conditions; this is much lower than the Ottawa ET headline and illustrates domain/operating-condition sensitivity.

## Validation and leakage assessment

- Source model fitting, preprocessing, calibration and threshold selection are confined to nested stratified group CV: three outer folds (8 train groups / 4 held-out groups) and two inner group folds.
- All recordings and their windows remain within a single partition. Each source recording contributes once to pooled outer OOF predictions.
- External target datasets are evaluated with fixed source models and source-derived rules; no target-side parameter updates.
- NLN-EMP conditions are excluded from fitting, calibration, threshold selection and channel selection. Its 26 speed–experiment conditions, not its 805 nested segments, are the primary evaluation units.
- Residual risks: Ottawa healthy/fault labels are inseparable from two individual motor identities; external cohorts differ in sensors, rigs, speed and channel characteristics. Conditional bootstrap intervals do not include model-refitting uncertainty. The paper explicitly cautions that bearing specificity and cross-machine generalization remain limited.

## Data provenance, versions and rights

The paper identifies these raw-data sources and states CC BY 4.0 for the cited repository releases:
- MCC5–THU v1: https://doi.org/10.17632/6s3dggj9mw.1
- UOEMD-VAFCVS v2: https://doi.org/10.17632/msxs4vj48g.2 (selected Ottawa recordings are byte-equivalent between versions 1 and 2)
- UODS-VAFDC v1: https://doi.org/10.17632/y2px5tg92h.1
- KAIST v6: https://doi.org/10.17632/ztmf3m7h5x.6
- NLN-EMP v4: https://doi.org/10.4121/2b61183e-c14f-4131-829b-cc4822c369d0.v4 (CC0 1.0 as documented by its README)

The new study does **not** create a new raw dataset. Its reproducibility archive at Zenodo v2 is 8.0 MB across all versions (2.0 MB this version) and declares CC BY 4.0, but the file access is restricted at the time of audit. The article states that software, trained models, derived data, supplementary numerical tables and figures are available at https://doi.org/10.5281/zenodo.25087267; that deposit should be checked independently before claiming executable code is publicly downloadable. Raw CSV/MAT signals, window caches, STFT caches and large checkpoints are not redistributed in the IOP audit article.

## Decision

Record as a **new AI-experiment paper on previously existing datasets**, not a new dataset release. Keep the raw dataset entries and versions separate from this paper. Do not assign a new P/D dataset ID or mirror any files in this update. The paper is valuable for its grouped validation, cross-system testing and explicit diagnostic-specificity failure analysis, but should not be represented as a robust cross-machine solution.
