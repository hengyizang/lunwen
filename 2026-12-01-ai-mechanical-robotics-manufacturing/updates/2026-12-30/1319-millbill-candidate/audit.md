# MillBill: A Machining Agent with Geometric Feedback — candidate audit

Audit date: 2026-12-30 (Asia/Shanghai)

## Identity and dates
- Paper: Gennadii Savrasov, Artem Slavin, Soslan Kabisov, Andrey Kuznetsov, Anton Konushin, Dmitrii Zhemchuzhnikov, “MillBill: A Machining Agent with Geometric Feedback”.
- arXiv: 2611.22565v2; first public submission 2026-11-17 UTC; v2 dated 2026-11-18. DOI: 10.48550/arXiv.2611.22565 (arXiv DOI, not a journal DOI).
- Treat the work as a preprint; no peer-reviewed publication verified in this audit.

## Dataset and access
- Author-linked Hugging Face dataset: https://huggingface.co/datasets/kulibinai/millbill
- It contains 4,294 milling-stock records/files: 1,396 turned and 2,898 prismatic. The source CAD STEP part files are not included; each task must pair the relevant externally hosted GrabCAD part STEP file with a stock and workpiece material.
- Units are millimetres. HF card states the source parts came from GrabCAD Community Library.
- Paper benchmark: stratified 100-part draw, seed 2026: ten turned-stock parts, ten from each of eight prismatic stock kinds, then ten additional candidates. Near-duplicate shapes were filtered at candidate construction; the paper describes 112 removed candidates.
- HF page currently exposes a single train split with 4.29k rows; it is a stock collection, not a 4,294-item fully self-contained STEP benchmark.

## AI experiment
- MillBill uses Qwen3.8-27B FP8 on four NVIDIA H100 80 GB GPUs, with a geometric/CAM harness generating toolpaths, simulating material removal and returning feature-level deviation feedback. The LLM proposes operations, tools and cutting parameters rather than computing coordinates.
- On the 100-part benchmark at tolerance 0.1 mm, Acc_tau (mean fraction of target surface area within tolerance) = 97.4%, gouged area = 0.54%, excess area = 2.1%; 100/100 parts scored.
- Comparators: GPT-6 Astra code-writing agent 94.3% Acc_tau (99/100 scored), Claude Opus 5.5 83.0% (100/100), CNC-Net 42.3% (99/100). The Qwen3.8-27B code-writing baseline scored 7.9% on 82/100.
- Important attribution caveat: authors report the initial plan without the model already reaches 97.0%; most gain comes from the geometric harness, so do not attribute the full 97.4% to LLM reasoning alone.
- All G-code programs are simulated; this is not a physical CNC machining trial. The benchmark is indexed 3-axis machining and does not establish five-axis, workholding, thread or surface-finish performance.

## Reproducibility and leakage/rights
- Code: https://github.com/kulibinai/millbill
- Benchmark selection manifest is identified by authors as dataset/evaluation.json in the code repository; paper uses random seed 2026.
- Same simulator/scoring code is used for the reported G-code comparisons, but frontier agents and MillBill have asymmetric feedback/budget conditions. The Qwen code-writing baseline is not directly equivalent to the MillBill agent.
- 100 benchmark parts are drawn from a larger 4,294-stock collection. The source STEP geometries remain on GrabCAD and their individual asset terms may differ. The HF dataset page does not establish a blanket licence permitting redistribution of all source assets or derivative stock files. No uniform open licence is assumed.
- No data downloaded, mirrored, or rehosted in this audit. No checksum claimed.
- Candidate-only: retain official links and do not assign a formal P/D identifier or add to the main index until per-asset provenance/rights and complete reproducibility of source STEP inputs are resolved.

## Primary sources
- arXiv record: https://arxiv.org/abs/2611.22565
- Author-linked HF dataset: https://huggingface.co/datasets/kulibinai/millbill
- Author code: https://github.com/kulibinai/millbill
- Supplementary paper details: https://arxiv.org/pdf/2611.22565
