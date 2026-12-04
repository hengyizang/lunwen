# ShapeGen3DCP v1.1 audit

## Identity and chronology

- Journal article: Rizzieri et al., *ShapeGen3DCP: A deep learning framework for layer shape prediction in 3D concrete printing*, *Computers & Structures* 323 (2026) 108142, DOI `10.1016/j.compstruc.2026.108142`.
- The article was received 2025-10-07, accepted 2026-02-03 and first available online 2026-02-11. The volume year is not used as the public-release date.
- Dataset v1: Zenodo `10.5281/zenodo.19473878`, 2026-04-13, ZIP 2,230,500 bytes, MD5 `3afd06b5420b4c369da336092fef0664`.
- Dataset v1.1: Zenodo `10.5281/zenodo.22897761`, 2026-09-22, ZIP 2,232,310 bytes, MD5 `4fdc12ba1dccae8d69797123df913922`.
- Data were generated between March and September 2025. The article predates both public dataset versions; v1.1 is a later corrective release, not the exact training artifact used for the paper.

## Data and experiment

The public v1.1 archive contains 184 numerical single-layer and 173 numerical two-layer contours, plus 16 and 6 experimental contours. The two parameter workbooks therefore cover 357 numerical cases; the archive contains 379 contour text files and 384 files total.

The paper trains separate residual neural networks for single- and two-layer contours. Five dimensionless/material/process inputs are mapped to Fourier descriptors, using AdamW, batch size 16 and a point-reconstruction plus smoothness loss. The reported splits are 154/14/16 for the 184 single-layer cases and 154/12/6 for the two-layer data. The latter sums to 172 although the released workbook contains IDs 1–173. Exact split membership is not included in the data archive, so v1.1 cannot by itself reproduce the paper split.

Ten held-out PFEM cases have feature errors mostly in the 1–10% range. Ten experimental cases from three external studies show width/height/area/contact-length errors mostly in the 1–10% range; the largest listed error is 18.1% for two-layer contact length. These physical cases are stronger evidence than validation loss, but they reuse published experimental contours rather than new printing trials.

## v1.1 correction audit

The record description says IDs 003, 078, 109, 125, 133 and 166 were corrected. Direct archive comparison shows that all six IDs changed in **both** the one-layer and two-layer directories: 12 contour files, not six files. The polygon-area changes are material, ranging from -27.31% to +156.55%; they are not formatting-only corrections. `audit/v11_change_audit.csv` records point counts, areas and SHA-256 values for both versions.

The paper's numerical test case N5 lists density 2846 kg/m³, while the public workbook row with all six other N5 parameters (ID 36) lists 2486 kg/m³. This is retained as a paper–data inconsistency rather than silently corrected.

## Leakage and reproducibility limits

- The paper says input normalization uses statistics computed on “the dataset”, not explicitly the training partition. Without executable split/preprocessing metadata, full-dataset normalization leakage cannot be ruled out.
- Single- and two-layer cases share material/process settings but are trained as separate tasks; they must not be pooled and randomly split as 357 independent physical experiments.
- The independent unit is one PFEM parameter combination. Contour points are not independent samples.
- The released archive has no split manifest and v1.1 postdates the paper; headline results should not be labeled as a v1.1 rerun.

## License and redistribution

The Zenodo API snapshot and record page expose open access but no dataset license field, and the bundled README has no license statement. Zenodo's platform default is not substituted for an explicit record license. Consequently this delivery does **not** redistribute the contour or workbook contents. It retains only repository metadata and derived inventory/audit facts; users must obtain the original archives from Zenodo and determine reuse rights from the depositor.

Run `python audit_archives.py /path/to/v1.zip /path/to/v1.1.zip` to verify the two official archives and regenerate the change audit locally.
