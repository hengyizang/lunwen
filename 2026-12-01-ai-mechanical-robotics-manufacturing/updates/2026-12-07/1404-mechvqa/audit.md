# MechVQA — independent evidence and release-scope audit
Date: 2026-12-07 (Asia/Shanghai)

## Decision
Admit D226 (public VQA-only SFT release) and P213 (ICML 2026 paper). Do not mirror drawing images or the public evaluation package: the dataset card gives Apache-2.0 for the VQA SFT release, but the project does not establish that all upstream drawing images in the separate evaluation package can be redistributed under the same license.

## Identity and dates
- Paper: Qian Kou et al., “MechVQA: Benchmarking and Enhancing Multimodal LLMs on Comprehensive Mechanical Drawing Understanding”.
- arXiv: 2605.30794. First submission 2026-05-29 (v1); revision 2026-07-07 (v2).
- DOI: 10.48550/arXiv.2605.30794 (arXiv-issued DOI).
- Peer-reviewed venue: ICML 2026, PMLR vol. 306, pp. 60495–60522.
- Public VQA-only SFT release: ModelScope record states public release 2026-08-03, Apache-2.0, 13,515 QA records and 3,371 unique content-addressed images.

## Scope: do not conflate three counts
1. Paper's complete benchmark: 3,281 drawings and 20,778 QA pairs.
2. Public SFT package: 12,749 train + 766 validation = 13,515 QA records and 3,371 images. It is not the whole paper corpus and does not include additional internal training data.
3. Public evaluation package listed on author project page/repository: 1,185 QA records and 562 drawings. This is a separately packaged evaluation artifact; its underlying image rights are not assumed to be Apache-2.0 merely because repository code is Apache-2.0.

## AI experiment
- Base: Qwen3-VL-4B-Instruct.
- MechVL-4B-SFT: full-parameter tuning of LLM module; vision encoder and projector frozen.
- MechVL-4B-RL: two-stage self-play DAPO on the training split, with accuracy, format, and quality rewards.
- Tasks: 10 fine-grained subtasks in Recognition, Reasoning, Judging, including dimensions/annotations, text/table, geometric calculation, assembly relationships, projection/multi-view, anomaly detection, consistency judgement.
- Paper reports total test score 84.85 for MechVL-4B-RL, 77.28 for Gemini-3-Pro-Preview, 78.91 for GLM-4.6V, 76.36 for MechVL-4B-SFT. The 7.57-point gain over Gemini is a question-level aggregate, not the mean of the three capability scores.
- Automatic answer evaluation uses three LLM judges (GPT-OSS-120B, DeepSeek-V3.2, Kimi-k2) and a majority vote. Treat it as an LLM-judge score, not human engineer acceptance.

## Split and leakage audit
- Complete paper dataset split 8:1:1 at drawing-group level; all QA records derived from one drawing remain in one split.
- Authors compute fused CLIP representations from mean-pooled text embeddings and image embeddings, cluster drawing groups, then allocate clusters with stratification over data source, subtask and difficulty.
- This mitigates internal same-drawing/near-duplicate leakage. The paper explicitly says absolute contamination cannot be ruled out because source drawings are public. Pretraining contamination of foundation models remains possible.
- Public SFT release provides train/validation only; do not infer its rows are an independent test set.
- Reproduction: project provides inference/evaluation scripts, SFT recipe, EasyR1 DAPO framework, model checkpoints (full weights on ModelScope), dataset checksum manifest, release manifest, provenance and validation audit. Training described on 8×H800 80GB.

## Data handling
No raw image or dataset subset copied into this repository. Although the SFT package is marked Apache-2.0, the drawings originate in public textbooks, professional handbooks and design platforms; a redistribution-safe representative image subset was not established from per-image provenance. Official access links are retained instead.

## Limitations
- The public SFT artifact is not the full 20,778-QA paper dataset.
- Drawing-level split does not prove independence from public web pretraining.
- LLM-as-a-judge may encode evaluator preferences; compare with human engineering review before deployment.
- The paper evaluates drawing comprehension, not CAD geometry generation, dimensional inspection against metrology, or downstream manufacturing outcomes.
