# Candidate audit — CAD- and Chain-of-Thought-Based Robot-Teaching Dataset

**Audit date:** 2026-12-28 (Asia/Shanghai)  
**Status:** Candidate only; not admitted to the main paper/dataset lists. No P/D identifier assigned.

## Paper identity and chronology

- Title: *A CAD- and Chain-of-Thought-Based Robot-Teaching Dataset for Structured Manufacturing Task Representation and Verification*
- Authors: Junjae Lee, Jinwoo Kim, Jinhyun Kim (Seoul National University of Science and Technology).
- Journal: IEEE Access, vol. 14, pp. 152810–152828 (2026).
- DOI reported by the institutional research record: [10.1109/ACCESS.2026.3739263](https://doi.org/10.1109/ACCESS.2026.3739263).
- SeoulTech institutional records confirm the peer-reviewed 2026 IEEE Access article; a SeoulTech RISE record gives 2026-10 as the publication month. The accessible institutional metadata does not provide a precise online-first day. Do not substitute an issue/volume date for a verified first-online date.
- Dataset chronology is separate: AI Hub dataset 71937 was built in 2025, opened as beta v1.0 on 2026-05-19, and marked final v1.1 on 2026-06-30.

## Dataset and access

Official source: [AI Hub dataset 71937 — 제조 공정 자동화 구현 로봇 티칭 데이터](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=71937).

AI Hub reports:
- 2,473 source 3D CAD items;
- 360 source robot-state items;
- 120 annotated CAD items in URDF and 120 in JSON;
- 360 annotated robot-state items;
- 120 process/task records across five process categories;
- 25 work environments;
- 1,120 CAD object-class entries;
- 134 controller/robot-model records (including simulation entries).
The paper's abstract separately reports 120 CAD-based environment models, 360 robot-state sequences and 480 instruction–answer samples, with a 25% real / 75% virtual composition. These are different counting units and must not be added together.

AI Hub page history: v1.0 beta 2026-05-19; v1.1 final open 2026-06-30. Data types include STL/CSV, URDF/JSON, sourced from real machining cells and Gazebo simulation.

**Access restriction:** the official AI Hub page explicitly says only domestic Korean applicants may apply. Download requires an application and approval. It is therefore not verified as globally open direct-download data. The page does not expose a clear dataset-specific redistribution licence in the inspected metadata. Do not mirror or redistribute any source or derived subset until the provider's terms are obtained.

## AI experiments and what the scores mean

The paper describes a reproducible semi-automated STEP-to-STL/URDF pipeline, robot-state time series, and four-stage task rationale (Perception, Reasoning, Decision, Execution). Execution is a high-level action specification with preconditions/postconditions, **not** a joint trajectory or executable robot controller.

Four public 7B–8B LLMs were fine-tuned under matched quantized LoRA settings. Reported full-data best result for Qwen2.5-7B-Instruct:
- URDF spatial QA accuracy: 99.71%;
- CoT procedure-consistency verification accuracy: 99.84%, 1,236/1,238 decisions; precision/recall/F1 0.9985.
- Ablations report gains of 66.71 percentage points for URDF spatial QA and 53.94 points for CoT consistency verification.

These are representation-level item/decision scores, not robot task-success, path-planning, trajectory-tracking or physical deployment rates. The paper explicitly leaves end-to-end trajectory generation and physical task-success validation for future work.

The AI Hub dataset page independently lists Mistral 7B model cards with QA Accuracy 76.95% and CoT sequence F1 99.24%. These figures appear to describe the AI Hub project deliverables and must not be silently conflated with the paper's Qwen2.5 full-data results. The exact evaluation subset, split and metric definitions need reconciliation.

## Reproducibility and leakage audit

- Dataset units are heterogeneous: CAD environment models, robot-state sequences, instruction–answer samples, process records and simulator assets. Report each unit explicitly.
- The accessible institutional abstract does not specify a complete immutable train/validation/test manifest, grouping key, random seeds, or all training commands.
- A random split at QA-item level could leak shared CAD models, robot configurations, environment geometry, or repeated state sequences across train and test. A valid re-evaluation should group by source CAD environment / physical cell / robot sequence and separately report real-to-sim and sim-to-real transfer.
- The 25%/75% real/virtual mix is reported, but the accessible metadata does not show whether split assignment is stratified or grouped by source.
- No physical closed-loop robot success metric is established by the reported QA and consistency scores.

## Decision

**Keep as candidate only.** The study has real AI experiments and a useful manufacturing-robot representation dataset, but fails the current main-list access/licence threshold: AI Hub application is restricted to domestic Korean applicants, the dataset-specific redistribution licence is not clear on the official page, and a complete immutable split/seed manifest was not verified. No raw files were downloaded, extracted, cleaned, mirrored or hashed in this run. No P/D identifiers and no core-index changes.
