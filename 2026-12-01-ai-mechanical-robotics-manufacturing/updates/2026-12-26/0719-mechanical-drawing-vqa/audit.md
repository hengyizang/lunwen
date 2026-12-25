# Mechanical drawing VQA resources — audit (2026-12-26 07:19 Asia/Shanghai)

## Primary candidate: MechVQA

### Publication identity and dates
- Paper: Qian Kou et al., “MechVQA: Benchmarking and Enhancing Multimodal LLMs on Comprehensive Mechanical Drawing Understanding”.
- Accepted at ICML 2026; PMLR 306, pp. 60495–60522.
- arXiv:2605.30794. First submitted 2026-05-29; v3 metadata update 2026-12-04. Do not confuse v3 metadata update with first publication.
- PMLR proceedings page confirms ICML 2026 and the 3.3k-picture / 21k-QA paper-scale corpus.

### AI experiment
- MechVL multi-stage training; recognition, reasoning, and judging over 10 mechanical drawing VQA subcategories.
- Paper reports MechVL exceeds the strongest closed-source baseline by 7.57 percentage points on the total score.
- Public follow-on SFT release includes 13,515 QA records paired with 3,371 unique images (not the full 21k paper-scale corpus).
- Public SFT release split: train 12,749 records / 3,126 images; validation 766 / 245. Exact image SHA-256 overlap between train and validation is zero.
- The separate public evaluation benchmark is maintained in the project code repository. The HF SFT package is not itself an unbiased test set.
- October 2026 decontamination note reports a strict zero-overlap evaluation subset of 440 drawings / 732 QA pairs; MechVL-4B-RL scored 649 correct vs GLM-4.6V 631. Treat this as a follow-on audited evaluation, distinct from the paper's original headline result.

### Data, version, license, reproducibility
- Official dataset: https://huggingface.co/datasets/XiaofengAlg/MechVQA
- Public release date: 2026-08-03; current card states Apache-2.0.
- Package: 1.65 GB; 13,515 rows; 3,371 PNG/JPEG images; JSONL train/val; SHA-256 manifest and audit lineage/exclusion logs included.
- Card documents removal of exact-image overlap with official evaluation benchmark, cross-split image-hash overlap, exact payload duplicates, and forbidden source exclusions.
- Paper DOI: 10.48550/arXiv.2605.30794 (arXiv-issued DOI); proceedings record: PMLR 306.
- Limitation: exact SHA-256 filtering does not rule out perceptual/semantic near-duplicates; answer/reasoning quality is not guaranteed; Chinese/English distribution is imbalanced. Dataset is suitable for research/SFT, not certified engineering decisions.
- Do not mirror images or records into this repository until asset-level rights and source provenance are reviewed; Apache-2.0 is the release's stated license, but its own card cautions that it is not a comprehensive legal review.

## Adjacent candidate: MechQA
- Zhang & Cole, DOI 10.1021/acs.jcim.5c02646; published online 2026-03-27, issue date 2026-04-13.
- 202,068 SQuAD-style QA pairs derived from 125,967 literature articles; five properties: UTS, yield strength, fracture strength, Young's modulus, ductility.
- Manual quality check: precision 83.76%, recall 89.09%, F1 86.34%.
- Models: BERT-base, XLNet-base (110M each), LLaMA-3.1-Instruct 8B with LoRA. Split reported: 181,722 train / 20,346 validation; BERT 78.03 EM / 84.50 F1; XLNet 78.21 / 84.70; LLaMA 80.48 / 86.25.
- HF page reports 202,068 rows, 37.8 MB, but the current visible split metadata shows train 182k; reconcile exact split files before reproducing.
- License for the dataset itself was not verified from the HF card in this audit. Article is CC-BY 4.0, but do not infer that all derived article text/context inherits a blanket redistribution license. Do not mirror.
- Leakage risk: random QA-pair split can put multiple QA variants from the same DOI/article in both train and validation. Article-level grouped split is needed to test generalization to unseen papers.

## Adjacent candidate: CADAgentBench
- arXiv:2612.06015 v1; first submitted 2026-12-03, updated 2026-12-04; no peer-reviewed venue/DOI confirmed in this audit.
- 200 public tasks (100 reconstruction, 100 design) selected from 601 verified tasks; 11 model-agent/harness configurations.
- Best overall reported success 75.0% (Gemini 4 Argon); GPT-6.1 Sol 70% design feasibility. Docker sandbox, parametric CAD, in-loop FEM checker, isolated deterministic rule-based final verifier and held-out loads.
- Reported data/tasks are public, but an authoritative dataset license and primary task-data release URL were not verified in this audit; do not promote to formal dataset inventory yet.
- Important limitation: one solid per task; model and native harness are evaluated together; this is not a physical manufacturing validation.

## Existing-resource correction: ATLAS
- Current official HF card confirms 10 public tasks and CC-BY-4.0; it reports <1K rows and 10 tasks. Current GitHub README says task data is about 45 MB and 40 GB is the agent/verifier image footprint, correcting earlier conflation of dataset size and runtime environment disk.
- Current official leaderboard is live and may change; do not freeze prior model rankings as permanent results.

## Disposition
- MechVQA is a high-value dataset + evaluated model resource, suitable for candidate formal inclusion after checking repository's existing inventory and rights/provenance policy.
- MechQA and CADAgentBench remain candidates pending license/split and primary-release verification.
- No new P/D identifiers assigned; no core index edit; no dataset files mirrored; no checksum calculated locally.
