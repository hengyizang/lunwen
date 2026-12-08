# D237 / P224 — Concrete Materials Data Extraction Benchmark

## Decision
Add the human-annotated Concrete Materials Data Extraction Benchmark as D237 and its associated peer-reviewed article as P224. Do not add the companion 8,979-record blended-cement database to the core list yet: its official record is accessible, but the retrieved record metadata did not expose a clear license field. Keep its official link in this audit and do not redistribute it.

## Primary evidence
- Journal article: Li et al., “Large language model-enabled automated data extraction for concrete materials informatics”, npj Computational Materials 12, 341 (2026), DOI 10.1038/s41524-026-02304-6.
- First arXiv version: 2604.22938, submitted 2026-04-24.
- Journal online publication: 2026-09-14; Version of Record: 2026-10-14.
- Ground-truth benchmark official Zenodo record: https://zenodo.org/records/22132837, v1, published 2026-08-27.
- Benchmark DOI displayed by the record: 10.5281/zenodo.22132837.
- Benchmark file: concrete_materials_data_extraction_benchmark.csv, 303.4 kB, platform MD5 bbcc28cafc366a2e283f49a75a880076.
- License: CC BY-NC 4.0.
- Record content: 3,015 manually annotated experimental records from 58 publications, with mixture proportions, curing conditions, specimen dimensions, compressive strength, and source-publication DOI.

## AI experiments
The paper benchmarks 17 LLMs on extraction from the 58-publication human ground truth. Overall F1 exceeds 0.85 for all tested models; 12 models exceed 0.90 and 8 exceed 0.95. Claude Sonnet 4.5 reaches 0.98 overall F1. GPT-4o, used to construct the larger companion database, is reported at approximately 0.97 overall F1 (the article abstract rounds the best pipeline result to 0.98). GPT-4o averages 5.5 minutes per publication; parallel extraction of 278 publications is reported to take under one hour. The benchmark is therefore an actual LLM extraction evaluation set, not merely a catalogue.

The companion Blended Cement Concrete Database contains 8,979 curated records from 260 publications (839.5 kB CSV; MD5 62de44f8a0f6612d32bb54a676b41c28). It is a separate data object, not the 3,015-row benchmark. The paper also applies XGBoost, Random Forest, LightGBM, MLP, SVR and linear regression to compressive-strength prediction, with 10 random 80/20 runs and an OOD protocol holding ternary/quaternary SCM mixtures out of training. The retrieved article text describes the protocol but does not expose the numerical RMSE table in the evidence captured for this batch; do not invent model scores.

## Important identifier correction
The article's Data Availability text cites the companion database as Zenodo DOI 10.5281/zenodo.18080350 and the ground-truth benchmark as 10.5281/zenodo.22132836. The corresponding Zenodo record pages surfaced in the official index show canonical record IDs/DOIs 18080351 and 22132837 respectively. Use the canonical record pages and flag the article-text DOI discrepancy for both objects. Do not silently substitute one DOI for the other.

## Split and leakage assessment
- The extraction benchmark's unit is an annotated experimental mixture record nested within 58 source publications. For a new evaluation, split by source publication, not individual rows, to avoid source-layout and reporting-style leakage.
- The paper randomly selected 58 publications for manual ground truth from a 278-publication screened corpus. This tests extraction fidelity against human labels, but does not establish generalization to entirely unseen publishers or publication families.
- For compressive-strength prediction on the companion database, the paper uses 10 random 80/20 runs and groups records with identical input features but differing outcomes into the same partition. This blocks exact duplicate-input leakage but does not guarantee publication-, laboratory-, or material-family-disjoint generalization.
- The OOD task holds ternary/quaternary blended mixtures out while training on plain and binary mixtures; this is a meaningful composition-complexity shift, but not a temporal or source-publication holdout.
- Missing-value imputation and domain assumptions should be reviewed before independent modeling; preserve provenance and do not treat literature-extracted records as independent physical specimens without source-level grouping.

## Download / redistribution status
The Zenodo record advertises the CSV and its checksum, and CC BY-NC 4.0 permits non-commercial redistribution with attribution and license notice. The runtime could not retrieve the file bytes through the official download endpoint in this run, so no subset was extracted, cleaned, or mirrored. No SHA-256 is claimed. Official source and file MD5 are retained.

## Related official records
- Companion database: https://zenodo.org/records/18080351 (8,979 records, 260 publications, 839.5 kB CSV; license not confirmed from the retrieved metadata, so not added to the core list).
- Article: https://www.nature.com/articles/s41524-026-02304-6
- arXiv first version: https://arxiv.org/abs/2604.22938
