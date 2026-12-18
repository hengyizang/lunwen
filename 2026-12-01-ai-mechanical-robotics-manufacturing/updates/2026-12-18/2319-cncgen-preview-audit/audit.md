# CNCGEN — candidate audit (not yet admitted to P/D master list)

Audit date: 2026-12-18 (Asia/Shanghai)
Decision: retain as a high-value AI × mechanical manufacturing candidate; do not assign a formal P/D identifier yet. The paper reports a substantial benchmark, but the public data release verified in this audit is only a 20-example preview, not the paper's full benchmark or its 800 real-CNC holdout.

## Paper and first-publication date
- Xiaolei Zhou, Boyi Lin, Yuchao Feng, Jianwei Zheng, “CNCGEN: A Dataset and Framework for Machining Process Planning and Toolpath Generation from B-rep Models.”
- arXiv:2609.39738 v1; first submitted 2026-09-30 13:41 UTC (arXiv record). No journal DOI verified in this audit; do not invent one.
- Task: three-axis machining process planning and toolpath generation from B-rep CAD. The model jointly predicts object-referenced operations, parameterized toolpaths, and evolving machining state; a learned surrogate verifier provides geometric feedback.

## Paper-reported benchmark and experiment
- CNCGEN-Dataset: approximately 50,000 geometrically verified synthetic machining flows; separate 800 expert-screened real CNC records from Haas Mini Mill, Haas VF-2, and Tormach 770M.
- The 800 real records are explicitly held out from training, validation, model selection, and fine-tuning. Synthetic records use deterministic 90/5/5 split based on hashing sample identifiers.
- Main baseline: adapted CNC-Net with predicted machining-region prior (CNC-Net+Pred. MRP); an oracle-MRP variant is diagnostic only.
- Synthetic test: CNCGEN IoU 0.9525, Removal F1 0.9016, normalized Chamfer Distance 0.0268, Overcut 0.0079, Residual 0.0431. CNC-Net+Pred. MRP: 0.7144 / 0.2318 / 0.0595 / 0.2327 / 0.6032 respectively.
- Real 800-record holdout: CNCGEN IoU 0.9274, Removal F1 0.8126, CD 0.0148, Overcut 0.0134, Residual 0.1845; CNC-Net+Pred. MRP: 0.6275 / 0.1170 / 0.0703 / 0.3205 / 0.7268.
- Critical ablation: removing state-aware toolpaths barely changes sequence exact match (0.8290 to 0.8260) but drops Removal F1 from 0.9016 to 0.3113 and raises overcut from 0.0079 to 0.0169. This demonstrates why operation-sequence accuracy alone is insufficient.
- Scope limits: three-axis pockets, holes, chamfers, slant features; 2.5D stock state and 4 mm occupancy evaluation. Not evidence of machining tolerance, surface finish, cutting force, tool wear, chatter, or safe machine-ready G-code. Toolpaths require machine-specific post-processing.

## Public data release verified
Official HF dataset: https://huggingface.co/datasets/jimmy-zhou/CNCGEN
- Release: preview-0.1, packaged 2026-09-30.
- 20 fixed, non-random synthetic examples; 55 manufacturing objects, 55 operations, 55 toolpath records; 3.69 MB total reported by HF.
- Files per example: part.brep, part.stp, design.json, manufacturing.json, toolpath.json, validation_mds3.json, meta.json, final_voxel.h5, pointcloud.ply; preview_manifest.jsonl and checksums.json cover the 180 sample files.
- Units: mm; coordinate convention WCS_TOP_ZPLUS.
- Dataset preview data license: CC BY 4.0. Utilities have separate MIT license. Preserve CNCGEN and per-record upstream attribution from THIRD_PARTY_NOTICES.md and preview_manifest.jsonl.
- Important provenance: selected records are from existing DeepMS-derived collections (Cyliner-data, Path-data, ir-data, new-data). The page explicitly says this is a fixed schema preview, not a random or statistically representative sample, and it is not assigned to the paper's train/validation/test splits. The paper's full benchmark and paper-aligned split manifests are reserved for a later release.
- The preview's reference checker and toolpath exporter do not run the trained CNCGEN model or material-removal simulation. Historical validation values were not recomputed for this preview.

## Reproducibility and leakage assessment
- Paper split is deterministic by sample-ID hash; reproduce with the published split rule and preserve ID-level grouping.
- The 800 real records are the strongest transfer evidence because none enters model development. However, the full 800-record files are not included in the verified preview release, so the real-world result cannot yet be independently rerun from the public preview.
- Synthetic standard-part families and DeepMS-derived preview sources imply possible near-duplicate/lineage overlap if the full data split is not audited at source-design/part-family level. Hashing IDs alone does not prove geometric-family independence.
- Do not treat the 20 preview rows as an evaluation split or use their recorded historical validation outputs as new model results.

## Acquisition and redistribution status
- Official download is listed on the HF Files and versions page as CNCGEN_synthetic_preview_v0.1.zip.
- The runtime network could not resolve/download the archive in this run; therefore no files were extracted, cleaned, mirrored, or hashed locally. No SHA-256 is claimed.
- Do not mirror the 800 real CNC records: they are absent from this preview and no separate redistribution license was verified.
- Admission to the main P/D list is deferred until the full benchmark, exact versioned split manifests, model/training artifacts, and redistribution terms for every upstream component are verified.
