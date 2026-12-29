# Source log — Workflow-CAD-Bench and adjacent FEM benchmark

Audit date: 2026-12-29 (Asia/Shanghai)

## Workflow-CAD-Bench (primary candidate)
1. arXiv paper, *Mining and Simulating Engineer Workflows for Agentic CAD Modeling*, arXiv:2611.38444, first posted 2026-11-28; current page identifies v2: https://arxiv.org/abs/2611.38444
2. Hugging Face dataset card, files, row count, size, licence, split and usage notes: https://huggingface.co/datasets/fansunqi/Workflow-CAD-Bench
3. Author code/evaluator repository (reproducibility details): https://github.com/workflowcad/Workflow-CAD

## Adjacent watchlist: GeoFEM-Bench
Youwai et al., *GeoFEM-Bench: benchmarking AI agents on geotechnical finite element analysis*, arXiv:2612.09252, first posted 2026-12-05/06 (paper front matter says Dec 6): https://arxiv.org/abs/2612.09252

Paper reports v0.2.1, 54 tasks and 96 scored quantities. One blind run used Claude Opus 5.5 driving Tellus3D via MCP: score 0.79 over all tasks and 0.97 over 44 answered tasks; 10 timeouts. The bootstrap interval reflects task-sampling uncertainty, not repeated-run variance. Paper states benchmark, graders, oracle, task data, run records and scripts are MIT licensed: https://github.com/Sompote/GeoFEM-Bench

Keep in a geotechnical/civil engineering watchlist unless the project's scope is explicitly broadened. This is one agent/program run, not a multi-agent comparative benchmark.

## Excluded as already recorded / overlap
- CADAgentBench is already present in existing repository audits (including PR #428); not duplicated.
- ATLAS-Mechanical-Engineering is already present in PR #432; not duplicated.
- DeepJEB++ has a v1.2 reproducibility-artifact update on its official HF card, but this audit did not validate a new AI experiment or pin an immutable artifact revision; no new entry created.
