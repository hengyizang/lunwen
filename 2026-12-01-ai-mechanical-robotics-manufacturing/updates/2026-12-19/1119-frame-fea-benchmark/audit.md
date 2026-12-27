# P266 / D477 — FRAME: FEA interpretation and optimization benchmark

Checked: 2026-12-19 (Asia/Shanghai)

## Decision
Add one paper record (P266) and one associated benchmark-data record (D477). This is a new, peer-reviewed, first-published 2026-12-15 work and a publicly accessible author-maintained dataset release. The dataset has no separately stated repository license in the checked repository snapshot; therefore this record preserves the official access route but does not authorize redistribution or mirroring.

## Paper identity and dates
- Guru, M.K. et al., “FRAME: finite element reasoning and AI-agent model engine for generative physics understanding benchmark and fine-tuning”.
- npj Computational Materials, Article in Press.
- DOI: https://doi.org/10.1038/s41524-026-02387-1
- Received 2026-05-28; accepted 2026-10-15; first published online 2026-12-15.
- Publisher marks article CC BY 4.0. This article-level license must not be assumed to license the separate dataset repository or third-party source-paper figures.

## Actual AI experiments
FRAME pairs FEA study context and result figures with two targets: (1) physical-behaviour explanation and (2) source-grounded optimization strategy. The authors evaluate six general-purpose multimodal models and three open VLMs, with three open models also fine-tuned:
- GPT-5.1 general-purpose model: LLM-as-judge 4.732/5 for problem understanding and 4.320/5 for optimization strategy.
- Pixtral-12B fine-tuning: optimization-strategy judge score 1.986 → 3.799; SCALE factual coverage 0.153 → 0.272.
- Qwen3-VL-8B and LLaVA-OneVision are also fine-tuned; gains are task/model dependent rather than universal.
- Three independent LLM judge families and three stochastic reference draws are used in sensitivity analysis.
- Three domain experts audit a random paper-level sample; 90.0% of ratings are 4 or 5, mean Gwet AC2 0.91. This audits sampled reference quality, not all 4,363 labels.

## Data and version
- Official author repository: https://github.com/mahishguru/FRAME_v1
- Observed repository commit: 7bf884704bcf2ede18f1f5a248a7c5c745b502cd.
- Official files: FRAME_Benchmark_Dataset/FRAME_input_keys.json and FRAME_output_keys.json; paired CSV exports are described in repository README.
- 4,363 structured datapoints; each keyed by normalized source-paper DOI. Input fields cover system/material, boundary conditions, objectives and constraints; outputs cover physical behaviour and optimization strategy.
- Source corpus: authors report approximately 18,000 candidate records, approximately 12,000 ingested records, filtered down to 4,363 FE-relevant paper-level datapoints. These are literature-derived annotations, not 4,363 independent physical experiments.
- Engineering domains include manufacturing (36.0%), automotive (30.1%), biomechanics (10.3%), civil/construction (9.9%), aerospace (8.9%) and geology (4.7%).
- Held-out evaluation: 655 cases. The paper says the split is at source-paper level: each source paper, retained figures, extracted input keys and reference outputs are assigned wholly to train or test. This avoids same-paper visual/text leakage across train/test. Do not reinterpret the 65 cases as a random row split.
- Data first public date: no independent dataset release date or semantic dataset version is stated. Record the paper's first-publication date separately; it is not asserted to be the dataset's first release date.

## License and redistribution
- Article: CC BY 4.0 (publisher).
- Dataset repository: no separate LICENSE file was present at the checked repository root; repository README says dataset and evaluation code are released for academic research but does not provide a complete SPDX license grant. Treat dataset rights as unspecified / obtain author clarification before redistribution.
- Third-party papers and figures underpinning the literature-mined corpus may have separate rights. Do not mirror source-paper PDFs/figures.
- This run did not download or repackage the dataset, and did not calculate a local SHA-256. Official author repository is retained as the access route.

## Reproducibility and caveats
- The author repository provides data-structuring, fine-tuning, inference and metric code; fine-tuning is described for Pixtral-12B, Qwen3-VL-8B and LLaVA-OneVision.
- Training and inference scripts, prompts, image manifests, output results and metric pipeline are listed in the official README.
- Exact per-file byte sizes and a separately versioned immutable dataset release were not independently verified in this run.
- The benchmark references are extracted/structured from papers with LLM assistance and expert review on a sample; outputs should be checked against the cited source paper before treating them as engineering truth.
- The held-out test has 655 paper-level cases. Small domain classes (some fewer than 30 cases) have wide uncertainty.
- Automatic metrics correlate imperfectly with expert ratings: significant association is strongest for completeness, not all correctness/faithfulness dimensions. Do not use judge scores alone as proof of safe engineering redesign.
- FRAME interprets reported FEA results; it does not run a new solver or validate a proposed design.

## Exclusion decisions this round
- PySWBench (arXiv:2611.40526, v1 2026-11-30): strong native-SolidWorks experiment on 150 parts plus 40 modification tasks; however, the paper does not identify an independently downloadable complete benchmark dataset with a separate license, and full SolidWorks-native assets depend on proprietary software. Keep as high-priority candidate, not a D record.
- CADeau (arXiv:2612.10754, v1 2026-12-07): 136,132 rendered CAD instances and strong Qwen2.5-3B-Instruct results, but the paper explicitly says its newly rendered dataset and code will be released upon peer-reviewed publication. Not yet publicly downloadable as a complete dataset; do not register as an accessible dataset yet.
- CADAgentBench is already present as P263/D475 and is not duplicated.


## 2026-12-28 quantitative correction
The publisher-hosted full-text PDF specifies `test_size=0.15` on unique source-paper identifiers and states that, after excluding problematic held-out cases, the evaluation partition contains **655 cases** (for each response mode), not 65. The earlier 65 figure was a transcription error and is corrected here and in the README/datasets.csv row. This is 655 benchmark prompts per output task; it does not mean 655 independent physical FEA experiments. Source: https://www.nature.com/articles/s41524-026-02387-1_reference.pdf (Data split section).
