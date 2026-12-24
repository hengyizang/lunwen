# Research update — AMVOS and WAAM porosity (2026-12-24 18:19 Asia/Shanghai)

## 1. AMVOS: cross-domain additive-manufacturing video object segmentation

**Status: high-priority research/data candidate; do not redistribute files until Dataverse dataset-level terms are verified.**

- Data paper: Calvin Wetzel et al., *Cross domain additive manufacturing video object segmentation dataset*, Data in Brief 69 (2026) 113249.
- First online: 2026-09-08. DOI: https://doi.org/10.1016/j.dib.2026.113249
- Dataset DOI: https://doi.org/10.7910/DVN/5GSQTS (Harvard Dataverse).
- Institutional dataset record: https://impact.ornl.gov/en/datasets/amvos-additive-manufacturing-video-object-segmentation-dataset/
- Article full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13594939/
- Dataset contains 90 labeled video segments × 10 contiguous frames = 900 annotated frames. Five data domains across four process families: LHW-DED, TIG-WAAM, PAW, visible-light polymer extrusion, and IR polymer extrusion. Labels: Feed Wire/Melt Pool or Nozzle/Material.
- Image resolutions/FPS: LHW-DED 1280×1020/30; TIG 800×600/25; PAW 800×600/25; visPolymer 640×480/1; irPolymer 160×120/9.
- Formats: raw JPEG frames and palettized PNG instance masks; DAVIS-like train/test directory layout.
- Collection date: dataset made available 2026-05-15; data article available online 2026-09-08. Keep these dates distinct.
- Companion AI study: Wetzel et al., *Domain-specific adaptation: low-rank adaptation fine-tuning of SAM 2 for manufacturing processes*, Journal of Intelligent Manufacturing (2026), DOI https://doi.org/10.1007/s10845-026-02973-6. ORNL institutional record reports LoRA-adapted SAM 2 improves J&F by up to 45.8 percentage points over baseline, matches/exceeds full fine-tuning globally, and uses at most 400 labeled frames per process; adapter merging preserves baseline inference cost and reduces checkpoint storage 130×.
- Dataset paper states its video segment folders follow the 70/30 train/test split used in the companion study. Avoid splitting individual frames randomly: ten contiguous frames form a segment. Stronger generalization evaluation should hold out complete source videos/builds/process conditions.
- Critical limitation: the paper explicitly states collection is limited to a single build per process. Multiple videos/views do not provide independent build-level replication; train/test split by segment can still share the same build and camera/domain conditions.
- License: the Data in Brief article is CC BY-NC-ND 4.0. **This is not automatically the dataset file license.** The Harvard Dataverse landing/API metadata could not be independently retrieved in this run; verify dataset-level terms and any underlying source restrictions before mirroring or redistributing. Official dataset access: https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/5GSQTS
- Reproducibility: dataset files and split structure are public via Dataverse; companion SAM2-LoRA article has DOI and reported metrics. The accessible institutional abstract does not expose full hyperparameters/complete per-domain metric table in this audit, so retrieve publisher full text/supplement before claiming exact reproduction.

## 2. New WAAM porosity prediction study — not a public dataset

- Xiaoyu Xu et al., *Variable-Wise Visual–Physical Interaction and Context Modeling for Porosity Prediction in Wire Arc Additive Manufacturing*, Sensors 26(23), 7666.
- Published 2026-12-04; DOI https://doi.org/10.3390/s26237666.
- Publisher full text: https://www.mdpi.com/1424-8220/26/23/7666
- Data scale: 51 individual 316L single-track multilayer builds/process conditions; 658 retained layers; 9,536 PRINT images + 3,248 SOLID dwell images = 12,784 images; 15 physical variables. P05–P14 excluded because process images were unavailable. Each build's process-average porosity is measured from 30 microscope fields (three longitudinal sections × ten fields).
- Model: target-centered visual–physical interaction framework, compared in 12 configurations; two whole-layer split protocols and three training seeds = 72 main runs. S1 randomly holds out complete layers within each process; S2 forward-holds later layers within each process.
- Results: S1 simple late fusion process-level RMSE 0.00652 percentage points; S2 target-only interaction model mean RMSE 0.03405 pp. Interaction improvement over its corresponding no-interaction configuration is −0.00399 pp, but paired bootstrap 95% CI [−0.01391, +0.00480] includes zero. Target-only model uses about 80% less peak allocated GPU memory than full-context interaction.
- Important leakage/generalization qualification: all train/validation/test layers belong to the same 51 known builds; each layer/PRINT record within a build shares the same process-average target. This tests within-build interpolation/forward layer prediction, not unseen-build or unseen-parameter generalization. Metallographic target is not spatially registered to individual frames/layers, so local pore predictions are not validated local porosity.
- Data access: original industrial dataset is subject to corporate confidentiality; access only on request and subject to restrictions. No raw images/labels are publicly downloadable. Article is CC BY 4.0, but that license does not override confidential source-data restrictions.
- Reproduction: publisher full text and supplementary Tables S1/S2 are public; raw industrial data unavailable, so independent numerical reproduction is blocked absent author/company permission.

## 3. Additional screened items — excluded from dataset main list

- Ramalho et al., *Physical characterization and detection of process instabilities in WAAM through arc-cycle feature extraction*, Journal of Intelligent Manufacturing, first published 2026-09-04, DOI https://doi.org/10.1007/s10845-026-02967-4. SVM on six physics-informed arc-cycle features; 100 randomized stratified 80:20 splits; thin-wall mean F1 96.1%, MCC 0.93, FPR 2.3%. Transfer to rectangular geometry: 1,976 datapoints, only 11 unstable; accuracy 98.1%, F1 62%, MCC 0.40. Raw data only on reasonable request, so not an open dataset. Article CC BY 4.0.
- Kerber et al., *Traceability-informed adaptation in WAAM*, first published 2026-04-27, DOI https://doi.org/10.1007/s00170-026-18119-0. WIM logs approximately 1 million robot-state rows, 217,849 command rows, 1,239 point-vector rows; 1,555 adaptive points evaluated. Adaptive strategy extends reference build from failure at 15–20 layers to 50–60 layers. Data subsets only on request/institutional approval; not public.
- Chandrasekhar & Barati Farimani, *OpenWAAM*, arXiv:2612.12145v1, first submitted 2026-12-07. Valuable open multiphysics simulation framework, but this is primarily physics/simulation verification rather than an AI/ML model experiment, so exclude from the AI dataset main list. It also reports important failure: defect indicators did not identify two porosity-rejected walls.

## Intake decision
- AMVOS: admit as a **candidate dataset entry** pending verification of Dataverse dataset-level license/terms and full companion-paper details. Do not copy raw images now.
- 2026-12-04 WAAM porosity: admit as a **paper/benchmark methodology record only**, not a downloadable dataset; raw data confidential.
- Ramalho and WIM: paper-only / restricted-data records, no new dataset IDs.
- No files were extracted or redistributed in this update. No SHA-256 is claimed.
