# PySWBench candidate audit — 2026-12-28

## Decision
Candidate only; do not assign a formal P/D identifier and do not mirror any CAD assets. This is a newly surfaced, high-value mechanical-CAD AI benchmark, but the current evidence does not establish an openly downloadable benchmark package or a dataset-specific redistribution licence.

## Primary record and dates
- Hui Deng, Sicheng He, Jintao Li, Chen Zhang, Peiji Li, Shui Yu, Yun Li, “PySWBench: A Native CAD Generation Benchmark with Agentic Evaluation.”
- arXiv:2611.40526v1, first submitted 2026-11-30 06:05 UTC. This is the first-public date, not the crawl date of later aggregators.
- arXiv DOI: 10.48550/arXiv.2611.40526 (archive DOI, not a journal DOI).
- The surfaced paper metadata identifies UESTC and i4AI affiliations. No peer-reviewed venue record was established in this audit.
- arXiv paper metadata indicates CC BY 4.0 for the manuscript. This must not be treated as a licence for source SolidWorks parts, drawings, CAD assets, or the benchmark package.

## Actual AI experiments
- Tasks: Text2CAD and Drawing2CAD for the same 150 common mechanical parts; within-family modification on 40 paired initial/target parts; an agentic revision study on 40 harder Text2CAD tasks, with at most three build attempts per task including failed attempts.
- Models: seven LLMs; two models also evaluated with two agent harnesses. The evaluation agent is DeepSeek-V4.1-Flash.
- Native CAD evidence: PySW extracts feature trees, sketch dimensions, feature parameters/dependencies, edit-mode views and drawings from native SolidWorks .SLDPRT parts. Generated programs execute in SolidWorks. The evaluator combines code, execution logs, native model and geometry measurements to verify per-task checklists for structure, counts, dimensions, spatial relationships and connectivity.
- Reported leading requirement satisfaction: Claude Opus 5 — 85.87% Text2CAD, 62.22% Drawing2CAD, 88.34% Modification. These are requirement-satisfaction metrics, not manufacturing certification.
- Drawing tasks are consistently harder than text tasks. DeepSeek-V4.1-Flash has 77.33% Drawing2CAD execution success but only 33.75% requirement satisfaction.
- Feedback revision: DeepSeek-V4.1-Flash + DeepSeek Harness improves requirement satisfaction by 46.99 percentage points to 78.48%; GPT-5.6-Sol + Codex CLI improves by 42.08 points to 79.60%. In 27.8% of GPT-5.6-Sol/Codex revisions, at least one defect was fixed while another was introduced.
- Evaluator validation against human annotations: regular set 84 candidates / 1,642 conditions, SolidWorks accuracy 99.35%, Cohen’s kappa 0.850; high-difficulty stress set 23 candidates / 516 conditions, accuracy 93.67%, kappa 0.762, false-negative rate 31.21%. Three independent evaluator sessions per candidate/platform. The stress-set miss rate is material and must accompany headline accuracy.

## Data provenance, availability and licence
- Source assets are recovered from native SolidWorks parts; the paper describes a pipeline but this audit did not establish a canonical, publicly downloadable PySWBench dataset release, immutable version, data DOI, complete file manifest, or dataset licence.
- The paper manuscript’s CC BY 4.0 does not license upstream CAD assets or third-party engineering drawings by implication.
- SolidWorks is a commercial dependency in the reported native evaluation workflow. The appendix reports a FreeCAD evaluator-transfer experiment using translated candidate programs, the same checklists and human annotations; this is not proof that the full benchmark dataset/runtime is already available as a free standalone package.
- Therefore raw data access, exact file count/bytes, dataset version, data redistribution permission and local checksums remain unverified. No data were downloaded, extracted, cleaned or mirrored; no SHA-256 was computed.

## Split / leakage / reproducibility audit
- The benchmark is an evaluation suite, not a conventional supervised train/test corpus. The same 150 parts are used to define both text and drawing modalities; these are paired task views, not independent samples.
- 40 agentic-revision tasks are selected from the 150 Text2CAD tasks. Results from those tasks must not be presented as independent held-out generalization.
- 40 modification tasks are within-family initial/target pairs; family-level separation is not documented as a train/test protocol.
- Public/private split is not established in this paper audit. Do not conflate this benchmark with CADAgentBench's 200 public + 401 private task design.
- For any future training or tuning, group by source part and design family; all modalities, drawings, native models, recovered programs and revisions derived from a part must remain in one partition. Keep evaluator prompts/checklists and reference CAD models outside agent-visible inputs.
- Evaluator accuracy is condition-level, not part-level or robot/production success. The high-difficulty 31.21% false-negative rate means an apparently passing CAD output can still violate requirements.

## Recommendation
Keep as a high-priority candidate for follow-up. Promote only after authors provide a stable benchmark download or data DOI, full manifest/version, task-family provenance, and explicit rights for the source CAD/drawing assets. If only the evaluator code is released, catalogue it separately from the benchmark data.
