## Primary scholarly sources
1. MechVQA arXiv and version history: https://arxiv.org/abs/2605.30794 (v1 2026-05-29; v2 2026-07-07; v3 2026-12-04 metadata update).
2. PMLR ICML 2026 publisher record: https://proceedings.mlr.press/v306/kou26c.html
3. CADAgentBench arXiv v1: https://arxiv.org/abs/2612.06015 (submitted 2026-12-03; arXiv DOI registration pending per page).

## Official data and author release pages
4. MechVQA SFT dataset card, Apache-2.0: https://huggingface.co/datasets/XiaofengAlg/MechVQA (13,515 records, 3,371 unique images, 1.65GB; public release 2026-08-03).
5. MechVQA author code/project and experimental results: https://github.com/xiaofengShi/MechVQA
6. CADAgentBench official public task dataset: https://huggingface.co/datasets/Leoxx/CADAgentBench (200 tasks, 342MB, test split, mixed per-task CC-BY-4.0/GPL-3.0).
7. CADAgentBench project page: https://cadagentbench.github.io

## Audit anchors
- MechVQA HF card: train 12,749 / val 766; no image-hash overlap; documents 2,555 benchmark image-hash exclusions and strict 440-drawing/732-QA subset check (MechVL-RL 649 correct vs GLM-4.6V 631).
- MechVQA author repo: MechVL-4B-RL 84.85; Gemini-3-Pro-Preview 77.28; GLM-4.6V 78.91.
- CADAgentBench paper: 200 tasks and 11 frontier LLM agents; strongest overall 75.0%.