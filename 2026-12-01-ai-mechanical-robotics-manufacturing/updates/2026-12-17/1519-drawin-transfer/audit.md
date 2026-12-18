# 2026-12-17 15:19 — Deep-drawing simulation-to-reality transfer

## Decision
Add P266 and register the two public source datasets separately as D477 (simulation) and D478 (physical experiments). The paper is new (online 2026-12-10); both datasets predate it and are not presented as newly released data. No source-data bytes were mirrored in this batch.

## P266 — Toward transferable correction models for draw-in prediction in deep drawing
- Authors: Christine Heinzel, Fabian Esterl, Mahish K. Guru, Noomane Ben Khalifa, et al.
- Journal: Production Engineering.
- DOI: 10.1007/s11740-026-01487-7.
- First online / Version of Record: 2026-12-10. Journal issue is volume 21, article 10 (2027); 2027 is not the first-publication year.
- Publisher: https://link.springer.com/article/10.1007/s11740-026-01487-7
- Article is open access; publisher page identifies CC BY 4.0.

### Real AI experiments
The paper compares deterministic LightGBM discrepancy correction and probabilistic Gaussian Process Regression (GPR) against FE-only and data-only predictions. Target is draw-in along 72 perimeter positions per formed part. Inputs include 12 measured pre-stroke/process descriptors and, for the hybrid model, the corresponding FE draw-in.

- Known-geometry convex test: LightGBM MAE 0.215 mm, R² 0.993; combining both geometries gives MAE 0.220 mm, R² 0.993.
- On the convex 300 kN / medium-oil test category, median FE profile error averages 1.9 mm over 72 positions; correction reduces median-profile error to 0.08 mm and individual test-part pointwise error from 2.17 to 0.22 mm.
- Cross-geometry transfer: train on convex and apply to concave without any concave experimental target data. LightGBM: R² 0.933, MAE 0.92 mm. GPR: R² 0.958, MAE 0.68 mm.
- GPR uncertainty is calibrated on known geometry but under-covers under geometry transfer; transferred intervals should be treated as lower bounds, not calibrated confidence intervals.

### Split and leakage audit
- RDDAC parts are split at the physical-part level, 80/10/10, stratified over the nine blank-holder-force × lubrication categories. All 72 perimeter positions from one part remain in the same partition.
- Convex: 3,576/449/449 parts; concave: 3,515/439/439 parts.
- Validation is used for LightGBM early stopping and hyperparameter/kernel selection. GP standardization uses training statistics only. Test is used once for reporting.
- The unseen target geometry is never split; all its measured parts are evaluation-only in transfer.
- This is a meaningful geometry-held-out test, but only two die geometries and one DP600 material/process envelope are represented. It is not evidence of broad industrial cross-tool generalization.
- The FE pairing procedure is deterministic from blank-holder setpoint and oil-derived friction estimate; the nearest FE run is chosen by a best-fit criterion for training only. The paper states reported results use the FE run selected from setpoint and oil estimate alone. Preserve this distinction in any replication.
- The source FE model assumes quarter symmetry, whereas measured parts show repeatable press/tool asymmetry. The correction can learn press-specific signatures, so transfer to another press is not established.

## D477 — DDACS v3 (old simulation data; paired with new P266)
- Dataset: Deep Drawing and Cutting Simulations (DDACS), DaRUS DOI 10.18419/DARUS-4801, current version 3.0.
- Original publication date: 2025-04-02; current v3 files/manifest published 2026-06-30.
- Scale: 32,466 LS-DYNA simulations; approx. 640 GB; HDF5; DP600 dual-phase steel; drawing and trimming/springback stages.
- License: CC BY 4.0.
- Official entry: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-4801
- Official schema/scale documentation: https://ddacs.readthedocs.io/en/latest/dataset/
- P266 uses a defined subset of 198 FE runs per geometry for the two geometries studied, not the entire 32,466-run corpus as a count of independent real experiments.

## D478 — RDDAC v2 (old physical data; paired with new P266)
- Dataset: Real Deep Drawing and Cutting (RDDAC), DaRUS DOI 10.18419/DARUS-5589, version 2.0.
- Initial dataset publication: 2026-07-13; v2 file/manifest publication: 2026-09-15.
- Scale: approx. 9,000 physical DP600 forming/cutting experiments, 18 process categories (2 geometries × 3 blank-holder forces × 3 lubrication patterns), up to 500 repetitions/category; HDF5; approx. 87 GB.
- Modalities: press force/process signals, sheet-thickness traverse, oil-film traverse, 3D laser scans after OP10 and OP20. Ten experiments lack point-cloud scans; 123 lack oil measurements.
- License: CC BY 4.0.
- Official entry: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-5589
- Official schema: https://rddac.readthedocs.io/en/latest/dataset/
- Sample archive: 18 experiments (one/category), 165.8 MB, file MD5 published by DaRUS: e22c0c19f7cb79a3ffdd6089d479c231. This is an upstream MD5, not a locally verified SHA-256.
- P266 uses 4,393 concave and 4,474 convex parts with valid inputs/scans, and part-level partitions.

## Reproducibility and extraction status
The publisher paper, DaRUS records, version numbers, file manifests, licenses and documented splits were verified. A direct sample.zip download was attempted but the runtime could not retrieve the Dataverse API file; no archive was extracted, cleaned, mirrored, or hashed locally. No SHA-256 is claimed. Use the official DaRUS link and cite the dataset DOI. Since CC BY 4.0 permits redistribution with attribution, a small representative subset may be considered in a later run after a successful download and integrity check.

## Excluded candidates this run
- HuGEM (arXiv:2612.05026, 2026-12-03): strong real-humanoid study (33,365 demos, Unitree G1 + BrainCo hands; instruction-granularity transfer and execution compliance), but the official project/data hub could not be independently accessed in this run to verify downloadable files, fixed version and data license. Do not create a dataset record yet.
- RoboInF (arXiv:2611.30555, 2026-11-23): 4,242 demonstrations and instruction-fidelity evaluation of pi0.5, OpenWAM, GPT-6 Astra and Qwen3.8-Flash; current primary evidence verifies the paper abstract but not an independently accessible official dataset package/license/version. Candidate only.
- New deep-drawing friction-sweep paper (DOI 10.1007/s11740-026-01492-w, online 2026-12-16) was rechecked but remains data-limited; it does not replace the stronger publicly accessible DDACS/RDDAC pair.

## Batch status
- Added P266, D477, D478.
- No new data files copied.
- No local SHA-256 computed.
- No existing file overwritten outside the new batch and explicit index append.
- Parallel independent subagents were not actually launched in this run.
