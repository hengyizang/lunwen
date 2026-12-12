# MechVQA / MechVL: 2026-12-12 release and decontamination audit

## Decision
- Existing paper P213 and dataset D226 retained; no duplicate IDs.
- Material update: public SFT release scope, public evaluation package, image-hash decontamination and strict zero-overlap evaluation.
- Paper first submission is 2026-05-29 (arXiv v1). v3 submitted 2026-12-04 and is marked metadata update, not first publication.
- Formal venue: ICML 2026, PMLR 306, pp. 60495–60522.

## Experiments
- Base model: Qwen3-VL-4B-Instruct; full-parameter language-module SFT followed by two-stage DAPO self-play.
- Full paper dataset: 20,778 QA / 3,281 drawings; split 8:1:1 at drawing-group level.
- Reported aggregate: MechVL-4B-RL 84.85; SFT 76.36; GLM-4.6V 78.91; Gemini-3-Pro-Preview 77.28; GPT-5 75.44. Aggregate includes LLM-as-judge, not human engineering acceptance.
- Author project page reports full-data DAPO 81.95 and targeted self-play 84.85.
- October strict zero-image-overlap subset: 440 drawings / 732 QA; MechVL-RL 649/732 correct vs GLM-4.6V 631/732.

## Public data assets — do not conflate
1. SFT package: 13,515 QA, 3,371 unique content-addressed images; 12,749 train / 766 validation; 1.65 GB; public release 2026-08-03; data card declares Apache-2.0.
2. Public evaluation package: 1,185 QA / 562 drawings, separate from SFT data.
3. Full paper research set: 20,778 QA / 3,281 drawings; not all are in the public SFT package.

## Leakage and rights audit
- Release audit lists 4,160 exclusions: 1,134 quality-status; 2,555 exact image SHA-256 overlaps with public benchmark; 465 train-side cross-split image overlaps; 6 exact payload duplicates.
- Train/validation image SHA-256 overlap is zero. Drawing-group split is preferable to question-level random splitting.
- Residual contamination: sources include public textbooks, professional handbooks and design platforms; foundation-model pretraining contamination cannot be excluded.
- The aggregate test score uses LLM-as-judge; separate it from deterministic exact-answer counts and human engineering review.
- Dataset card declares Apache-2.0, but that declaration does not independently establish third-party rights in every source drawing.

## Reproducibility
- Author project page provides paper, code, benchmark, SFT data, checkpoints and training/evaluation recipes.
- Data card supplies train JSONL SHA-256: 427d15a2a54a16bd5a4f3fb19e1476445f171d90a799eeada24ebebeffe110ee
- Validation JSONL SHA-256: 8bf9dfe4e2e2e82cd08275cfe8ece5b84c121559a26a182d9b36d9aa5065028d
- This run did not download the 1.65 GB package; no local extraction or independently recomputed hash is claimed.

## Primary sources
- Author project: https://xiaofengshi.github.io/MechVQA/
- PMLR proceedings: https://proceedings.mlr.press/v306/kou26c.html
- arXiv version history: https://arxiv.org/abs/2605.30794
- Author HF SFT data: https://huggingface.co/datasets/XiaofengAlg/MechVQA
- Author GitHub: https://github.com/xiaofengShi/MechVQA
- October decontamination note: https://huggingface.co/posts/XiaofengAlg/349825134235451
- ModelScope data package: https://www.modelscope.cn/datasets/xiaofengalg/MechVQA