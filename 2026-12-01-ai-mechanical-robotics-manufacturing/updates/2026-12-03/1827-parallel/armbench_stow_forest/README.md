# ARMBench Stow Success Prediction + FOREST audit package

This package records a **2025 dataset**, a **2026 paper using that older dataset**, and a **2026 official redistribution update** separately:

- Amazon first announced the Stow Success Prediction subset in August 2025.
- Zhang et al. first submitted FOREST on 2026-02-12 (arXiv:2602.13347).
- The official Amazon Hugging Face repository has fixed revision `0178eca0...`, created/updated 2026-10-28 UTC; the ARMBench news page announced the migration in November 2026.

## Dataset and actual AI experiment

The official ZIP contains 72,652 production stow cycles from an Amazon warehouse. Each cycle has exactly four JPEGs (induct, pre, mid and post) and one Parquet row, for 290,608 JPEGs plus 72,652 tabular rows. The table has 236 top-level fields. The archive is 40,166,726,870 bytes (37.408 GiB) and licensed CC BY 4.0.

FOREST is a 50M-parameter latent-diffusion transformer world model conditioned on pre-stow state, a canonical new-item mask, item properties and planned insert/sweep intent. The paper keeps successful stows only and uses a random 80/20 split inside each intent mode:

| Intent | Train | Test | FOREST intent-specific N-IoU | FOREST-J N-IoU | Copy-paste+gravity |
|---|---:|---:|---:|---:|---:|
| Direct insert | 26,531 | 6,558 | 0.7017 | 0.7021 | 0.3632 |
| Sweep insert | 20,678 | 5,350 | 0.6166 | 0.6422 | 0.2167 |

The DLO downstream test changes MAE from 0.0168 to 0.0184 for direct insert and from 0.0255 to 0.0280 for sweep insert when ground-truth post masks are replaced with FOREST predictions. In multi-step rollout, FOREST-J N-IoU falls from 0.6992 at step 1 (`n=1,581`) to 0.3871 at step 4 (`n=16`), so the last point is low-support evidence.

## Split and leakage audit

- The dataset release has **no official split**, split column or split manifest. FOREST's 80/20 split is paper-defined and random.
- Consecutive stows can share a physical bin. Random event splitting can therefore put adjacent bin states or warehouse-session signatures on both sides of the split; the paper does not publish a bin/session-disjoint split.
- Mid- and post-stow images occur during or after the outcome. They are valid supervision or retrospective inputs but would be target leakage in a genuine pre-action success predictor. A deployable success classifier should normally restrict predictors to induct, pre-stow and causally available tabular features.
- The table contains duplicated `match_risk_features.*` and `match_risk_features.initial.*` namespaces. Their timing relationship is not sufficiently documented to assume that both are pre-decision safe.
- The most important FOREST shortcut is stated by the authors: the canonical new-item mask is extracted from the **ground-truth post-stow view in both training and evaluation**. It is a proof-of-concept proxy for an in-bin contact-surface camera, not an available induct-view input. Reproduction under deployable inputs requires a new camera or a separately evaluated reconstruction model.
- Instance masks and correspondences are derived, not ground-truth. The paper uses post-processing and Claude-3.7 visual auditing, while acknowledging residual label noise.
- The paper does not release an exact split manifest, random seeds, training code or checkpoint in the cited public sources. Counts, architecture size and denoising steps are reproducible descriptors, not a complete executable reproduction.

## Extracted representative cycle

`sample_cycle/` contains the four unmodified JPEGs for `run_66e2d40aea`, extracted by HTTP byte range from the official 37.4 GiB ZIP64 archive. Each image was raw-deflate decompressed, verified against the ZIP central-directory CRC32, then locked with SHA-256 in `sample_manifest.csv`. This is a complete media cycle, but the matching Parquet row is not bundled because the only table is a 106 MB single-row-group member; the official fixed archive and precise table offset remain documented.

Run `python audit_armbench.py` to verify the package, image sizes, JPEG dimensions, CRC32 and SHA-256 values.
