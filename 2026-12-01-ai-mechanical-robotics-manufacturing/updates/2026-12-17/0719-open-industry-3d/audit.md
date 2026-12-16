# P266 / D477 — Open-Industry 3D anomaly benchmark audit

Date: 2026-12-17 (Asia/Shanghai)
Decision: include as a metadata-only dataset record; do not mirror source files.

## Primary research
- Paper: *Open-Set Supervised 3D Anomaly Detection: An Industrial Dataset and a Generalisable Framework for Unknown Defects*
- arXiv: 2604.01171
- First submission: 2026-04-01 (v1); current reviewed version: v3, 2026-11-13.
- DOI: 10.48550/arXiv.2604.01171 (arXiv-issued DOI; not a journal DOI).
- Full text: https://arxiv.org/html/2604.01171v3

## Dataset identity and scope
Open-Industry is a distinct dataset introduced by the 2026 paper. Do not conflate it with IEC3D-AD, which is a separate 2025 dataset but is hosted in the same author Hugging Face repository.
- 20 categories of real industrial components.
- 2,400 point clouds total: 1,500 normal + 900 anomalous.
- Per category: 100 normal + 60 anomalous.
- Five process-induced defect types: convex, concave, scratch, scar, deformation.
- Approximately 90,000 points per point cloud on average.
- Mean anomalous-point ratio: 1.20% (reported range 0.51–2.64%).
- Acquisition: two CCD cameras, structured-light projector, 360-degree automatic turntable; multi-view registration, denoising, resampling and manual defect annotation.

## AI experiments
Open3D-AD models normal and anomalous feature distributions using multi-scale FPFH features, synthesized anomalies and a correspondence-distribution subsampling step. Baselines include adapted DevNet and DRA using Point Transformer encoders initialized with PointMAE or PointBERT weights.
- 5 known anomaly samples per class: 84.39% object AUROC / 70.52% point AUROC.
- 10 known anomaly samples per class: 82.74% object AUROC / 76.29% point AUROC.
- Five-fold cross-validation is reported.
- Ablation at 5-shot: identity sampling 80.10/67.43; proposed correspondence-distribution subsampling 84.39/70.52 (O-AUROC/P-AUROC).

## Split and leakage audit
The task is open-set: train on normal samples plus a small number of known anomalies from seen defect categories; test on unseen anomaly categories. The paper reports five-fold CV but the main text does not clearly establish that folds are grouped by independent physical part, production lot, or acquisition session. Potential leakage remains if multiple scans of the same physical component or near-duplicate components cross folds. Reproduction should group by part identity/lot/session before folds, freeze seen/unseen defect types, and report per-category metrics. Do not describe this as proven cross-factory or cross-production-line generalization.

## Data access, version and licensing
- Official dataset page: https://huggingface.co/datasets/HanzheL/open-industry
- Current page lists 8.14 GB for the combined repository containing two papers' data; this is not the Open-Industry-only size.
- HF page requires login and agreement to share account information before files are accessible.
- HF metadata declares cc-by-nc-nd-4.0. Dataset card text separately says research-purpose redistribution/modification is authorized. These statements conflict; use the stricter NC-ND interpretation pending explicit clarification from the authors.
- No immutable commit/version or dataset first-release date was verified. Paper first-submission date is not a substitute for dataset release date.
- No files were downloaded, modified, redistributed, or hashed in this run.

## Scope and caveats
The older IEC3D-AD paper is arXiv:2511.03267 (first submitted 2025-11-05) and has a separate IEEE early-access record, DOI 10.1109/TCSVT.2026.3723149, published 2026-08-12. It is not the new Open-Industry dataset and is not counted in the 2,400 samples above. The author HF repository combines both datasets; its total storage must not be attributed to either dataset alone.
