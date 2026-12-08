# 2026-12-09 06:29 — 3D-ADAM × RAD follow-up audit

## Executive result
Substantive literature update for existing dataset D140; no new dataset ID. Add paper P235 and link it to D140. 3D-ADAM itself is already in the core inventory (D140), so this is not a duplicate dataset registration.

## Primary sources and chronology
- Dataset/paper original preprint: McHard et al., *3D-ADAM: A Dataset for 3D Anomaly Detection in Additive Manufacturing*, arXiv:2507.07838, first submitted 2025-07-10; v2 is the source used for the detailed benchmark description: https://arxiv.org/abs/2507.07838v2
- Formal venue record: 2026 IEEE ICRA, DOI 10.1109/ICRA57385.2026.11697283; conference 2026-06-01 to 2026-06-05, added to IEEE Xplore 2026-09-30: https://ieeexplore.ieee.org/abstract/document/11697283
- Official raw-data repository: https://huggingface.co/datasets/pmchard/3D-ADAM ; HF DOI 10.57967/hf/5526; snapshot previously fixed in D140.
- New AI-method paper: Zhang, Li, Henderson, Aragon-Camarasa & Long, *Is Task-Specific Training Necessary for Anomaly Detection?*, PMLR 306, pp.156406–156436, ICML 2026 (conference 2026-07-06 to 2026-07-11): https://proceedings.mlr.press/v306/zhang26ck.html
- The method preprint first appeared 2026-01-30 as arXiv:2601.22763; later version v3 was submitted 2026-06-09. The proceedings paper title differs slightly from the original arXiv title. Do not misstate the June v3 or July conference date as the initial public date.

## Dataset facts
- 14,120 high-resolution RGB+3D scans of 217 physical printed parts; 4 industrial depth sensors.
- 27,346 annotated defect regions across 12 defect classes; 27,346 machine-element annotations across 16 classes.
- Raw source uses CC BY-NC-SA 4.0 (HF dataset card). Non-commercial and share-alike restrictions apply; do not re-upload the complete data to this repository.
- Sensors: Mech-Mind LSR-L, Mech-Mind Nano, Intel RealSense D455, Stereolabs ZED2i. Point clouds are PLY; RGB images are PNG with pixel-aligned XYZ channels.
- Defect annotations are authored on the Mech-Mind Nano images then homographically propagated and manually checked for other sensors. One expert annotated the base Nano set with HAL Robotics expert feedback; this is a potential annotation-source dependence.

## Original dataset paper's AI benchmark
Supervised 3D and RGB+3D anomaly detection/localisation; image-level AUROC and pixel-level AUPRO. Four evaluated methods: Transfusion, CPMF, 3DSR, Shape-Guided. The 2025 preprint also reports PatchCore and later RGB/3D baselines in the prepared benchmark context. D140 retains the already audited exact original benchmark figures:
- PatchCore 2D image/pixel AUROC 0.962/0.865
- RGB+3D benchmark 0.976/0.842
- 3D image AUROC: 3DSR 0.485, TransFusion 0.633, GLFM 0.791
These figures are from the dataset paper's benchmark, not the newer RAD paper.

## New AI experiment: RAD
The 2026 ICML/PMLR paper proposes Retrieval-based Anomaly Detection (RAD), a task-specific training-free multi-level feature-memory retrieval method. It stores anomaly-free features and matches test patches against memory. The proceedings landing page explicitly states that RAD was experimentally evaluated on MVTec-AD, VisA, Real-IAD and 3D-ADAM in standard and few-shot settings, and reports state-of-the-art performance across those four benchmarks. The accessible proceedings abstract quantifies MVTec-AD Pixel AUROC (96.7% with one normal image; 98.5% full-data), but does not expose the 3D-ADAM-specific numeric table. Therefore no 3D-ADAM numeric score is invented here. The full paper/PDF should be inspected before recording exact RAD metrics for this dataset.
- Official proceedings: https://proceedings.mlr.press/v306/zhang26ck.html
- Preprint: https://arxiv.org/abs/2601.22763

## Split, leakage and reproducibility audit
Original 3D-ADAM paper: all defect-free scans form the anomaly-free training set; defective scans are split 60:40 between test and validation. Authors state the partition is by physical part instance to prevent multi-view leakage. However, the HF prepared tree does not make the full defect-part validation/test manifest transparent enough to reconstruct this split independently; request or recover the exact part-instance manifest before claiming a bit-for-bit reproduction. The four sensor views of the same part must remain grouped. Do not randomly split images, point clouds, or per-view scans.
RAD is a separate later evaluation. The proceedings landing page confirms standard and few-shot settings but does not specify the exact 3D-ADAM subset/split or provide a dataset-specific score in its abstract. Treat the exact RAD/3D-ADAM protocol as pending full-PDF/supplement inspection.

## Redistribution decision
No raw data was downloaded or re-uploaded in this run. The source is 669 GB and CC BY-NC-SA 4.0; preserve the official HF link and license. Existing D140 representative material remains subject to its previously documented provenance and licence audit.

## Files changed
- papers/papers.csv: add P235.
- datasets.csv: link D140 to P235 and add RAD to the model/evaluation evidence fields.
- README.md: add this substantive literature update at the top.
No data file mirrored. No raw-data checksum was recomputed in this run.
