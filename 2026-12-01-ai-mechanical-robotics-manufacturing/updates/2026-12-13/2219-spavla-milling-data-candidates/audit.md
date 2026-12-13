# Candidate audit — SpaVLA / ManiSpatial-565K and milling-force reproducibility bundle

Date: 2026-12-13 (Asia/Shanghai)
Status: candidate-only; no P/D identifiers assigned and no core-index change.

## A. SpaVLA and ManiSpatial-565K

### Primary publication and chronology
- Bin Wang et al., *SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation*.
- arXiv:2612.11628v1, first submitted 2026-12-07 18:25:25 UTC (not a journal publication); arXiv-issued DOI: 10.48550/arXiv.2612.11628.
- Primary full text: https://arxiv.org/abs/2612.11628

### Actual AI experiments
- SpaVLA uses Qwen3-VL with VGGT geometry features, frozen DINOv2 scene features and a flow-based action expert; progressive spatial-QA then action adaptation and joint spatial/action fine-tuning.
- ManiSpatial-565K: 565,305 trajectory-aligned spatial QA pairs from 54,000 Bridge V2, Fractal and DROID demonstrations: 251,057 manipulation QA and 314,248 scene QA.
- SimplerEnv-Spatial: 20 tasks; 1,440 trials per model across three seeds. Reported 65.6% task success versus 37.3% for strongest adapted baseline InternVLA-M1. Google Robot VM 83.1%; spatial understanding MMSI 48.6%, MindCube 95.1%.
- Real robot: Franka Research 3, three RealSense D435i cameras; all models trained on 1.2 h real-robot data. SpaVLA success: in-domain 94.4% (18 trials), rearranged ordinal layout 83.3% (18), relocated destinations >20 cm 68.8% (16), changed lighting 56.3% (16). Baselines π0.5 / InstructVLA were 55.6/66.7, 44.4/55.6, 0/0, and 31.3/25.0 respectively.
- The paper reports human audit acceptance 93.5% on 1,406 QA pairs; DROID depth-reference directional agreement 97.3% on 24,970 judgments.

### Data lineage, access, and licensing gate
- ManiSpatial is derived from Bridge V2 (21,025 demos), Fractal (29,047), DROID (3,928); its spatial annotations are newly generated, not a new raw sensor collection.
- Paper gives dataset statistics and resource links, but this audit did not verify an official downloadable ManiSpatial archive, immutable release/version, dataset-specific license, or per-file checksums. Original source datasets retain their own terms; those terms do not automatically license derived annotations or redistribution.
- Therefore this is NOT admitted as an open dataset entry yet. No raw data or representative subset downloaded or redistributed.

### Split/leakage and reproducibility
- The 54,000 demonstrations are the unit of source lineage. All frames, scene graphs and QA derived from one demonstration must remain in one split. Split manifests for ManiSpatial itself were not verified.
- SimplerEnv-Spatial's 20 tasks are a benchmark, not the same thing as a held-out source-demonstration split. Authors state no model is trained on SimplerEnv-Spatial tasks.
- Real-robot comparison uses only 16–18 trials per condition and 1.2 hours training data; uncertainty intervals and repeated-run seeds for the physical trials are not stated in the cited table. Treat as small-sample evidence.
- Appendix reports geometry consistency limitations: median cross-view object-pair distance discrepancy 2.0 cm; support-surface relative discrepancy 27.9%; distance-order agreement 83.2% overall and 60.2% for low-separation pairs. Metric QA should be filtered by uncertainty margin.
- Reproduction would require source dataset versions, annotation pipeline/tool versions, prompt/model snapshots, split manifest, model checkpoint and exact benchmark task configuration.

## B. Measured milling-force and tool-wear reproducibility bundle

### Official dataset record
- Yuhong Du, Mendeley Data V1, published 2026-11-17, DOI 10.17632/tczdvdhtvh.1.
- Official record: https://data.mendeley.com/datasets/tczdvdhtvh/1
- License shown on record: CC BY 4.0.
- Record describes measured force/tool-wear records for tools T01–T03 and pilot P01, signal-condition studies, derived public-benchmark features/predictions, saved model checkpoints, coded expert ratings, cost inputs, decision diagnostics and reproducibility code.
- Download listing shows 13 parts for 01_Data.zip (12 × 477 MB plus 38.7 MB) and 3 parts for 02_Code_and_results.zip (477 MB, 477 MB, 314 MB), plus FILE_DESCRIPTIONS.csv, parts_manifest.json, PUBLIC_DATA_LINKS.txt, README_SPLIT.txt and SHA256SUMS.txt. Two ZIP files share one extraction root.
- The description says public raw benchmark datasets are obtained from linked original repositories. The dataset's own CC BY 4.0 record should not be treated as overriding upstream terms for those source datasets.

### AI-experiment admission status
- The official metadata says saved model checkpoints and derived predictions exist, but the accessible publisher metadata inspected in this run did not identify the exact model roster, target tasks, benchmark scores, evaluation units, or held-out split. No linked peer-reviewed paper/DOI with those details was independently established.
- Hence this is a high-priority reproducibility-data candidate, NOT a main-list entry yet. Do not infer an AI experiment solely from the presence of checkpoints/predictions.

### Reproducibility and integrity
- Dataset record says data dictionary, SHA-256 checksums and numerical verification reports are included. These are publisher-declared; this run did not download the multi-GB archives or locally recompute any checksum.
- Exact counts/units for T01–T03/P01, sensor rates, tool/operation split and train/validation/test boundaries remain to be confirmed from the downloadable metadata and original paper.
- No files were downloaded, extracted, cleaned, mirrored or redistributed in this run.

## C. Smart-manufacturing IIoT cross-check
- Lucas-Estañ et al., *Open Industrial IoT Datasets for Smart Manufacturing Systems*, arXiv:2612.16578 v1 submitted 2026-12-10; related journal DOI 10.1016/j.iot.2026.102189.
- Six simulated whole-plant datasets cover 24-hour production cycles, IIoT messages plus spatial/operational context, AGV-number variants and AGV failure scenarios; digital model and message-generation/logging extensions are described.
- The paper demonstrates traffic-pattern reproduction and event/communication causal analysis, but the inspected full text/abstract did not establish a trained AI model with a quantitative held-out benchmark. Preprint is CC BY-NC-ND 4.0; dataset-specific license and exact archive size/version still need primary data-page verification.
- This is valuable smart-manufacturing data infrastructure, but it fails the user's explicit actual-AI-experiment gate. It remains candidate-only and should not receive a P/D ID.

## Decision
- New formal P/D entries: 0.
- Core index changed: no.
- Candidate audit only. No data redistribution, no local SHA-256 calculation, and no claims of parallel sub-agent execution.
