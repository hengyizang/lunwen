# MechVQA evidence register
Checked: 2026-12-07

1. Author project page (dataset sizes, release scope, results, links): https://xiaofengshi.github.io/MechVQA/
2. PMLR ICML 2026 proceedings record, volume 306, pp. 60495–60522: https://proceedings.mlr.press/v306/kou26c.html
3. arXiv version history: https://arxiv.org/abs/2605.30794 (v1 2026-05-29; v2 2026-07-07); full v2: https://arxiv.org/html/2605.30794v2
4. ModelScope public VQA SFT data card (Apache-2.0; 13,515 QA; 3,371 images; release 2026-08-03): https://www.modelscope.cn/datasets/xiaofengalg/MechVQA
5. Hugging Face public SFT release: https://huggingface.co/datasets/XiaofengAlg/MechVQA
6. Author project page distinguishes public evaluation benchmark (1,185 QA/562 drawings) from public SFT release (12,749 train + 766 validation; 3,371 images): https://xiaofengshi.github.io/MechVQA/
7. DOI: https://doi.org/10.48550/arXiv.2605.30794

Evidence notes:
- arXiv full text §3.4 and Appendix B.6 document 20,778 QA, 3,281 drawings and drawing-group 8:1:1 split with CLIP-cluster grouping.
- arXiv full text §4–5 and author project page report Qwen3-VL-4B-Instruct → MechVL SFT → two-stage DAPO; MechVL-4B-RL 84.85 vs Gemini-3-Pro-Preview 77.28.
- §C.4 says answer scores are adjudicated by three LLM judges. Do not describe this as human engineering acceptance.
- No claim of Exa-specific retrieval: no independently callable Exa endpoint was exposed in this run.
