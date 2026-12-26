# Candidate audit — reducer-component recognition and robotic grasping
Date: 2026-12-27 (Asia/Shanghai)
Status: candidate only; no P/D identifier assigned.

## Primary study
Cao, J.; Wu, F.; Ye, X.; Chang, H. “Intelligent recognition and grasping method for reducer components in robotic assembly.” PLOS ONE 21(12), e0363830. Published 2026-12-03. DOI: 10.1371/journal.pone.0363830.
Publisher full text: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0363830
PMC full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13833112/

## Dataset and release
The paper reports 600 original images covering 10 reducer-part categories under 9 illumination/arrangement combinations. It annotates 5,976 object instances. Fixed image split: train 240, validation 240, test 120; offline augmentation occurs only after splitting and expands training to 1,440 images (total post-augmentation 1,800 images). The original unaugmented 600-image archive is supplementary S3; S1 contains processed images, YOLO annotations, split manifests and reproducibility records. Zenodo DOI: 10.5281/zenodo.24032239.
The PLOS article is CC BY 4.0. **Do not infer the Zenodo dataset's licence from the article licence**: the Zenodo landing page was inaccessible to this audit run, so the dataset's own licence, version metadata, archive byte size and file-level checksums remain unverified. No raw files were downloaded, extracted, cleaned or mirrored; no local SHA-256 is claimed.

## AI experiment
SEW-YOLOv8 modifies YOLOv8n using a StarNet backbone, ECA at P3 and WIoUv3. Compared with YOLOv8n: parameters 3.01M -> 2.22M; compute 8.2 -> 6.5 GFLOPs; inference 99.05 -> 107.48 FPS. Five random-seed training runs report mean mAP@0.5 92.18% ± 0.56%; fixed independent image test set mAP@0.5 92.6%.
A two-stage visual localization/grasping system was tested on 100 trials per model: YOLOv8n 84/100 successful, SEW-YOLOv8 94/100. The paper's abstract says 200 trials overall; Table 24 clarifies 100 per model (10 categories × 10 trials), so do not report “94% of 200” as the proposed model's denominator.

## Split/leakage and external-validity audit
The authors report SHA-256 exact-duplicate screening plus 64-bit dHash and spatial-layout near-duplicate screening across 115,200 cross-split image pairs, with no pair meeting their stated near-duplicate thresholds. Augmentation is performed after splitting. This is a useful control, but partitioning is at individual-image level: the same physical parts are photographed under different illumination, placement, orientation and occlusion conditions across splits. Thus the test is not a strict unseen-part, unseen-batch, unseen-camera or unseen-production-site test. The 200 grasping trials are controlled workbench trials with planar placement and predefined camera geometry; authors explicitly leave RGB-D 3D localization and arbitrary orientation/stacking for future work.

## Reproducibility
Paper supplies S1 split manifests, YOLO annotations, augmentation provenance, annotation-conversion records, duplicate-screening report, S2 augmentation script, S4 epoch-wise results/configurations and S5 source/config/training scripts. Dataset archive's own licence and immutable version must be checked directly at Zenodo before redistribution or a formal D identifier is assigned.

## Decision
High-value candidate for AI × robotics / AI × mechatronics because it couples a reproducible detector benchmark to physical grasp trials. Keep candidate-only until the Zenodo dataset licence/version and archive metadata are verified. No P/D identifier and no core-index edit in this batch.
