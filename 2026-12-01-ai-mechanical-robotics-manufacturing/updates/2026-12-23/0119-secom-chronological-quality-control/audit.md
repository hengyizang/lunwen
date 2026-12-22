# Technical and data audit

## Bibliographic identity

- Title: *Chronologically validated machine learning for predictive quality control: evidence from the SECOM semiconductor production line*
- Authors: Aida Allahverdi; Siavash Akbarzadeh
- Publisher: Journal of Engineering and Applied Science (Springer Nature)
- Published online: 2026-12-15
- DOI: https://doi.org/10.1186/s44147-026-01371-2
- Volume metadata: volume 73, article 507 (2026). Use the explicit online date above as the public-first publication date; do not infer it from volume numbering.

## Data identity and units

- Source: UCI Machine Learning Repository, SECOM.
- DOI: 10.24432/C54305.
- Unit of analysis: one consecutively produced semiconductor unit, not one sensor row or one independent wafer lot.
- Observations: 1,567 units.
- Inputs: 590 anonymized process signals.
- Outcomes: 1,463 pass; 104 fail; defect prevalence 6.64%.
- Production interval: 2008-07-19 to 2008-10-17.
- Missingness: paper reports 4.5% of sensor cells missing.
- License: paper's data-availability statement identifies CC BY 4.0 for the UCI dataset.

## Actual AI experiments

Five families were tuned by grid search under a common preprocessing pipeline:
1. Logistic regression
2. Support vector machine
3. Random forest
4. Extreme gradient boosting
5. Multilayer perceptron

Three validation protocols:
- Random 5 × 5-fold CV.
- Rolling-origin evaluation across five blocks within the earliest 70% development period.
- Final chronological holdout: earliest 70% for development, latest 30% for future testing.

Headline evidence:
- Random forest random-CV ROC-AUC: 0.768 ± 0.010.
- Rolling-origin AUC range: 0.494–0.640.
- Final future holdout: F2-optimal threshold (β=2), recall 0.885, precision 0.071; 68.6% of units flagged; 23 of 26 future defects caught.
- Same-budget random inspection catches 17.8 defects on average; reported p=0.016.
- 85.5% of sensors show statistically significant distribution shift.
- Score–outcome interaction test p=0.69; this is absence of evidence for concept drift, not proof of stability.

## Leakage and generalization review

Strengths:
- The chronology is preserved for the final future holdout.
- The paper explicitly contrasts random CV with rolling-origin and future holdout results.
- It reports the inspection-budget consequence rather than relying only on AUC.

Risks and limitations:
- This is one line over roughly three months, not cross-factory validation.
- The future holdout contains only 26 defects; recall confidence interval is wide (reported 95% CI 0.71–0.96).
- The data are consecutive units from one line; do not treat each of the 590 features as an independent sample.
- The authors report preprocessing and feature filtering, but reproducibility is constrained because the new study's analysis code is available on reasonable request rather than a public repository.
- A chronological split mitigates temporal leakage, but does not establish transfer to a different plant, recipe, toolset, or sensor configuration.
- The very low precision (0.071) means the threshold is an inspection-triage rule, not a reliable autonomous reject classifier.

## Data handling decision

No local copy or redistributable subset was created in this run. The original data are hosted by UCI and licensed CC BY 4.0 according to the paper. Preserve the official UCI entry as the canonical download source. No checksum is claimed because no file was downloaded and hashed.

## Inclusion decision

Qualifies as a main-list paper–dataset pairing because:
- the AI models and tasks are explicit;
- quantitative held-out and chronological evaluation is reported;
- original data are accessible from UCI;
- dataset unit, vintage, size, and license are identified.

The dataset itself is not new. This is a new 2026 paper and a materially useful evaluation-protocol result on an older public dataset.
