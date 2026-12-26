# AI × Mechanical — fatigue generalization and elasticity PINN audit
Date: 2026-12-26 (Asia/Shanghai)
Status: research update; no new master-list P/D identifier assigned pending full paper and source-data validation.

## A. Audited leave-one-material-out multiaxial fatigue benchmark
Primary record: https://zenodo.org/records/22973713
DOI: https://doi.org/10.5281/zenodo.22973713
Version: v1, published 2026-09-26.
Authors: Hamdi Kuleyin; Erkan Caner Ozkat.
Artifact: zenodo_fatigue_LOMO_v1.0.0.zip, 708.4 kB (Zenodo record reports MD5 fe90f552fa66ff786b9f02d2b96ec6d7).
License: CC BY 4.0.
Purpose: supporting artifact for manuscript “Multiaxial fatigue life prediction for untested alloys: a leave-one-material-out machine-learning benchmark”.
Contents explicitly described by Zenodo: audited mapping of 40 nominal alloy grades to 41 material-condition domains; 12 physically inconsistent records flagged; full analysis pipeline; per-test LOMO and random-split predictions for every model; per-domain conformal coverage; individual seed scores; network hyperparameters; SOURCE_CHECKSUMS.sha256 for 1,170 upstream files.
Important provenance boundary: the underlying fatigue measurements are NOT redistributed in this Zenodo artifact. The pipeline regenerates modeling tables from Chen et al.'s Materials Cloud dataset (DOI 10.24435/materialscloud:ad-xk). Keep the original dataset and this audit artifact as separate records.
Underlying dataset: https://archive.materialscloud.org/record/2024.119 (v2, published 2024-08-07). Its landing page describes 40 materials and 1,195 data points / 48 loading paths. The 2024 Scientific Data descriptor (DOI 10.1038/s41597-024-03862-4; published 2024-09-19) reports 1,167 samples. This discrepancy is version/record-sensitive and must not be silently harmonized. Confirm exact v2 manifest and the audited 1,170 source-file checksums before deriving any new counts.
Experiment/AI evidence: this is an audit/reproducibility artifact containing model predictions, model hyperparameters, random-split and leave-one-material-out evaluations, per-domain conformal coverage, and seed scores. It supports an actual ML benchmark but the current Zenodo landing page does not enumerate model families or numerical headline metrics. Do not invent scores or claim a specific winner without reading the artifact/manuscript.
Split/leakage assessment: leave-one-material-out is a materially stronger test of transfer to an unseen alloy than random specimen split. The 40 nominal grades map to 41 material-condition domains, so material identity alone may not be a sufficient grouping key; the 12 physically inconsistent records identified by the audit need exclusion/handling exactly as documented. The artifact's per-test outputs allow direct comparison of random split vs LOMO and calibration by domain. Check repeated literature sources, heat treatments, and near-duplicate loading paths before claiming independent generalization.
Reproducibility: Zenodo supplies a 708.4 kB ZIP, per-test outputs, pipeline, seed scores, hyperparameters, and a SHA-256 manifest for 1,170 upstream files. The underlying raw measurements must be separately downloaded from Materials Cloud. This run's attempted binary download did not complete, so no extraction, local SHA-256 verification, or redistributed subset is claimed.

## B. Decomposition-based PINN for nearly incompressible linear elasticity
Publisher record: https://epubs.siam.org/doi/abs/10.1137/25M1817601
DOI: 10.1137/25M1817601
Authors: Josef Dick, Seungchan Ko, Quoc Thong Le Gia, Kassem Mustapha, Sang Hyeon Park.
Published online: 2026-11-13; SIAM Journal on Scientific Computing, volume 48 issue 6 (December 2026), pages C1464–C1490.
Experiment: decomposition-based PINN rewrites elasticity equations into balanced subsystems to avoid the PINN-locking degradation observed for nearly incompressible materials as Lamé coefficient λ grows / Poisson ratio approaches 0.5. The publisher abstract reports forward and inverse problems, constant/variable/parametric Lamé coefficients, a priori error analysis, improved solution accuracy and parameter recovery versus standard PINNs.
Reproducibility: publisher explicitly awards SIAM Reproducibility Badge (Code and data available); links source code at https://github.com/Sanghyeon-Park99/decomposition and a 733.02 kB supplementary ZIP. Supplementary materials are identified as not peer-reviewed.
License: publisher page does not establish an open redistribution license for the article/code archive. Link to source; do not mirror or relicense.
Data nature: numerical benchmark/code and supplementary data, not a newly released physical test dataset. Do not describe numerical simulations as experimental measurements.
Limitations: current publisher abstract does not expose detailed mesh/resolution counts, parameter grids, or quantitative error table; retrieve full paper/supplement before assigning formal benchmark status.

## C. High-value adjacent manufacturing validation (not the mechanical master-list focus)
“Learning-augmented robotic automation for real-world manufacturing”
Nature Communications; DOI 10.1038/s41467-026-79488-4.
Online publication: 2026-12-12. Received 2026-04-24; accepted 2026-10-21. Distinguish this online date from the earlier preprint arXiv:2604.22235 (2026-04-24).
Publisher: https://www.nature.com/articles/s41467-026-79488-4
Author lab page: https://lee-robotics.github.io/projects/solder/
License: article CC BY 4.0.
Real production deployment: electric-motor production line; less than 20 minutes of real-world data per task; continuous run 5 h 10 min; 108 motors; 324 cable insertion/solder operations; 2 operations failed (99.4% operation success); the publisher reports 99.4% product-level QC pass rate. Keep operation success and product QC pass as separate reported metrics, not interchangeable denominators.
AI system: hybrid conventional industrial automation plus learned task controllers and a neural 3D safety monitor. Lab page reports comparisons against naive imitation learning, fine-tuned π0.5 VLA, and conventional pipelines; controllers adapt to motor pose, hole position and cable bending. This is a physical deployment, not a simulation-only claim.
Data availability: public Supplementary Data 1 XLSX, supplementary movies and peer-review files are linked on the publisher page. No full raw robot trajectories or production sensor stream was confirmed openly downloadable in this audit. Do not claim that the 108-unit production run is a public raw dataset.
Relevance: strong deployment evidence for AI-assisted mechanical assembly, but place under AI × robotics / intelligent manufacturing, not as a mechanical fatigue dataset.

## Exclusions / cautions
- “Critical plane-based neural network multiaxial fatigue life prediction and applications to fretting fatigue”, DOI 10.1016/j.ijfatigue.2026.110113: surfaced bibliographic abstract indicates leave-one-alloy-out assessment and fretting transfer, but no publisher full text or open data/license verified in this run. Keep as watchlist, not a qualifying open-data main-list addition.
- Do not count future issue dates as first-publication dates.
- No data files were extracted or mirrored in this run; no checksum was independently computed.
