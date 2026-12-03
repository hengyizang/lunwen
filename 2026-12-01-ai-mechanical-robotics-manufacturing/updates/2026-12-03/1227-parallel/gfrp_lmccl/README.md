# Candidate: experimental single-bolt GFRP connections and LMCCL

## Inclusion decision

**Recommend inclusion as a new AI × mechanical/structural-mechanics dataset entry.** The 2026 deposit is new, while the physical tests themselves are older and must be labelled separately: the 316 retained specimens come from three author-run campaigns reported across four papers published in 2021–2023. The deposit is not evidence of a new 2026 test campaign.

## Primary evidence

- Official dataset landing page: <https://data.mendeley.com/datasets/d77bg5vs2y/1>
- Dataset DOI: <https://doi.org/10.17632/d77bg5vs2y.1>
- Version/date: v1, published 2026-12-01 07:56:44 UTC; deposited file created 2026-11-29 01:34:44 UTC.
- Contributor/institution: Hoang Nam Phan; University of Da Nang.
- Repository licence: CC BY 4.0.
- Web evidence reference available to the parent agent: `turn249721538view0`, especially lines 4–22 and 31–34.

The source experiments are identified by the deposit and were separately checked against publisher pages where available:

1. Composite Structures, DOI <https://doi.org/10.1016/j.compstruct.2020.112896>, 2021 article; publisher evidence `turn968734392search0`.
2. Applied Composite Materials, DOI <https://doi.org/10.1007/s10443-021-09972-1>, 2022 article.
3. Journal of Composite Materials, DOI <https://doi.org/10.1177/00219983231184732>, first online 2023-06-19; publisher evidence `turn968734392search1`.
4. Polymer Composites, DOI <https://doi.org/10.1002/pc.26774>, version of record online 2022-06-03; publisher evidence `turn968734392search2`.

## Data and AI experiment

- Raw curation basis: 320 worksheet records with measured outcomes plus 8 separators. Four reused control records are explicitly cross-walked and excluded, leaving 316 distinct tests.
- Experimental unit: one physical single-bolt, single-lap pultruded-GFRP connection specimen.
- Grouping unit: 91 nominal configurations, each with 3 or 4 retained specimens.
- Inputs: base-profile grade, GFS stacking code/layer count and thicknesses, bolt diameter, end distance, plate width, and derived ratios.
- Targets: ultimate load in kN and one of seven observed layer-level failure modes.
- Models: proposed mechanics-informed calibrated LMCCL plus CapacityOnly, Ridge, Kernel RBF, KNN, mean prior, Random Forest, SVM-ECOC, Gaussian Process-ECOC and Boosted Trees.
- Split: fixed five-fold **configuration-disjoint** outer validation with 68, 63, 67, 56 and 62 specimens. Candidate selection uses grouped inner OOF validation inside each outer-training partition.
- Archived OOF evidence for LMCCL: MAE 1.701561377 kN, RMSE 2.287761288 kN, pooled R² 0.928506277, accuracy 0.867088608 (274/316). The deposit also supplies 316 row-level predictions, model ranking, grouped SHAP, MATLAB source and a run manifest.
- Reproduction environment: MATLAB R2024b Update 6; full ten-model comparison also needs Statistics and Machine Learning Toolbox. Entry point is `RUN_LMCCL('benchmark')`.

## Independent audit

`audit_gfrp.py` performs a non-MATLAB structural audit and recomputes the main deposited OOF metrics. Results are in `audit_summary.json`.

- Official ZIP: 217,380 bytes; SHA-256 `3be09efbf6f9656add9a81633d8a2aa0291848bde6110fe503e821e611eca29a`, exactly matching the repository API metadata.
- All 65 paths in the deposit's own `SHA256SUMS.txt` pass.
- Frozen workbook: 316 unique record IDs, 91 configurations, and aligned input/target/trace tables.
- No configuration crosses an outer fold.
- Twenty-one configurations show replicate-level variation only in measured GFS thickness; keeping those replicates together is conservative against near-replicate leakage.
- The 316 OOF IDs match the frozen specimen IDs exactly. Independently recomputed MAE, RMSE, R² and accuracy equal the archived values to machine precision.
- `derived/gfrp_316_joined.csv` is a lossless record-ID join of the three frozen sheets, sorted by record ID; no values were transformed. It is redistributed under the deposit's CC BY 4.0 licence with attribution above.

## Leakage and validity limits

- The group-disjoint outer split prevents direct replicate/configuration crossover. Trace identifiers, campaign, replicate number, configuration ID and post-test failure descriptions are not model predictors.
- Validation is still internal to three earlier campaigns from the same author group, covering only two base profiles. There is no external laboratory, untouched geometry family or later-time test set.
- The run manifest explicitly says method development was informed by earlier results on this database. Outer OOF estimates evaluate the released pipeline but should not be described as a pristine external benchmark.
- Failure modes are strongly imbalanced: counts are 36, 6, 200, 51, 2, 3 and 18. In particular, Mode 5 and Mode 6 estimates are unstable.
- The deposit contains specimen summaries rather than force–displacement time histories.
- The source articles are older and the new contribution is the 2026 curated/reproducible ML deposit; these dates must not be conflated.

## Files

- `source/GFRP_LMCCL_Mendeley_Data_v1.zip`: complete small official package.
- `extracted/GFRP_LMCCL/`: extracted official package; it retains the authors' own internal checksum list.
- `audit_gfrp.py`: independent audit and derivation script.
- `audit_summary.json`: machine-readable audit result.
- `derived/gfrp_316_joined.csv`: legally redistributable cleaned full join, 316 specimens.
- `source_manifest.csv`: delivery inventory, attribution and checksums.
- `SHA256SUMS.txt`: checksums for the top-level delivered evidence files.
