# Welding Robot Behavior Generation Dataset — candidate audit

Audit date: 2026-12-30 (Asia/Shanghai)
Status: candidate only; no P/D identifier.

## Primary record
AI-Hub dataset 71939, “Welding Robot Behavior Generation Data”:
https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&dataSetSn=71939&topMenu=100

Official portal metadata:
- Construction year: 2025.
- Version 1.0 beta opened 2026-06-10; final v1.1 opened 2026-06-30.
- Portal update month: 2026-06.
- Reported package volume: 44.59 GB.
- Official portal says only Korean nationals may apply/download.
- Data includes robot motion/control information, 3D CAD, RGB-D and point-cloud data.
- Official metadata describes 1,501 workpiece sets; RGB and depth each 13,509 images; 1,501 point-cloud records; 1,501 2D weld-region labels and 1,501 3D segmentation labels.
- Example source archives include TS_Butt_PP (2.68 GB), TS_Butt_PR (846.96 MB), TS_Butt_PS (751.14 MB), TS_Butt_RR (1.10 GB), TS_Butt_RS (774.05 MB), TS_Butt_SS (624.78 MB).

## AI evidence and interpretation
The official AI-Hub page exposes an “AI models and code” section and model documentation/downloads. Its model summary reports a Mistral 7B-based URDF/CAD mesh structure recognition task with QA accuracy 76.95% against a 70% target, and a CoT robot-sequence consistency task with F1 99.24 against an 80 target. These are portal-described model metrics; they must not be described as physical welding success rates or autonomous robot task completion. The dataset page also describes intended uses including weld-region recognition, process monitoring, defect diagnosis and sim-to-real research. A paper-level, independent held-out physical welding benchmark was not established in this audit.

## Access, licence and reproducibility limits
- The official AI-Hub page states “only Korean nationals may apply for data.”
- A third-party metadata aggregator lists CC0, but this was not verified as a dataset-specific licence on the primary AI-Hub record. Do not rely on the aggregator to authorize redistribution.
- No raw data were downloaded. No extraction, cleaning, checksum, or mirror is claimed.
- The public page exposes version history (v1.0 beta and v1.1 final) and file names/sizes, but a complete immutable manifest with hashes and a full train/validation/test split manifest were not verified.
- Because access is nationality-restricted and redistribution rights are unresolved, this is not eligible for a mirrored data subset or the formal main list at present.

## Decision
Retain as a candidate-only audit. No core-index change and no P/D identifier. Revisit only if the official access terms, licence, and reproducible evaluation/split details can be verified.
