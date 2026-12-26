# Self-supervised composite fatigue RUL — candidate audit (2026-12-26)

## Decision
High-value AI × mechanical-materials candidate, but not admitted to the open-data main list yet. The publisher article is open access under CC BY 4.0 and links an author-hosted 13.6 MB synthetic dataset archive; the archive itself exposes no clear dataset-specific licence or immutable version/DOI. Do not mirror or redistribute the archive until its own rights are clarified.

## Identity and dates
- Taeri Kim et al., “Self-supervised learning for remaining useful life prediction of composite materials based on physics-based synthetic strain data”.
- Journal of Computational Design and Engineering, 13(12), 1–25.
- DOI: 10.1093/jcde/qwag092.
- Publisher's first online publication: 2026-11-13; corrected/typeset: 2026-11-30. Do not use the December issue label as first-public date.
- Publisher article: https://doi.org/10.1093/jcde/qwag092
- Article licence: CC BY 4.0.
- Author-linked data: https://github.com/TaeriKim96/SSL_RUL (datasets.zip, 13.6 MB; no visible dataset-specific licence, version tag, or DOI).

## Data generation and units
- Entire dataset is synthetic, generated from Abaqus/Implicit finite-element simulations of Mode-I double-cantilever-beam (DCB) composite delamination under high-cycle fatigue.
- Cohesive-element fatigue degradation follows a Paris-law-based model implemented with USDFLD; virtual strain gauges generate strain histories.
- Pretraining pool sizes: 100, 1,000, or 5,000 simulated structures. Fine-tuning uses 5, 10, 20, 50, or 100 labelled run-to-failure structures; test set contains 100 structures.
- The paper also evaluates shifted virtual sensor locations, wider fatigue-parameter distributions, non-Gaussian sampling, and additive measurement-noise scenarios.
- This is not experimental fatigue test data and should not be described as a real-world measured dataset.

## Actual AI experiments
- Forecasting-based self-supervised encoder pretraining on unlabelled strain histories, then time-aware downstream RUL regression using strain representation plus normalized cycle count.
- Comparators include supervised-only GRU, strain CNN variants, PatchTST, iTransformer and Ti-MAE; physics-based Paris-law baseline is also reported.
- At d=0.8 and 1,000 pretraining structures, the paper reports MAPE 4.45%, 3.35%, 1.67%, 0.13%, and 0.10% for 5, 10, 20, 50, and 100 labelled structures respectively.
- In the scaling experiment, with 20 labelled structures and d=0.6, MAPE falls from 1.72% (100 pretraining structures) to 1.01% (1,000) and 1.00% (5,000).
- With 100 labelled structures, best reported MAPE is 0.07% at d=0.8 and 5,000 pretraining structures. These are synthetic-domain results, not validated field RUL accuracy.

## Split and leakage audit
- Structure-level separation is explicit: fine-tuning and test structures are excluded from every pretraining subset.
- Pretraining subsets use 95%/5% train/validation; test contains 100 structures.
- Fine-tuning uses fivefold cross-validation (see publisher Table 4).
- This is stronger than random window splitting, but all data share the same FE model, DCB geometry, material assumptions and simulator family. Generalization to physical coupons, other layups, other failure modes, or different FE parameterizations remains unproven.
- The article's own discussion notes parameter-distribution and measurement-noise shifts raise errors; do not present the best 0.07% result without its synthetic setting and labelled-data count.

## Reproducibility and rights gaps
- Publisher article specifies Abaqus/Implicit and USDFLD, but the inspected author data repository contains only a 13.6 MB ZIP; no visible generator source, environment lockfile, dataset manifest, or archive checksum was verified.
- Dataset archive has no visible standalone licence. CC BY 4.0 on the article does not automatically license separately hosted dataset files.
- No dataset DOI or immutable release version verified.
- No data downloaded, extracted, cleaned, mirrored, or checksummed in this run.

## Repository handling
- Candidate-only; no P/D ID and no core-index edit.
- No raw data copied. Reassess if the authors add an explicit dataset licence, versioned archive, generator scripts and checksums.
