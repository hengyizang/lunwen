# IMPACT (P216/D230) — ACM publication metadata correction

Date: 2026-12-17 (Asia/Shanghai)

## Material correction
The already indexed IMPACT work is no longer only an arXiv preprint/dataset benchmark record. KIT's institutional publication record identifies the proceedings item as *MM '26: Proceedings of the 34th ACM International Conference on Multimedia*, pp. 17004–17011, DOI **10.1145/3767308.3838649**. KIT states online since 2026-11-09, listed as published 2026-11-10, and separately records the publisher version in the institutional repository on 2026-12-16. The latter is a repository deposit/version event, not the paper's first-public date. The arXiv v1 remains 2026-04-12 (arXiv:2604.10409v1).

## Dataset and release (no new D ID)
The source dataset is the existing D230, not a new dataset. Author release is IMPACT v1.1 (July 2026): 112 trials, 13 participants, 39.5 video hours, one egocentric and four exocentric RGB-D views, plus ego audio, eye tracking, depth and released visual features. The authors report 560 TAS-B annotation files revalidated and 117/560 RGB videos updated in v1.1. The HF author dataset card reports CC BY-NC-SA 4.0 for dataset assets/documentation; benchmark code is separately Apache-2.0; third-party implementations retain upstream terms. Intended use is non-commercial research/education. No data were mirrored in this correction.

## Actual AI experiments (paper v1)
- Temporal segmentation: LTContext, ASQuery, DiffAct, FACT; best S1 TAS-S F1@50 71.52, best TAS-BL F1@50 27.97.
- Cross-view: frozen I3D, VideoMAEv2, MViTv2 with cosine kNN/linear probes; MViTv2 CV-SMC Top-1 54.10 on S1 but global CV-TA R@1 only 1.40, indicating semantic matching does not solve instance-level ego/exo alignment.
- Forecasting: AVT, ScalAnt, Qwen3-VL-8B; long-horizon forecasting also AntGPT/PALM. VLM results are zero-shot and only used on compatible selected tasks.
- State/reasoning: MS-TCN++, VideoMAEv2+Head, Gemini 3.1 Pro.
- 4×A100 40GB; baseline weights/implementations and commands are described in the paper/supplement.

## Split and leakage audit
All views/modalities from one execution are assigned together at trial level. S1 is label-balanced IID; S2 holds out participants; S3 holds out grinder configuration; S4 trains exocentric and evaluates egocentric. Retrieval candidates are restricted to the test split; forecasting examples are generated after splitting. This explicitly controls cross-view and observation-target leakage. Caveats: S3 has only 20 Model-B trials; controlled lab lighting/workstation and 13 participants limit external validity. Dataset is human assembly understanding, not direct autonomous robot-control validation.

## Scope
Only correct the existing P216 bibliographic metadata and append this dated audit. Keep D230 unchanged; no new P/D ID. No binary data download, extraction, cleaning, local checksum or redistribution was performed.
