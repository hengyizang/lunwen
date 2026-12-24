# Candidate audit — CAD/CoT robot-teaching dataset for manufacturing

Audit date: 2026-12-24 12:19 Asia/Shanghai  
Disposition: candidate only; no P/D identifier; no core-index edit; no data mirror.

## Primary research record

Junjae Lee, Jinwoo Kim, Jinhyun Kim, “A CAD- and Chain-of-Thought-Based Robot-Teaching Dataset for Structured Manufacturing Task Representation and Verification,” *IEEE Access*, vol. 14 (2026), pp. 152810–152828. DOI: https://doi.org/10.1109/ACCESS.2026.3739263.

The SeoulTech institutional publication record identifies this as a peer-reviewed IEEE Access article. Its public abstract describes a reproducible semi-automated STEP→STL/URDF pipeline, robot-state time series, and four-stage Perception–Reasoning–Decision–Execution rationales.

## Dataset identity, release and scale

Official AI-Hub record: https://www.aihub.or.kr/aihubdata/data/view.do?aihubDataSe=data&currMenu=115&dataSetSn=71937&topMenu=100

- Dataset title (Korean): 제조 공정 자동화 구현 로봇 티칭 데이터.
- Construction year: 2025.
- AI-Hub v1.0 beta opening: 2026-05-19.
- AI-Hub v1.1 final opening: 2026-06-30.
- Portal-reported package size: 973.13 MB.
- Portal raw CAD count: 2,473.
- Portal raw robot-state data count: 360.
- Portal labelled CAD: 120 URDF + 120 JSON.
- Portal labelled robot-state data: 360.
- Paper-level task dataset: 120 CAD-based environment models, 360 robot-state sequences, 480 instruction–answer samples; 25% real / 75% virtual.
- Modalities/formats: 3D and text; STL, CSV, URDF, JSON; real metal-machining / machine-tool cells plus Gazebo simulation.

The paper-level “120 CAD environment models” and AI-Hub “2,473 raw CAD files” are different counting units and must not be conflated. Likewise 480 instruction-answer samples are not 480 physical robot trajectories.

## Actual AI experiments

The paper reports four public 7B–8B LLMs fine-tuned under identical quantized LoRA settings. Tasks are:
1. URDF spatial question answering.
2. Chain-of-thought task-procedure consistency verification.

Full-data setting:
- Qwen2.5-7B-Instruct: 99.71% URDF spatial-QA accuracy.
- Qwen2.5-7B-Instruct: 99.84% CoT-verification accuracy; 1,236/1,238 decisions, precision/recall/F1 each reported as 0.9985.
- Component ablations: +66.71 percentage points for URDF spatial QA and +53.94 percentage points for CoT consistency verification.

Interpretation boundary: these are representation-level item/decision scores. They are not physical robot task success, trajectory execution accuracy, or closed-loop manufacturing throughput. The “Execution” stage is a high-level action specification with preconditions/postconditions, not a joint trajectory or controller command. The paper explicitly leaves end-to-end trajectory generation and physical task-success validation for future work.

## Split, leakage and reproducibility audit

The accessible institutional abstract and AI-Hub metadata do not expose a fixed train/validation/test manifest, random seeds, per-model training hyperparameters, or an independently reproducible evaluation script. “Full-data setting” is not enough to establish a held-out test. In particular:
- CAD environment variants, URDF exports, STL meshes and JSON rationales may share the same underlying geometry.
- Robot-state sequences and their corresponding instruction/answer examples may share the same scenario or source episode.
- Real and Gazebo-derived samples may encode the same task structure.

For a defensible re-evaluation, group all representations by source CAD model / environment / task scenario / robot episode before splitting; keep derived STL, URDF, JSON, rendered views and text rationales in the same partition. Report separate real-only, simulation-only and cross-domain tests. The paper's headline scores should not be treated as cross-environment generalization until this is verified.

## Access, terms and redistribution

AI-Hub says dataset application/download is restricted to Korean nationals (“내국인만 데이터 신청이 가능합니다”). The AI-Hub shell guide states AI data may be used for training AI models; derivative works made using the data (e.g. trained intelligent products/services/chatbots) may be used commercially. It also states rights in the dataset and related assets belong to the construction institutions and NIA. This is not an open redistribution licence such as CC BY or Apache-2.0.

Consequences:
- Official metadata is publicly viewable, but direct download is not publicly accessible to this user under the stated applicant restriction.
- Do not mirror the 973.13 MB package, redistribute samples, or treat the paper's open-access status as a dataset licence.
- Keep only the official portal link and the terms/access limitation.
- No archive was downloaded, extracted, cleaned or checksummed in this run; no SHA-256 is claimed.

## Admission decision

Strong candidate for AI × robotics / AI × mechatronics / smart manufacturing because it couples CAD geometry, robot structure, robot-state logs and machine-readable task reasoning with actual fine-tuning experiments. It does **not** pass the requested main-list gate in this run because direct raw-data access is restricted to Korean nationals and the public metadata does not provide an explicit redistribution licence or fixed held-out split manifest. Candidate audit only; no P/D ID and no core index change.
