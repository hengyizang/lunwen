# P267 / D478 — Modular metamaterials with deep learning-enabled customizable stress–strain responses

## Decision
Formal research entry: P267. Dataset entry: D478. This is a 2026 mechanical-engineering paper with actual CNN prediction, conditional-VAE inverse design, FEM-generated datasets, and a fabricated prototype tested in uniaxial compression. Dataset is small enough to mirror in principle, but this batch does **not** redistribute it because the NIMS archive bundles assets under CC BY-NC 4.0 and the exact file inventory/individual binary hashes have not been downloaded and inspected.

## Publication identity and chronology
- Title: Xiaofeng Guo et al., “Modular metamaterials with deep learning–enabled customizable stress–strain responses.”
- Journal: Materials & Design 263 (2026), article 115584.
- DOI: https://doi.org/10.1016/j.matdes.2026.115584
- Publisher PDF states received 2025-11-22, revised 2026-01-14, accepted 2026-01-29, first published 2026-01-30.
- NIMS Materials Data Repository record was published 2026-02-27 and updated 2026-02-27. Do not conflate the article date and repository deposit/update date.
- Version: publisher version of record; NIMS collection record, ZIP archive 4.35 MB (PDF separately 5.24 MB).

## Dataset and access
Official institutional record: https://mdr.nims.go.jp/datasets/78eb7e36-d0dd-4bb0-8977-03d55c9bc818
- NIMS MDR lists a downloadable ZIP of 4.35 MB and publisher PDF of 5.24 MB.
- License on the record: Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0).
- The paper reports two FEM-labelled configuration datasets:
  - 2D: 60,000 distinct modular configurations, each encoded as a 7×7 grid; each target curve has 21 stress values sampled up to strain 0.2.
  - 3D: 60,000 configurations, each encoded as a 5×5×5 grid.
- Three module types: linear, yielding-like, and snap-through-buckling.
- Data generation uses finite-element simulations; this is not 120,000 physical specimens. Physical testing is a separate validation stage.
- The archive is directly accessible through NIMS MDR. No login requirement was indicated in the record.
- No immutable semantic dataset version number is shown. Record timestamp is 2026-02-27; preserve this as repository publication/update metadata, not as an independently verified first upload timestamp.

## Actual AI experiments
1. Forward prediction:
   - 2D CNN maps a 7×7 modular grid to a 21-value stress–strain curve.
   - Reported R² > 0.999.
   - 3D CNN maps a 5×5×5 grid to stress–strain response; reported R² > 0.999.
2. Inverse design:
   - Conditional variational autoencoder (CVAE) generates modular layouts conditioned on target stress–strain curves.
   - Reported inverse-design fidelity R² ≈ 0.98 (2D) and ≈ 0.97 (3D).
3. Physical validation:
   - One selected 2D inverse-designed structure was assembled from 3D-printed modular elements.
   - Uniaxial compression testing used an ETM104C-10kN motorized test stand, 0.5 mm/min, terminated at compressive strain 0.2; load/displacement generated measured stress–strain curves.
   - The measured response was compared with FEM simulation and target response. This is a prototype demonstration, not broad experimental test-set validation across many designs.

## Reproducibility
- Paper reports TensorFlow 2.12.0, Python 3.10, CUDA 11.8, one NVIDIA RTX A6000 (48 GB), Adam learning rate 1e-4, and 80/20 train/validation split.
- The full codebase and training scripts are linked from the paper; see sources.
- The paper's 80/20 split is configuration-level as described, but the public article does not establish a physically fabricated held-out test set. For faithful reproduction, split by unique grid configuration before any augmentation/curve-derived expansion.
- Random configuration holdout within the same module grammar is interpolation/generalization within the generated design space, not transfer to new module geometries, materials, manufacturing processes, or physical specimens.
- High R² on FEM-derived curves should not be interpreted as equivalent experimental accuracy. The physical test appears to validate a selected design, not the entire AI benchmark.

## Leakage and validity risks
- 60,000 configurations are generated computational samples, not independent physical tests.
- If near-identical or symmetry-equivalent grids occur across random splits, the 80/20 score may overstate generalization; the paper does not provide a public split manifest in the NIMS record.
- FEM labels and the predictor share the same simulation assumptions/material parameters. No demonstrated cross-solver or cross-material holdout.
- CVAE R² measures matching of generated response to target within the paper's design pipeline; it is not a manufacturing yield or structural safety metric.
- Physical evidence is a single selected prototype demonstration; no broad uncertainty intervals or repeated specimen statistics are stated in the inspected article sections.

## Redistribution decision
Do not mirror the ZIP in this batch. Although the NIMS record specifies CC BY-NC 4.0, the archive has not been downloaded and inventoried, so we cannot yet establish whether every bundled component is covered by the same license or compute local SHA-256 hashes. Retain the official institutional download link. No extracted subset, cleaned data, or checksum is claimed.

## Classification
High-value mechanical design / mechanics-of-materials / metamaterial inverse-design resource. Include as P267/D478, but tag the dataset as predominantly FEM-generated with one prototype-level physical validation, not as a large experimental mechanics dataset.
