# Candidate audit — reducer-part recognition and robotic grasping

**Audit date:** 2026-12-25 14:19 Asia/Shanghai  
**Status:** Candidate only; no P/D identifier; not added to the core index.

## Paper and release identity
- Cao, Jiahua; Wu, Fuzhong; Ye, Xuanmiao; Chang, Hui.
- “Intelligent recognition and grasping method for reducer components in robotic assembly.”
- PLOS ONE 21(12), e0363830.
- DOI: 10.1371/journal.pone.0363830.
- Received 2026-07-31; accepted 2026-11-11; published 2026-12-03. Do not substitute issue month for first-publication date.
- Data DOI stated by the paper: 10.5281/zenodo.24032239.

## Dataset and experimental units
- 600 original PNG images; ten reducer-part categories; 5,976 annotated object instances.
- Captured over seven days, three illumination levels and three arrangement modes (random occlusion, position, orientation).
- Original-image split: 240 train / 240 validation / 120 test, stratified over the nine illumination-arrangement combinations, fixed seed 0.
- Training-only augmentation expands train images from 240 to 1,440; validation/test remain original.
- S1 includes split manifests, YOLO annotations, augmentation provenance, conversion records, duplicate/near-duplicate screening and reproducibility records. S3 contains the 600 original images. S4 has epoch logs/configurations; S5 contains source/config/training scripts.
- Paper states 115,200 cross-split image pairs were checked; no exact or defined near-duplicate pairs found. However, split unit is image, not physical part: the same one specimen per category appears in multiple splits. The authors explicitly acknowledge residual correlation across subsets. Therefore the test estimates performance on new images/arrangements of familiar physical specimens, not unseen part instances or production batches.

## AI experiment and results
- SEW-YOLOv8: YOLOv8n with StarNet-S050 backbone, ECA in P3 feature path, WIoUv3 box loss.
- Five random-seed training runs: mAP@0.5 92.18% ± 0.56%; baseline mean 91.14%.
- Held-out image test: 92.6% vs 91.9% mAP@0.5 (seed-0 best checkpoints).
- Parameters 3.01M → 2.22M; compute 8.2 → 6.5 GFLOPs; inference 99.05 → 107.48 FPS on RTX 5060 Laptop GPU.
- Physical system: Mitsubishi MELFA RV-4FRL; 200 grasp trials, ten physical specimens (one per class), two models × two gripper pre-opening settings × five rounds. SEW-YOLOv8 94/100 vs YOLOv8n 84/100. Paired exact McNemar p=0.0625; the observed advantage did not reach conventional p<0.05.
- Controlled planar workbench, fixed camera, predefined grasp height and part orientation. This is not general 6D pose estimation or arbitrary clutter/stacking validation.

## Reproducibility, access, licence
- Public data access is stated by PLOS and Zenodo DOI 10.5281/zenodo.24032239.
- The paper is CC BY 4.0. This is not, by itself, proof that the separately hosted dataset is licensed CC BY 4.0.
- Zenodo landing record did not resolve in this audit environment; exact dataset licence, version, archive sizes and file checksums remain unverified. Do not mirror or redistribute until the record's licence and third-party rights are confirmed.
- Supporting files and source code are supplied by PLOS; reproducibility assets are unusually complete for a small robotics paper.
- No original data downloaded, extracted, cleaned or checksummed in this run.

## Decision
High-value candidate for AI × robotics / AI × mechanical assembly, but not eligible for the formal main list until the dataset record's explicit licence and immutable version/file manifest are independently verified. Keep official DOI entry only; no data redistribution.
