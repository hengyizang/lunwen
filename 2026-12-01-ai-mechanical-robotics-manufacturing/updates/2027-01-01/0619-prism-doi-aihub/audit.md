# 2027-01-01 06:19 Asia/Shanghai — PRISM DOI correction and Korean industrial robot-teaching dataset

## 1. PRISM bibliographic correction (existing record; no duplicate dataset ID)

Paper: Tengbo Yu et al., “PRISM: Precision and contact-rich Real-world Industrial Skill dataset with Multimodal sensing”.
- arXiv v1 first submitted 2026-08-18: https://arxiv.org/abs/2608.17962
- IROS 2026 proceedings DOI: 10.1109/IROS61738.2026.11777370
- IROS pages 6547–6554. The proceedings metadata is corroborated by DBLP; the author-hosted conference PDF identifies the IROS 2026 event and paper.
- Author project page: https://tengbo-yu.github.io/PRISM/
- ModelScope dataset: https://www.modelscope.cn/datasets/Turboyuuuu/PRISM

The exact proceedings DOI was absent from the previously fetched PR #460 follow-up. This is a bibliographic correction only, not a new paper or dataset release.

Dataset card (live listing checked 2027-01-01): Apache License 2.0; 53.02 GB; last updated 2026-09-29; >5,000 robot trajectories, >5,000 paired human demonstrations, >45 h, ~27M images, 25+ tasks. Tactile is available only for a subset. Streams include multi-view RGB-D, 6-axis force/torque, robot state and tactile/visuotactile sensing. The dataset card is a mutable listing; no immutable commit/revision or fully reconciled episode manifest was established in this run.

Actual AI experiments verified from the IROS paper:
- ACT, Diffusion Policy and pi_0; bimanual Realman platform.
- Three real-robot tasks: electronic component plug/unplug, vernier-caliper packaging, conveyor sorting.
- Two-stage training: pretraining on the full 5,000-demo corpus then task-specific fine-tuning; LeRobot v3.0; 20 real-robot trials per reported configuration.
- At 200 task demos, pi_0 success: 20%, 80%, 75%; with full-corpus pretraining: 25%, 85%, 85%. ACT/DP results are in the source paper Tables IV–V.
- Same-workspace/sensing evaluation; paper does not establish participant/session/day-disjoint train-test separation. Treat reported success as same-workcell task evaluation, not proven cross-session or cross-factory generalization.
- F/T 100 Hz; RGB/depth 15 Hz; visuotactile 30 Hz; joint/pose streams 15 Hz.
- Data card declares Apache-2.0. Paper itself is IEEE-copyrighted; do not redistribute paper PDF/assets as if covered by dataset licence.

## 2. AI-Hub “Manufacturing Process Automation Robot Teaching Data” (candidate / access restriction)

Official AI-Hub record: https://www.aihub.or.kr/aihubdata/data/view.do?aihubDataSe=data&currMenu=&dataSetSn=71937&topMenu=100
- Dataset version 1.1, final opening 2026-06-30 (v1.0 beta 2026-05-19).
- Build year 2025; refreshed 2026-06.
- Data types: STL, CSV, URDF, JSON; real metal-machining/machine-tool automation cells plus Gazebo simulation.
- Counts: 2,473 source CAD objects; 360 robot-state source records; 120 CAD objects annotated as URDF and 120 JSON; 360 robot-state labelled records.
- 120 process/task scenarios; 25 work environments; controller distribution 28 collaborative robot controllers, 3 industrial robot controllers, 103 simulators; 134 robot/controller instances in the corresponding statistics.
- Actual AI task/model: Mistral 7B for URDF-based 3D CAD mesh structure recognition/validation and CoT robot-sequence generation.
- Official page reports QA accuracy 76.95% and sequence F1 99.24%. These are the provider's own reported metrics; detailed split protocol, sample-level predictions, baseline comparison and independent test protocol are not exposed in the inspected page. Do not interpret 99.24 F1 as physical robot task success.
- Access restriction: official page states “only domestic users may apply for data”; therefore it is not freely accessible to this user absent eligibility/approval. No data files were downloaded or redistributed.
- Licence: no reusable open licence was visible in the inspected official record; do not mirror.
- Candidate only, not main-list qualified until international access, terms, and split/reproduction artifacts are verified.

## 3. Industrial-Instruction (adjacent manufacturing knowledge candidate; not a physical robot dataset)

Paper: Bakhtiari et al., Data in Brief, DOI 10.1016/j.dib.2026.113445; available online 2026-12-04 (journal issue is Data in Brief 70, 2027). Dataset: https://huggingface.co/datasets/Parssky/industrial-instruction-dataset
- 906 Panasonic technical PDFs / 7,525 pages; 370 empty/near-empty/duplicate pages removed.
- Qwen-generated config: 12,557 train + 1,000 benchmark records.
- Claude-generated config: 25,252 train + 1,000 benchmark records.
- Pipeline: Dots.OCR, EmbeddingGemma 300M, FAISS; QA generated with Qwen3-30B-A3B-Instruct or Claude-Opus-4.6 under five retrieval/document-support scenarios.
- The paper is a dataset-construction and methods article; do not claim a fully independent downstream model benchmark without checking the released evaluation logs. Model-generated QA labels are structurally validated, not domain-expert verified. It is single-manufacturer and images are discarded; table extraction errors remain a material limitation.
- Paper licence CC BY-NC 4.0; dataset card does not expose a clear independent data licence. Source PDFs remain subject to Panasonic document terms. Candidate only, not a physical AI/robotics main-list entry.

## Reproducibility and data handling
No raw third-party data were downloaded, extracted, cleaned, mirrored or checksummed in this run. No P/D identifiers assigned. No existing files overwritten. No core index edit: PRISM is already indexed; AI-Hub access/terms and Industrial-Instruction domain fit remain unresolved.
