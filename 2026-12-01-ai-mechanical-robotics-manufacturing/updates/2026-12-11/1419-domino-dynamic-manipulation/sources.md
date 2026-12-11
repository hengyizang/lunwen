# First-party sources — DOMINO / PUMA and IMPACT correction

## DOMINO / PUMA
1. arXiv abstract and version history: https://arxiv.org/abs/2603.15620 — v1 submitted 2026-03-16; v3 submitted 2026-06-30; comments identify ECCV 2026 acceptance.
2. Full arXiv v3 HTML: https://arxiv.org/html/2603.15620v3 — dataset construction, model, benchmark tables, real-robot experiments, implementation appendix.
3. Author project page: https://h-embodvis.github.io/DOMINO/ — five embodiments, 35 tasks, >110K trajectories, PUMA, ECCV 2026 acceptance.
4. Official HF dataset card: https://huggingface.co/datasets/H-EmbodVis/DOMINO — Apache-2.0 label, 117,000 trajectories, train-only split, approximately 771 GB.
5. HF dataset API snapshot: https://huggingface.co/api/datasets/H-EmbodVis/DOMINO — repository SHA 8da54aa2e08b5b4d691ba79822c92f669144de83, lastModified 2026-03-27T08:42:55Z.
6. Official HF data folder: https://huggingface.co/datasets/H-EmbodVis/DOMINO/tree/main/dataset — task directories and 771 GB tree total.
7. Inspected sample archive page: https://huggingface.co/datasets/H-EmbodVis/DOMINO/blob/main/dataset/adjust_bottle/ARX-X5_clean_level1_50.zip — 102 MB; file commit 7e4d5e0; remote SHA-256 46648b940d64d0c2af233aa7dc42bc68b543ca4d4caaa2d306a3a95e2770eda1; page reports pickle imports. This is publisher-hosted metadata, not a local verification.
8. ModelScope dataset card: https://modelscope.cn/datasets/H-EmbodVis/DOMINO — Apache-2.0 label; approximately 770.73 GB; 117,000 expert demonstrations and 35 tasks.

## IMPACT v1.1 canonical source correction
1. Author project page: https://diwen.ai/IMPACT/ — current Download section links to the KratosWen Hugging Face mirror.
2. Current official-linked HF data card: https://huggingface.co/datasets/KratosWen/IMPACT — v1.1; CC BY-NC-SA 4.0 dataset assets; approximately 201 GB; 2.8 GiB sample; trial-level split semantics and manifest/checksum files.
3. v1.1 changelog: https://huggingface.co/datasets/KratosWen/IMPACT/blob/main/v1.1/CHANGELOG.md — v1.1 annotation and video corrections.
4. Paper full text: https://arxiv.org/html/2604.10409 — AI baselines, four split definitions, trial-level co-assignment, metrics and experimental setup.

## Verification boundary
- Academic discovery used arXiv full text, author project pages, and official data-hosting pages. No Exa-specific endpoint was available in this run.
- GitHub was used only for duplicate checks and delivery.
- No independent subagents were launched.
- No local dataset file, extraction, cleaning, or locally computed dataset SHA-256 was produced in this run.
