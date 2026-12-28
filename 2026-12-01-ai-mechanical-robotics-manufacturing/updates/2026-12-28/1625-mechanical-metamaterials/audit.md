# AI × Mechanical Engineering — 2026-12-28 candidate audit

## Scope and disposition

Rotation: AI × mechanical engineering (mechanical metamaterials, inverse design, simulation-guided redesign).

**Disposition:** two high-value research candidates audited; neither is promoted to the formal paper/dataset master indexes in this batch. The required dataset redistribution/licence evidence is incomplete. No source data were copied or redistributed.

## Candidate A — Agentic Discovery of Mechanical Metamaterials via Symmetry-aware Spline Representations

- First public submission: 2026-12-02 08:33:57 UTC; arXiv:2612.03403v1.
- DOI: 10.48550/arXiv.2612.03403 (arXiv/DataCite identifier, not a journal DOI).
- Authors: Bingqian An, Liuchao Jin, Jiacheng Han, Lili Wang, Bin Xu, Falai Chen, Ligang Liu, Xiao-Ming Fu, Xiaoya Zhai.
- Primary source: https://arxiv.org/abs/2612.03403
- Full-text evidence: https://arxiv.org/html/2612.03403 (if HTML rendering is available); arXiv PDF and supplementary material are linked from the record.
- Research focus: agentic discovery of 2D mechanical metamaterials using symmetry-aware periodic B-spline geometry, adaptive data acquisition, topology optimization and finite-element homogenization.

### Actual AI/physics experiment

The agent chooses among retrieving a seed cell, perturbing B-spline coefficients and topology optimization, then validates candidates with finite-element homogenization. The study covers all 17 2D crystallographic plane groups.

Reported evidence:
- 13,592 validated records added by the agent to the structure–property map, including 1,169 in a targeted underrepresented region.
- Bulk-modulus efficiencies of selected structures: 98.6–99.8% of the Hashin–Shtrikman bound.
- Selected shear-modulus efficiencies: up to 98.1% of the Allaire–Kohn directional shear bound.
- At component scale, agent-guided unit-cell replacement reduced normalized displacement RMSE from 15.59% to 8.96%.

These are simulation/finite-element and design outcomes, not a conventional held-out ML benchmark score. The paper describes an adaptive discovery loop; the 13,592 added records must not be treated as an independent test set. Repeated geometry families, seeds and local perturbations can be highly correlated. Any future predictive split should group by parent/skeleton/geometry family and plane group, not randomly split individual generated records.

### Data inventory and provenance

The paper identifies a prior wallpaper-group dataset by Hendriks et al. (2025), with 1,020 geometries and finite-strain mechanical responses including buckling. This is antecedent data and must be dated separately from the 2026 paper.

The supplementary material reports:
- 868,348 unit-cell records passing geometric screening in the screened initial dataset;
- 13,592 agent-added verified records;
- supplementary interactive HTML atlas and supporting data with a download panel for underlying data.

The 13,592 agent-added records are not the full dataset size. The 868,348 figure is a count of screened unit-cell records. The paper does not establish that all 868,348 records are in one openly downloadable, versioned archive.

### Licence, access and reproducibility

- arXiv paper text is openly readable; paper-text licence does not automatically license supplementary datasets or underlying generated geometry.
- The supplementary material exposes an interactive atlas/download interface, but this audit did not verify a dataset-specific licence authorizing redistribution, a stable dataset DOI, an immutable archive version, or checksums for the complete dataset.
- Therefore retain the official arXiv/supplementary entry points only. Do not mirror data, generate a redistributed subset, or assign a formal dataset ID until licence and exact downloadable file inventory are confirmed.
- Reproduction information includes the B-spline representation (20×20 control-coefficient grid in the illustrated p6mm example), symmetry averaging, thresholding at 0.5, periodic-connectivity screening and FE homogenization. Full numerical replication additionally depends on supplementary notes and solver details.

## Candidate B — Autonomous Discovery of Multi-Material Metamaterials With Programmable Multimodal Thermal Responses via Reinforcement Learning

- Publisher first-published date: 2026-10-28 (Early View); later assigned to Advanced Materials 38(70), 14 December 2026. Do not use the issue date as first-publication date.
- DOI: 10.1002/adma.75546.
- Authors: Chenxi Lu, Kewen Pan, Xingran Li, Zhaohui Qiu, Nianyao Chai, Xuehao Gao, Muhammad Aziz, Lin Li, Chao Wei.
- Publisher: https://doi.org/10.1002/adma.75546
- Publisher data availability statement: complete source code, data-generation code, training and test datasets (structural matrices and thermal-deformation data), training and inverse-design code are publicly linked by the publisher at https://github.com/Lucx027/Inverse_design_agent. This URL is a publisher-declared data pointer; repository contents were not used as evidence for paper claims.

### Actual AI/experimental evidence

The paper combines a Transformer encoder with a reinforcement-learning agent and hybrid iterative optimization. It reports data dependency below 10^3 samples, out-of-distribution target thermal-deformation design, manufacturing constraints and experimental validation of fabricated structures. Target behaviours include near-zero, negative and highly anisotropic thermal expansion and multimodal deformation.

The publisher's abstract does not expose enough numeric per-target results to quote a comparative benchmark score in this audit. Treat the <10^3 figure as the authors' stated data dependency, not a claim that the complete released dataset contains fewer than 1,000 rows.

### Data and licensing

- Training/test structural matrices and corresponding thermal-deformation data are stated by the publisher to be publicly available with code.
- Exact row counts, immutable release/version, split unit, file checksums and dataset-specific licence were not established from the publisher page in this pass.
- The article's full text/supporting information may have separate terms. No assumption is made that paper access rights imply data redistribution rights.
- Keep the official publisher and author data pointer; do not mirror or redistribute until the data licence and exact archive are confirmed.

## Related candidate — LLM-Assisted Optimization for Simulation-Based Redesign

- First public submission: 2026-10-29 03:28:30 UTC; arXiv:2610.39275v1.
- DOI: 10.48550/arXiv.2610.39275 (arXiv DOI).
- Authors: Chan-Eui Song, Jeremy J. Michalek, Christopher McComb.
- Paper: https://arxiv.org/abs/2610.39275
- Publisher/author-linked data pointer: https://huggingface.co/datasets/Chani-Song/wafer-jmd-release-data
- Experiment: three LLM integration strategies (warm start, variable fixing, ReAct) combined with four black-box solvers (Bayesian optimization, genetic algorithm, mesh adaptive direct search, random search) on an EV battery-pack cost-minimization redesign case study across four redesign scenarios. Authors report matching feasible discovery with 80% fewer simulator evaluations and tripling the fraction of runs finding near-optimal solutions.
- Reproducibility: paper states that exact prompts, code and scripts for tables/figures are available; raw run records and result tables are linked in the dataset pointer. BatPaC 5.0 is a separate Argonne dependency.
- Data card/licence and exact archive inventory were not independently verified here; no redistribution or formal dataset registration.

## Cross-cutting audit notes

1. Separate paper publication dates from antecedent dataset dates and later issue assignment.
2. Do not call generated/iteratively acquired FE records a held-out test set.
3. Group geometry-family or parent-seed relatives when constructing generalization splits.
4. Separate simulation validation, fabricated-sample validation and real-world manufacturing validation.
5. No raw data were downloaded, extracted, cleaned or rehosted in this batch because redistribution rights and exact official file manifests were not verified.

## Sources

1. arXiv primary record and full paper: https://arxiv.org/abs/2612.03403
2. Supplementary information linked from the arXiv record; reports screened initial dataset and agent-added records.
3. Wiley publisher article and data availability statement: https://doi.org/10.1002/adma.75546
4. arXiv primary record for WAFER: https://arxiv.org/abs/2610.39275
5. WAFER data pointer stated in the paper: https://huggingface.co/datasets/Chani-Song/wafer-jmd-release-data
