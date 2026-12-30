# Reducer-part recognition and robotic grasping — candidate audit

**Audit date:** 2026-12-30 (Asia/Shanghai)  
**Status:** Candidate only; do not assign a formal D/P identifier or add to the core index until the data record and redistribution terms are independently verified.

## Publication identity

- Cao, Jiahua; Wu, Fuzhong; Ye, Xuanmiao; Chang, Hui.
- “Intelligent recognition and grasping method for reducer components in robotic assembly.”
- PLOS ONE 21(12), e0363830.
- Published online: 2026-12-03 (not the received or accepted date).
- DOI: https://doi.org/10.1371/journal.pone.0363830
- Received 2026-07-31; accepted 2026-11-11; published 2026-12-03.

## Dataset and units

The paper describes 600 original PNG images covering 10 reducer-part categories and nine illumination/arrangement combinations. It reports 5,976 valid annotated object instances (2,393 train, 2,384 validation, 1,199 test). The original-image split is 240/240/120; offline augmentation is applied only after splitting and expands training images to 1,440, leaving validation/test at 240/120.

The paper's data availability statement points to Zenodo DOI https://doi.org/10.5281/zenodo.24032239. S1 is described as processed data, fixed split manifests, YOLO annotations and reproducibility records; S3 contains the 600 original images; S2 is the augmentation script; S4 contains training records/configurations; S5 contains source code/configuration.

**Access caveat:** the DOI resolver could not be opened in this audit and an independently verifiable Zenodo record page/file manifest was not obtained. The paper states the files are public, but direct download, version, file sizes, record metadata and dataset-level license remain unverified. Do not mirror or redistribute until confirmed.

## AI experiments

- Proposed SEW-YOLOv8: YOLOv8n backbone replaced with StarNet; ECA attention at P3; WIoUv3 box regression loss.
- Baseline YOLOv8n: 3.01M parameters, 8.2 GFLOPs, 99.05 FPS.
- Proposed model: 2.22M parameters, 6.5 GFLOPs, 107.48 FPS.
- Five random-seed training runs: mean mAP@0.5 92.18% ± 0.56%.
- Independent image test set: mAP@0.5 92.6%.
- Integrated two-stage visual localization and robot grasping: 200 trials; success 84.0% baseline versus 94.0% proposed system.
- Hardware/software reported: Windows 11, i9-14900HX, RTX 5060 Laptop 8 GB, Python 3.10.19, PyTorch 2.0.0+cu118, Ultralytics 8.3.234, CUDA 11.8.

These are object-detection and grasp-trial results, not full assembly-line throughput or long-horizon assembly success.

## Split and leakage assessment

The split unit is the **image**, not the physical reducer part, acquisition session or object instance. The authors report SHA-256 exact-duplicate screening and dHash/layout-based near-duplicate screening across 115,200 cross-split pairs, with no candidates meeting their thresholds. Augmentation occurs only after splitting, which avoids augmented siblings crossing splits.

However, the same set of physical reducer parts may appear in multiple images across splits. The reported duplicate screening does not establish identity-disjoint generalization to unseen physical parts. A stronger replication should group by physical part/specimen and preferably capture session, then report a second grouped holdout.

## Licensing

The article is open access under CC BY. That does **not by itself settle the separate dataset package's license or third-party image rights**. The Zenodo record's license field and any embedded notices must be checked before redistribution. Until then, preserve official links only.

## Decision

High-value recent application paper with real robot grasp trials and detailed reproducibility supplements. **Not yet a main-list entry** because the exact data repository/version, files and dataset-level license could not be independently verified in this run. Revisit the Zenodo record and confirm the grouped split issue before promotion.
