# Audit — AI × Mechanical Engineering

Date: 2026-12-23 02:19 Asia/Shanghai  
Decision: candidate-only; no P/D identifiers.

## A. Glass/epoxy microstructure-informed vibration surrogate data

Official record: Mendeley Data, [V1](https://data.mendeley.com/datasets/h9kzj9k32w/1), DOI 10.17632/h9kzj9k32w.1, published 2026-12-11, contributor Pranshu Grover, University of Duisburg-Essen, CC BY 4.0.

Publisher dataset description explicitly names:
- finite-element homogenisation of random glass/epoxy fibre cells;
- CNN and U-Net surrogates;
- laminated-plate vibration model;
- Monte Carlo natural-frequency analysis;
- `code.zip` 3.74 MB, including Python package, scripts, tests, ANSYS input, result tables and figures;
- `data.zip` 975 MB, including HDF5 generated datasets and trained models.

What is still missing for main-list admission:
- paired article's DOI and first-publication date;
- number and unit of independent microstructure cells / laminate cases / FE runs;
- train/validation/test partition and whether microstructure seeds or laminate configurations are grouped;
- numerical CNN/U-Net test metrics against FE or experimental targets;
- evidence that code and data archives are mutually version-matched and fully runnable;
- checksum of downloaded source files.

Leakage risks to audit when the archive is obtained: random pixel/patch split from the same microstructure; repeated FE realisations of one stochastic fibre cell across splits; plate-level frequencies derived from a homogenised cell already present in training; Monte Carlo samples treated as independent observations despite sharing the same trained surrogate. The dataset page does not provide enough metadata to resolve these risks.

## B. Symmetry-aware agentic mechanical metamaterial discovery

Paper: An, B. et al., *Agentic Discovery of Mechanical Metamaterials via Symmetry-aware Spline Representations*, arXiv:2612.03403v1. First submitted 2026-12-02 08:33:57 UTC. DOI: 10.48550/arXiv.2612.03403 (arXiv DOI, not a journal DOI).

Verified from the arXiv full text:
- Periodic tensor-product cubic B-splines use a 20 × 20 control-coefficient grid.
- AI agent chooses among retrieval, coefficient-based geometry perturbation and topology optimisation.
- Candidate structures are geometrically screened and evaluated by FE periodic homogenisation at 480 × 480 resolution under plane-stress assumptions.
- Initial screened atlas: 868,348 unit-cell records (supplementary-material search result).
- Agent-driven additions: 13,592 validated records, including 1,169 in target region R1.
- Atlas covers all 17 two-dimensional plane groups.
- In component-level beam refinement, 10 unit-cell locations were replaced; displacement NRMSE fell from 15.59% to 8.96%, with 301 points along the beam midline.
- The authors explicitly note future work is needed in quantitative benchmarking of autonomous exploration, experimental characterisation, and extension to 3-D/multiphysics.

Interpretation: this is an AI-driven design/search workflow with FE verification, not a standard supervised-learning held-out test. The reported NRMSE is one component design before/after refinement, not an independent test-set score. Avoid describing it as a generalisation benchmark.

Data/licence audit: supplementary material describes an interactive HTML atlas and supporting data; search-indexed supplement states the initial screened records and agent-added records. A standalone versioned dataset archive and explicit dataset redistribution licence were not verified. The cited 2025 wallpaper-group dataset is background/initial resource, not the 2026 agent-generated increment. Do not conflate the 868,348 screened records with the 13,592 newly added records.

## C. Vehicle vibroacoustic FE transfer learning

Paper: Cram, S.; Luegmair, M.; Yu, J.; Maeder, M.; Marburg, S. DOI 10.1016/j.engappai.2026.116546. TUM research record reports publication 2026-12-15, Engineering Applications of Artificial Intelligence 186, article 116546.

Experiment: frequency-domain mechanical point admittances from real vehicle development FE simulations; neural network pretrained on vehicle A, transferred to vehicle B with significantly fewer target-vehicle simulations. This is relevant to FE surrogate sample efficiency.

Not eligible as open-data catalogue entry: no public raw data, data version, scale, licence or detailed split/metric evidence was located in the official institution record. The real production FE data may be confidential.

## D. Decomposition-based PINNs for nearly incompressible elasticity

Paper: Dick, J. et al., DOI 10.1137/25M1817601, SIAM Journal on Scientific Computing 48(6). Publisher history: submitted 2025-11-13, accepted 2026-06-17, published online 2026-11-13. Do not confuse December issue assignment with first online date.

AI experiment: decomposition-based PINN compared with standard PINNs for forward/inverse linear elasticity; constant, variable and parametric Lamé coefficients; publisher says solution accuracy and parameter recovery improve in nearly incompressible settings. SIAM reproducibility badge and supplementary `decomposition-main.zip` (733.02 KB) plus code repository are available.

Not eligible as a new raw-data record: no independent dataset DOI/version/explicit data licence or count/unit manifest verified. The ZIP is a computational reproducibility snapshot, not automatically an openly licensed raw dataset.

## Cross-cutting admission checks
- No future issue date used as first-publication date.
- No dataset is counted as AI evidence without a paired, verifiable model/task and evaluation.
- No paper licence is substituted for a dataset licence.
- No train/test split or metric is inferred when absent.
- No raw files downloaded, transformed, or redistributed; no local checksum generated.
