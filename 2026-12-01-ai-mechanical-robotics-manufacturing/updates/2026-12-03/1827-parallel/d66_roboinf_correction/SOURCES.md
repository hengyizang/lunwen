# RoboInF-4K evidence map

All factual claims below are grounded in author/institution pages, the arXiv full text, or the fixed Hugging Face dataset revision. GitHub was not used to discover or substantiate the candidate.

| Source | Role | Version/date used | Evidence retained locally |
|---|---|---|---|
| [arXiv abstract](https://arxiv.org/abs/2611.30555) | Paper identity, authors, submission time, abstract | v1, submitted 2026-11-23 12:01:17 UTC | Parsed full text: `raw/paper_v1.txt`; official PDF remains at source URL |
| [Author project page](https://sjtu-deepvisionlab.github.io/RoboInF/) | Task design, benchmark headline results, links to data and report | Published 2026-11-23 | URL only; paper tables independently extracted |
| [Author protocol page](https://sjtu-deepvisionlab.github.io/RoboInF/tasks/) | Task/branch counts, episode budgets, paired test conditions | Audited 2026-12-03 | URL only; protocol also appears in paper Appendix C |
| [Author installation page](https://sjtu-deepvisionlab.github.io/RoboInF/usage/install/) | Public evaluator scope and reproducibility boundary | Benchmark v1.0.0 | URL only |
| [Official dataset release](https://huggingface.co/datasets/JGuo666/RoboInF-4K) | Raw data, manifests, evaluation inputs, license, format | Dataset v1.0.0; fixed commit `1893df2369cd9316f4ef56928252ae309d90471d`; created 2026-11-23 06:58:12 UTC; modified 10:56:52 UTC | `raw/README.md`, `raw/docs/format.md`, manifests/evaluation JSONLs, `raw/LICENSE`, notices, API snapshot, official `SHA256SUMS` |

## Identifier audit

- Paper identifier: arXiv:2611.30555v1.
- DOI: none displayed by the arXiv record, author citation, or dataset citation file at audit time; do not synthesize one.
- Dataset version: 1.0.0 from `CITATION.cff`.
- Immutable data revision used here: `1893df2369cd9316f4ef56928252ae309d90471d`.

## Redistributable subset provenance

The retained `raw/evaluation/*.jsonl`, manifests, and extracted trajectory episode are licensed CC BY 4.0 by the dataset authors. The representative sample is `open_laptop/val/episode_0000441`, extracted without modification from `data/open_laptop/val-000.tar`. At extraction, the 17,367,040-byte shard digest was `cab9a9b3728861159f3b47a61cdb6d86f9191936d5a0bae14f6fab85957de29d`, exactly matching the official release checksum. The verified shard itself is omitted from this compact GitHub package; attribution and license text remain in `raw/CITATION.cff` and `raw/LICENSE`.

The subset intentionally excludes meshes, textures, robot descriptions, simulator code, model weights, and images. Those third-party materials retain their original terms; see `raw/THIRD_PARTY_NOTICES.md`.
