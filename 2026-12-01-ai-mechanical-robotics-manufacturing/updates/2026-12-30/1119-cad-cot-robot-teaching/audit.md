# Candidate audit — CAD- and Chain-of-Thought-Based Robot-Teaching Dataset

Date checked: 2026-12-30 (Asia/Shanghai)
Status: candidate only; no P/D identifier assigned; no core-index edit.

## Primary research record
Junjae Lee, Jinwoo Kim, Jinhyun Kim, “A CAD- and Chain-of-Thought-Based Robot-Teaching Dataset for Structured Manufacturing Task Representation and Verification,” IEEE Access 14 (2026), 152810–152828. DOI: https://doi.org/10.1109/ACCESS.2026.3739263.
Publisher/institutional record: https://pure.seoultech.ac.kr/en/publications/a-cad-and-chain-of-thought-based-robot-teaching-dataset-for-struc/
The available record confirms publication in 2026 but the exact first-online date was not independently established in this audit. Do not infer it from issue pagination.

## Dataset identity and access
AI Hub dataset 71937, “제조 공정 자동화 구현 로봇 티칭 데이터” (robot-teaching data for manufacturing-process automation), led by Univa Co., Ltd.
Official portal: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71937
Metadata mirror: https://data.edmgr.kr/dataView.do?id=aihub_71937
The metadata mirror reports free access and CC0. Treat that as a metadata-level license indication; confirm the exact official package terms and access eligibility on AI Hub before redistributing. No package was downloaded in this audit and no checksum is claimed.

## Reported data scale and content
- 120 CAD-based environment models
- 360 robot-state sequences
- 480 instruction–answer samples
- 25% real / 75% virtual composition
- STEP-to-STL and URDF conversion pipeline
- CAD geometry, robot URDF, sensor/controller operation logs, and structured Perception / Reasoning / Decision / Execution rationale.
The Execution field is a high-level action specification with preconditions and postconditions, not a joint trajectory, low-level controller command, or directly executable robot policy.

## Actual AI experiments
Four public 7B–8B LLMs were fine-tuned using identical quantized LoRA settings. Two representation-level tasks were evaluated:
1. URDF spatial question answering.
2. Chain-of-thought task-procedure consistency verification.

The institutional paper record reports Qwen2.5-7B-Instruct at 99.71% URDF spatial-QA accuracy and 99.84% CoT verification accuracy (1,236/1,238 decisions; precision/recall/F1 = 0.9985). Component ablations report +66.71 percentage points for URDF spatial QA and +53.94 percentage points for CoT consistency verification.

These are representation/verification metrics, not physical robot task success. The paper explicitly leaves end-to-end trajectory generation and physical task-success validation as future work.

## Reproducibility and leakage audit
- Public data portal and supporting v1.4 guide/description files are linked in metadata.
- The full split protocol, item-level split manifest, exact model revisions, training scripts, and independent reproduction were not verified here.
- Since 120 CAD environments are paired with state sequences and instruction-answer samples, random row-level splitting could leak shared geometry, task templates, or virtual/real variants. A defensible re-evaluation should group by CAD environment / underlying task / source geometry before splitting, and report real-to-real and virtual-to-real transfer separately.
- The high item-level scores may be sensitive to template or near-duplicate overlap; no claim of environment-level generalization is made.

## Decision
Strong candidate for AI × mechanical CAD / robot teaching / manufacturing planning because the paper contains actual LLM fine-tuning and measurable evaluations, and an official AI Hub data record exists. Keep candidate-only until official download access, package license, complete split manifest, and reproducibility assets are checked. No third-party data copied; no P/D number; no core index change.
