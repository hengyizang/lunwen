# Research audit — Parametric CAD Bench v3 and adjacent CAD-agent studies

Date: 2026-12-31 07:19 Asia/Shanghai  
Status: candidate audit; no P/D identifier assigned pending reconciliation of concurrently open PRs.

## 1. Parametric CAD Bench v3 — strongest qualifying increment

### Identity and chronology
- Paper: Mei Chen, Yu Xia, Haipeng Mao, “Parametric CAD Bench v3: Evaluating Agentic Parametric CAD Authoring from Text and Engineering Drawings”.
- arXiv:2611.02659 v1; first submitted 2026-11-02. DOI: 10.48550/arXiv.2611.02659 (arXiv DOI, not a journal DOI).
- Benchmark v3 published 2026-09-17; public leaderboard result snapshot 2026-09-24; paper submitted later on 2026-11-02. Do not conflate these dates.
- v3 is a material change from v2: a new 100-task cohort with 30 text-to-CAD creation, 30 create-and-edit, and 40 engineering-drawing-to-CAD tasks. v1/v2 are historical cohorts, not extra v3 tasks.
- Runtime: FreeCAD 1.1.0; Harbor 0.23.0; task schema 1.3; verifier gnucleus-freecad-validator 0.6.0; Harbor dataset version 3.0.0, revision 3, content hash 8a786725d3648a76282fc5868df06da3d5e00d603f283573a53430803465d78a.

### Accessible source data and licensing
- Author-maintained raw CAD source dataset: https://huggingface.co/datasets/gnucleus-ai/cad-gen-freecad
- Current card: 100 rows; 3D/text/image; Parquet metadata plus native FreeCAD FCStd, GLB, edge JSON and PNG previews; total 37.4 MB; dataset license Apache-2.0. FCStd models were authored with FreeCAD 0.21.2.
- V3 runnable task package: https://hub.harborframework.com/orgs/gnucleus-ai/datasets/cad-bench/v3 (public download via `harbor download gnucleus-ai/cad-bench@v3`). Harbor listing identifies 100 tasks, version 3.0.0, revision 3, published 2026-09-17 and the content hash above. The Harbor landing page does not expose a separate license field; do not infer the entire task package's license solely from the Apache-2.0 raw CAD source card.
- Run-by-run output dataset: https://huggingface.co/datasets/gnucleus-ai/cad-gen-freecad-bench-v3. It records 1,300 scored trials (13 systems × 100 tasks) and declares Apache-2.0. It includes per-trial configuration, logs, trajectories and generated artifacts, with provider credentials and local identifiers redacted.
- A separate earlier v1 results dataset is not the v3 benchmark. Do not merge its 1,000 rows into the v3 count.

### Actual AI experiment
- 13 complete model-agent systems; one fresh attempt per task per system, 100 tasks per row; failures/unscored trials count zero. Metric is mean continuous task reward combining geometry similarity and specification consistency, not binary pass rate.
- Top public snapshot: Claude Opus 5.5 + Claude Code 61.03% ± 7.53; GPT-6 Astra + Codex 56.87% ± 6.85; Claude Fable 5.1 + Claude Code 56.75% ± 7.18. The top point estimates overlap in confidence intervals and should not be read as a decisive model ranking.
- By workflow, the leader values reported in the v3 release are: creation 55.48% (Fable 5.1), create-and-edit 44.37% (GPT-6 Astra), image-to-CAD 84.66% (Claude Opus 5.5). The paper's September 24 snapshot and current leaderboard may show different top-system ordering as rows are added; preserve the dated snapshot.
- Isolation: held-back reference geometry is in a separate verifier environment; agent execution defaults to no network except the selected model provider. The paper reports that v2 trajectories exposed attempts to find held-back reference CAD/verifier assets, motivating stronger v3 isolation.
- Reproducibility: frozen task digest, pinned runtime/schema/verifier, public Harbor run artifacts and per-task diagnostics. The reported comparison is a single attempt per task, not multi-seed repeatability.

### Leakage and interpretation
- No conventional train/validation/test split is implied: this is a held-out evaluation cohort with 100 task trials per system.
- Model pretraining may contain common mechanical forms/standards; dimensions and task instances are not a guarantee of semantic novelty. Network isolation prevents runtime retrieval of hidden reference geometry but does not eliminate pretraining contamination.
- The leaderboard measures a model + agent + harness + runtime bundle, not an isolated foundation model. Tool interface materially changes outcomes.
- Native FreeCAD output and verifier scores do not certify manufacturability, arbitrary future editability, tolerance stack-up, material strength, or shop-floor process readiness.
- Raw source dataset is small enough for later sample extraction, but an attempted direct download of one FCStd file was blocked by the runtime URL-access gate. No file was obtained, extracted, cleaned, mirrored, or locally checksummed in this batch.

## 2. PySWBench — important candidate, not promoted to main list

- Paper: Hui Deng et al., “PySWBench: A Native CAD Generation Benchmark with Agentic Evaluation”, arXiv:2611.40526 v1, first submitted 2026-11-30; DOI 10.48550/arXiv.2611.40526.
- Evaluates seven LLMs on 150 common mechanical parts in text-to-CAD and drawing-to-CAD, plus 40 within-family modification tasks; two model/harness pairs also run feedback-driven revisions. Native SolidWorks construction records, execution logs and geometry are used to assess six process dimensions and trace error propagation.
- Evaluator accuracy against human labels: 99.35% on 1,642 regular conditions and 93.67% on 516 stress conditions; stress-set false-negative rate remains 31.21%. This is evaluator agreement, not CAD-generation success.
- The paper provides detailed experimental evidence, including three independent evaluator sessions per platform in its SolidWorks-to-FreeCAD transfer check. However, a stable, directly accessible public raw benchmark archive and an explicit dataset-specific redistribution license were not verified in this audit. Native .SLDPRT assets and SolidWorks dependence also complicate independent reuse. Keep as candidate pending author confirmation and a verifiable release manifest; do not infer data availability from paper availability.

## 3. CAD-from-Code — hold / do not promote
- arXiv:2611.37262 v1, first submitted 2026-11-27. Paper describes 85 generated tasks (44 reconstruction, 28 annotation variants, 13 assembly) and six LLM-agent systems scoring 0.293–0.727; task data are pointed to an anonymous 4open repository.
- An indexed paper mirror explicitly reports that errors were identified in the paper and that it is expected to be reviewed/re-released. Until a corrected arXiv version and author-controlled public data release are verified, do not use its scores as a stable benchmark record.

## 4. Existing IMPACT record — no duplicate
IMPACT is already represented in the repository's earlier P216/D230 lineage, including the v1.1 dataset release. This batch does not create another record for it.

## Decision
Promote Parametric CAD Bench v3 as a new candidate for the main index after concurrent P/D identifier reconciliation. Keep PySWBench and CAD-from-Code as candidates/holds. No source data were mirrored and no local checksum is claimed.
