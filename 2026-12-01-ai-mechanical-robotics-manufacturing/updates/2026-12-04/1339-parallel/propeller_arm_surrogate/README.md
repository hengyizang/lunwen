# D199 · Propeller-arm experiments, CFD and POD/Gaussian-process surrogate data v1

## Release identity

Mendeley Data DOI `10.17632/txmgvhbxhs.1`, version 1, first published 2026-12-01 07:49 UTC, CC BY 4.0. The official ZIP is 579,200,406 bytes; its internal manifest lists 1,145 files and 731,385,939 uncompressed bytes. The record currently has no linked article, public manuscript or article DOI, so this is added as a dataset/experimental artifact only and no paper entry is invented.

The release combines force-rig measurements for 17 three-dimensionally printed propellers and one commercial reference, 43 parameterized geometries, steady and transient CFD outputs, and frozen POD/Gaussian-process surrogate models. Each experimental design's reported net thrust is the hold-period mean of four completed runs.

## Actual AI experiment and evaluation

The package itself exposes executable code, frozen models, fold outputs and tables for:

- 38-case leave-one-geometry-out steady-load evaluation;
- 10-case leave-one-geometry-out transient-load evaluation;
- POD/Gaussian-process phase-field reconstruction, with reported mean LOGO relative L2 errors of `5.10% / 4.84% / 5.72% / 4.23%` for `U/V/W/p`;
- transient B2 mean absolute relative errors `0.303% / 0.356% / 2.439% / 0.414%` for `T/Q/D/T_net`;
- a frozen case-004 phase-field opening with approximately `2.10% / 2.18% / 2.42% / 2.82%` errors;
- six surrogate-versus-physical comparisons with B2 errors `2.7%, 10.0%, 12.2%, -1.4%, -1.4%, -11.8%`; only three of six fall within twice the stated experimental uncertainty.

## Split and generalization corrections

- The case-004 opening is blind with respect to the frozen transient target, but the same geometry's steady inputs are present in the public training/steady material. It must not be described as a wholly unseen geometry.
- `case_037`–`case_040` carry a `test` geometry label but also occur in steady LOGO evaluation. That directory/geometry label is not a universal final holdout designation.
- Three of the six physical comparisons lie outside the training convex hull and show much larger errors than two of the three inside-hull cases. Six comparisons are too few for a general external-validity claim.
- The independent physical unit is a printed/commercial propeller design; four repeated runs per design support its mean and are not four independent geometries.

## Integrity and reproduction boundary

The published `MANIFEST.csv` claims `00_README.txt` is 4,293 bytes with SHA-256 `ed37d4…`, while the file obtained through the official data API is 4,247 bytes with SHA-256 `4deb984f…`. `TABLE_FIGURE_MAP.csv` matches its manifest hash. This mismatch is preserved and disclosed rather than silently “corrected.”

Fluent `cas/dat/mesh` payloads needed to regenerate every CFD solution are not included and may be requested from the authors. Some figure scripts are also absent. The release is therefore strong for rerunning the supplied surrogate evaluations and auditing tabulated outputs, but not a completely self-contained regeneration of all CFD fields.

This batch stores the official manifest, maps, case table, routing metadata and selected compact result originals (about 0.75 MB). The 579 MB ZIP remains at Mendeley Data.
