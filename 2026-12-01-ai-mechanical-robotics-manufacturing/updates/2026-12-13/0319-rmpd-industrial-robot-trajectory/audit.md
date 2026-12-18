# P268 — RMPD industrial robot trajectory performance prediction

Audit date: 2026-12-13 (Asia/Shanghai)

## Admission decision
Paper-only addition. Reuse the already registered RMPD dataset entry D148; do **not** create a second dataset ID or mirror a duplicate. The dataset predates the journal article and has a separate release history.

## Publication identity and dates
- Barros, Gustavo; Appel, Noel; Thomas, Felix; Kuhlenkötter, Bernd.
- “Data-driven trajectory performance prediction for industrial robots via multi-modal retrieval.”
- The International Journal of Advanced Manufacturing Technology 145 (2026), 4201–4221.
- DOI: https://doi.org/10.1007/s00170-026-18597-2
- Version of record first published online: 2026-06-30. Issue designation July 2026 is not the first-publication date.
- Dataset record: RMPD v1, Zenodo DOI https://doi.org/10.5281/zenodo.18549433, published 2026-02-09; Zenodo page created 2026-02-11 and modified 2026-07-01. The page flags a newer version. Earlier registry D148 already tracks the v1/v2 lineage; this audit reuses it.

## Physical data and units
- One ABB IRB 4400 industrial robot, ABB IRC5 controller.
- 31,025 unique physical trajectory executions; 103,073 motion segments; no synthetic duplicates/augmentation in the measured database.
- Payload 12–22 kg; workspace 1.5 × 2.2 × 1.6 m.
- Leica AT960 laser tracker measured TCP pose at 1,000 Hz; controller command stream about 475 Hz.
- Mean sequence length: 1,437 commanded samples and 3,011 measured samples; mean segment length about 450 commanded and 942 measured samples.
- Full PostgreSQL dump is 28.1 GB on the Zenodo v1 page; the article describes the database as approximately 150 GB (database/index/storage footprint), so these are not interchangeable quantities. A 4.0 MB samples.zip contains sample CSVs from six trajectories.

## Actual AI / retrieval experiments
- Two-stage retrieval: multimodal embeddings over position, joint state, orientation, velocity and execution metadata; HNSW candidate retrieval with Reciprocal Rank Fusion; constrained Dynamic Time Warping (cDTW) refinement.
- Retrieval experiment: 30 controlled query trajectories, each with three segments, varying linear/mixed-linear-circular motion, waypoint perturbation (0, ±2, ±5 mm) and 10–50 known physical repetitions. Ranking evaluation used a 25% database subset: 7,615 trajectories / 25,268 segments.
- Prediction experiment: 500 randomly sampled query trajectories, excluded from the embedding-retrieval evaluation; leave-one-out retrieval excludes each query from its own neighbor set. Baselines: global-mean predictor, scalar-feature kNN, and supervised 1D-CNN + MLP.
- At K=50, supervised 1D-CNN+MLP: MAE 0.043 mm, RMSE 0.055 mm; fused embedding Stage 1: MAE 0.045 mm; cDTW-refined Stage 2: MAE 0.026 mm (Motion) and 0.023 mm (Shape), with corresponding RMSE 0.046 and 0.041 mm.
- Segment decomposition improved Shape Stage-2 MAE from 0.032 to 0.023 mm and RMSE from 0.063 to 0.041 mm.
- Database coverage ablation: Stage 2 advantage remained clear down to 25% database coverage; at 1% coverage Stage 2 no longer helped.

## Split / leakage / generalization audit
- The 500 prediction queries were kept separate from supervised model training; the 1D-CNN+MLP used a 90/10 train/validation split at segment level.
- The retrieval evaluation uses intentionally repeated executions as known neighbors. It is therefore a within-platform, database-coverage/interpolation test, not an independent-robot or cross-platform generalization test.
- The paper does not establish a session-, program-family-, workspace-region-, or payload-held-out test. Because the database deliberately contains repeated and perturbed executions of similar commanded paths across sessions, near-neighbor overlap is part of the intended retrieval task; it can make results optimistic for genuinely novel trajectories.
- Single robot model/platform only. Do not claim cross-robot transfer.
- Controller and laser-tracker clocks are independently aligned at recording start; residual drift is acknowledged by the authors and should be considered in precision studies.

## Licence, reproducibility, and access
- Zenodo v1 record declares Creative Commons Attribution 4.0 International (CC BY 4.0).
- Official files: PostgreSQL dump 28.1 GB, samples.zip 4.0 MB, schema_rmpd.sql 28.6 kB. Zenodo reports MD5 for the three files; no SHA-256 is asserted here.
- Reproduction stack: PostgreSQL 16 + pgvector/HNSW, MATLAB for constrained DTW; paper reports Ubuntu 22.04, Intel Core i7-11850H and 32 GB RAM.
- The 4 MB official sample archive was identified as a suitable representative subset, but download attempts in this run failed. No extraction, cleaning, local hash, or redistribution is claimed.

## Registry / concurrent PR caution
The existing main README has entries through P265; pending PRs #203 and #206 make competing P266 assignments (PR #203 uses P266 for MIRACLE, while PR #206 uses P266 for HumanoidDojo). This audit assigns P268 to this new paper to avoid colliding with either pending proposal and reuses D148. Resolve the P266 conflict before merging either stacked branch. This PR is based on main and does not overwrite those open branches.

## Sources
See sources.md for publisher and Zenodo primary records.
