# Audit — CAD- and CoT-based robot-teaching dataset

Audit timestamp: 2026-12-28 23:19 Asia/Shanghai  
Proposed index ID: P267 (P266 is reserved by the still-pending AutoDex delivery; do not renumber it here).

## Bibliographic identity and dates
Junjae Lee, Jinwoo Kim, Jinhyun Kim, “A CAD- and Chain-of-Thought-Based Robot-Teaching Dataset for Structured Manufacturing Task Representation and Verification,” IEEE Access, vol. 14, pp. 152810–152828 (2026). DOI: 10.1109/ACCESS.2026.3739263. The institutional publication record marks it peer-reviewed and published in 2026, but the exact first-online date was not independently established in this audit; do not infer it from the volume/page metadata or database crawl date.

## Data and task
The paper describes a reproducible semi-automated STEP→STL/URDF pipeline and a four-stage Perception/Reasoning/Decision/Execution representation. The Execution field is a high-level action specification with preconditions/postconditions, not a joint trajectory, controller command, or direct policy output. Reported data counts: 120 CAD-based environment models, 360 robot-state sequences, 480 instruction–answer samples; 25% real and 75% virtual composition. Dataset portal: AI Hub dataset 71937, “제조 공정 자동화 구현 로봇 티칭 데이터”.

A secondary AI Hub metadata service reports CC0 and free access. Treat CC0 as a portal-metadata claim pending confirmation against the official dataset's current terms and each asset's provenance; do not mirror CAD assets until that check is complete. Paper copyright/licence does not grant rights to the underlying CAD models.

## AI experiments
Four public 7B–8B LLMs were fine-tuned under identical quantized LoRA settings. The full-data result reports Qwen2.5-7B-Instruct at 99.71% URDF spatial-QA accuracy and 99.84% CoT consistency-verification accuracy; the latter is reported as 1,236/1,238 decisions with precision/recall/F1 0.9985. Component ablations report +66.71 percentage points for URDF spatial QA and +53.94 points for CoT consistency verification.

These are representation-level scores, not physical robot task success. The paper explicitly leaves end-to-end trajectory generation and physical task-success validation for future work.

## Reproducibility and leakage audit
The publication record gives model family, quantized LoRA setting, dataset composition and task-level results. This audit did not verify an immutable dataset revision, full downloadable file manifest, exact train/validation/test split manifest, random seeds, or full training scripts. The high score must not be interpreted as generalization to unseen machines or successful execution. Because CAD models, derived meshes/URDFs, robot-state sequences and multiple QA prompts can share the same underlying environment, a defensible re-evaluation should group by source CAD/environment and physical capture session before splitting; all derived questions and representations from one source model must remain in one partition. Near-duplicate geometry and templated question leakage should be checked.

## Decision
Include as a structured manufacturing/robot-teaching representation dataset and LLM verification experiment, but classify it as **planning/representation research**, not a validated robot-control policy or physical automation benchmark. Keep the official AI Hub entry as the data access route. No raw data was downloaded, extracted, cleaned, mirrored or hashed in this run; no SHA-256 is claimed.
