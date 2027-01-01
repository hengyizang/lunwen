# Reducer Parts / SEW-YOLOv8 — candidate audit

Audit date: 2027-01-02 07:19 Asia/Shanghai

## Decision
Candidate-only; do not assign a P/D identifier yet. The paper and its PLOS supporting files provide a real AI experiment, accessible original images, split manifests, training records, and code. However, the exact Zenodo record metadata and dataset-specific licence/version/file checksums were not independently retrieved in this run, and the image-level split does not hold out physical part identities.

## Primary study
Jiahua Cao, Fuzhong Wu, Xuanmiao Ye, Hui Chang, “Intelligent recognition and grasping method for reducer components in robotic assembly,” PLOS ONE 21(12), e0363830. Published online 2026-12-03. DOI: 10.1371/journal.pone.0363830. Article is CC BY 4.0.

## AI task and evidence
SEW-YOLOv8 modifies YOLOv8n with a StarNet backbone, ECA at the P3 feature path, and WIoUv3 box-regression loss. It detects ten reducer-part classes and supplies visual localization to a two-stage robot grasping system.

- Parameters: 3.01M (YOLOv8n) to 2.22M (SEW-YOLOv8).
- Compute: 8.2 to 6.5 GFLOPs.
- Inference: 99.05 to 107.48 FPS under the reported GPU configuration.
- Five random-seed runs: validation mAP@0.5 92.18% ± 0.56% for SEW-YOLOv8.
- Fixed held-out image test: 92.6% vs 91.9% for YOLOv8n.
- Physical grasping: 200 trials total; SEW-YOLOv8 94/100 vs YOLOv8n 84/100. Ten categories, one physical specimen per category, five rounds, two gripper pre-opening settings. This is not 200 independent parts.

## Data and reproducibility
- Original image dataset: 600 PNG images, ten reducer-part classes, nine illumination/arrangement combinations; collected over seven days.
- Annotated instances: 5,976 total (2,393 train / 2,384 validation / 1,199 test).
- S1 supplementary archive: processed dataset, YOLO annotations, fixed split manifests, augmentation provenance, duplicate screening and reproducibility records.
- S3 supplementary archive: 600 original images without offline augmentation.
- S4: epoch-wise training records and configurations.
- S5: source code, network configuration, training scripts, dependencies and README.
- Zenodo DOI cited by the paper: https://doi.org/10.5281/zenodo.24032239.
- The PLOS article is CC BY 4.0. The exact Zenodo record-level licence, immutable version DOI, file byte sizes and provider checksums were not independently confirmed in this run. Do not assume every archive inherits a licence beyond the article's stated terms without checking the deposit metadata.

## Split/leakage assessment
The authors stratified a fixed-seed-0 split at the individual-image level and screened 115,200 cross-split pairs using SHA-256 exact hashes, 64-bit dHash and spatial-layout criteria; they report no exact or threshold-matching near duplicates. Augmentation was applied after splitting.

Important residual limitation: the same ten physical specimens were photographed across the split conditions. Therefore the test set is image-disjoint but not specimen-disjoint. The reported test mAP measures generalization across captured images/lighting/arrangements of the same physical parts, not unseen part instances, suppliers, production batches or factories. The robot experiment also uses one specimen per category, a planar workbench, predefined orientations and fixed grasp height; arbitrary 3D poses and stacked/occluded production-bin picking remain future work.

## Download/processing status
The runtime could not resolve Zenodo during this run. No archive was downloaded, extracted, cleaned, redistributed or hashed locally. No SHA-256 claim is made. Official PLOS/Zenodo links are retained for user retrieval.

## Disposition
High-value robot-assembly candidate with unusually complete supplementary reproducibility materials. Hold formal D registration until the Zenodo metadata/licence/version/checksum are directly verified and, ideally, the source archive can be downloaded and checked. No core index change in this batch.
