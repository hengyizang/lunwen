# P268 — Reducer-component recognition and robot grasping (2026-12-29 06:19 Asia/Shanghai)

## Admission decision
**Admit as a research-paper record (P268); do not create a dataset mirror ID yet.** This is a recent, directly relevant AI × mechatronics / intelligent manufacturing paper with a real robot grasping experiment and a public original-image/supplementary-data route. The Zenodo DOI cited by the paper did not independently resolve in this run, so the data pointer is recorded as author-declared and requires follow-up. No data was downloaded, extracted, cleaned, mirrored, or checksum-verified in this run.

## Bibliographic identity and dates
- Jiahua Cao, Fuzhong Wu, Xuanmiao Ye, Hui Chang, “Intelligent recognition and grasping method for reducer components in robotic assembly.”
- PLOS ONE 21(12), e0363830.
- DOI: 10.1371/journal.pone.0363830.
- First online publication: 2026-12-03 (not merely a future issue date); received 2026-07-31, accepted 2026-11-11.
- Article license: Creative Commons Attribution (CC BY; cite original authors and source).
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13833112/

## Actual AI experiment
- Detector: SEW-YOLOv8, with YOLOv8n backbone reconstructed using StarNet, ECA inserted at P3, and WIoUv3 box-regression loss.
- Baseline: YOLOv8n.
- Parameters: 3.01M → 2.22M (−26.2%); compute 8.2 → 6.5 GFLOPs (−20.7%); inference 99.05 → 107.48 FPS.
- Five training runs with different random seeds: mean mAP@0.5 92.18% ± 0.56%.
- Final independent test: mAP@0.5 92.6%; the selected seed-0 checkpoint is evaluated on 120 original test images.
- Integrated two-stage visual localization + robot grasping: 200 physical grasp trials; success 84.0% baseline versus 94.0% proposed. Missed-detection failures 12 → 4; coarse-localization misclassification failures 4 → 2.
- Do not conflate the image-level test set with the 200 physical grasp trials; they are different evaluation units.

## Data and split audit
- Original dataset: 600 PNG images, 10 reducer-part categories, collected over seven days.
- Nine condition combinations: three illumination levels × three object arrangements (random occlusion, position, orientation).
- Split unit: individual original image, stratified across the nine conditions, fixed random seed 0; 4:4:2 = 240 train / 240 validation / 120 test.
- Train-only augmentation: five operations; training expands 240 → 1,440. Validation and test remain original images.
- 5,976 annotated object instances across the 600 original images.
- Authors report exact SHA-256 duplicate screening and dHash + spatial-layout near-duplicate screening across 115,200 cross-split pairs, with no candidates under their stated thresholds.
- Important residual leakage/generalization risk: split is image-level, not physical-part-instance-level. The same physical reducer parts and the same workbench/camera platform appear across splits. Thus this measures robustness across sampled views/conditions, not unseen physical part instances, new camera systems, or new factories.
- Official source says processed S1 (manifests, YOLO annotations, reproducibility records) and original S3 are available via Zenodo DOI https://doi.org/10.5281/zenodo.24032239. That DOI did not resolve independently through this run's web open. The PLOS/PMC article exposes S1–S5 supplementary links, including S3 original images and S5 code/config. Direct archive download was attempted but failed in this run; no size, file hash, or extracted-file count is claimed.
- License: article is CC BY. Treat the supplementary material as available under the article's stated open-access terms unless a file-specific notice says otherwise; do not assume the unresolved Zenodo record has a separate explicit license.

## Reproducibility
- S1: split manifests, YOLO annotations, augmentation provenance, duplicate/near-duplicate screening, model comparisons and seed results.
- S2: offline augmentation script.
- S3: 600 original images.
- S4: epoch-wise training logs and configurations.
- S5: SEW-YOLOv8 source, network configuration, training scripts, dependencies and README.
- This is materially more reproducible than a paper that only supplies a model score, although exact hardware/runtime parity and full physical robot controller configuration should still be checked before claiming exact reproduction.

## Related candidate screened, not admitted
**SAGE-LabBench**, arXiv:2612.01851 v1, first submitted 2026-12-01. It reports 10 real-robot laboratory tasks, Flexiv Rizon 4 + Franka Research 3, 2,000 demonstrations / 53.67 h, and policy experiments: InternVLA-A1.5 67.8%, π0.5 67.5% overall; best long-horizon average SR 56.3%, evaluated WAM 18.1%. However, the paper's 2,000 demonstrations are all used for training and the accessible paper/project material checked in this run did not establish a downloadable original dataset, immutable data version, or explicit data license. Keep as candidate, not main-list entry until data access and terms are verified. arXiv DOI: 10.48550/arXiv.2612.01851 (archive DOI, registration status pending).
Source: https://arxiv.org/abs/2612.01851

## Date correction / false-new guard
Liaohe-CobotMagic-PnP is not a newly first-published December 2026 paper. The canonical arXiv record 2509.23111 shows first submission 2025-09-27. A secondary index surfaced a misleading 2026-12-03 publication date; do not use that aggregator date as the paper's first-publication date. The ModelScope dataset remains worth auditing separately, but no new increment is admitted from that false date alone.
Canonical source: https://arxiv.org/abs/2509.23111

## Data handling
No files were redistributed. No original data bytes were obtained, so no SHA-256 can be reported. The official source routes are preserved below for a later download/verification pass.
