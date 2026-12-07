# ISP-AD methodological audit correction — 2026-12-07

## Finding

A focused reread of the publisher's Version of Record identifies a stronger and more specific test-set contamination issue than the existing D155 note stated.

The paper's supervised binary classifier section explicitly says: “validation was performed on the available test set” and that image- and pixel-level thresholds were determined using optimal F1 scores. This means the reported supervised test metrics are not based on an untouched final test set: model selection/early stopping and threshold selection have access to the nominal test data. This does **not** invalidate the dataset itself, and should not be generalized to every unsupervised benchmark result in the paper. It specifically weakens the independence of the supervised classifier's reported test performance.

Publisher evidence:
- https://link.springer.com/article/10.1007/s10845-025-02778-z
- Relevant article text: training settings, around lines 288–296 in the publisher-rendered full text; the critical statement is in the paragraph describing mixed-precision training, model selection and thresholds.
- Additional limitations: single product design, no ground-truth masks for real defective training samples, and test patch overlap/possible repeated defect appearances are discussed in the article.

## Dataset identity and scope

- Dataset: ISP-AD, Industrial Screen Printing Anomaly Detection Dataset.
- Dataset version: v1.0, version DOI https://doi.org/10.5281/zenodo.14911043; concept DOI https://doi.org/10.5281/zenodo.14911042.
- Dataset first release: 2025-03-10 (old dataset); article Version of Record online: 2026-01-31. These dates must remain separate.
- Dataset size: 559,049 image patches = 312,674 fault-free + 246,375 defective; defective patches include 245,664 synthetic and 711 real.
- Three optical modalities; real-world industrial screen-printing process, single product design.
- Dataset license: CC BY-NC-SA 4.0. Do not mirror data into this repository.
- Article DOI: 10.1007/s10845-025-02778-z.

## AI experiments verified

- Unsupervised anomaly detection: EfficientAD, U-Flow, GLASS and DDAD; image- and pixel-level metrics.
- Supervised mixed training: ImageNet-pretrained ResNet-18 selected for accuracy/efficiency; ResNet, EfficientNet and ConvNeXt ablations.
- Few-shot finding: mixed training with 10 real defective patches achieved MCC 0.96 for ConvNeXt-Tiny in the reported LSM-1 setting; full-data MCC around 0.98 for selected configurations.
- Challenging modality: ASM image-level AUROC reached only 85.5% for the reported unsupervised comparison; pixel-level PRO around 4.0–4.5%.

## Interpretation and leakage risks

1. Do not treat the supervised test metrics as clean held-out estimates because the paper explicitly uses the available test set for validation/model selection and optimal-F1 threshold determination.
2. The 559,049 count is image patches, not independent manufactured parts or print jobs.
3. Defect patches are highly imbalanced and mostly synthetic (245,664/246,375); only 711 are real.
4. The article notes test stride-160 patch extraction, causing overlap between 256×256 patches; near-duplicate spatial content may occur.
5. The dataset represents one industrial product design and a constrained defect/process domain; do not claim broad cross-factory or cross-product generalization.
6. The paper reports that real-defect training masks are not supplied, so weak labels do not support full pixel-supervised learning on those samples.

## Recommended use

Use ISP-AD for research on industrial patterned-surface anomaly detection, synthetic-to-real defect adaptation, weakly labeled real-defect injection, and modality-specific robustness. For new work, create a new validation split from training data only, freeze thresholds before touching the final test set, and group splits by original acquisition/source image and production unit before patch extraction. Report real and synthetic defects separately.

## Correction status

D155/P149 already existed; no new dataset or paper ID is created. This batch adds the explicit test-set validation/threshold contamination evidence and refines the existing split-risk note. No raw data or derived subset is copied because the dataset is CC BY-NC-SA 4.0 and the current task is a methodological correction.
