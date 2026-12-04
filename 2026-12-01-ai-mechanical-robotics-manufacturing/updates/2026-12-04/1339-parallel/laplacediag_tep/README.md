# D197 / P190 · LaplaceDiag on synthetic pumps and Tennessee Eastman Process

## Old data and new paper are separate

- **Old public data:** Tennessee Eastman Process simulation data, Harvard Dataverse DOI `10.7910/DVN/6C3JR1`, fixed V1.0, released 2017-07-06.
- **New AI paper:** *LaplaceDiag: Fault Diagnosis through Changes in Learned Actuator Effects*, arXiv `2611.03849v1`, first submitted 2026-11-02. No journal DOI was found.

The Dataverse record contains four RData files totalling 1,402,950,911 bytes. It uses custom terms: the contributor dedicates the work to the public domain, permits lawful copying/modification/distribution, disclaims warranties, prohibits implied endorsement, preserves patent/trademark and third-party rights, and says later access is governed by then-current terms. It is therefore recorded as custom terms rather than simplified to CC0.

## Data scale and units

The public TEP release has 55 columns. Fault-free and faulty training trajectories use 500 time samples; testing trajectories use 960. The release has 500 random-seed runs and 20 fault types, with non-overlapping random seeds for the published training and testing groups. Across the four RData objects this is approximately 15.33 million rows.

The paper's separate two-pump simulator contributes 438 recordings: 15 training, 6 validation, 24 healthy effect-reference, 24 healthy prediction-check, 129 alarm-calibration and 240 test recordings. These synthetic pump records and the authors' implementation are linked only through GitHub and no official non-GitHub data license was found, so they are not redistributed here.

## Actual AI experiment

LaplaceDiag combines a structured causal model with neural predictors and Laplace-approximation uncertainty. On the primary two-pump test it detects 117/120 pump faults, raises one alarm among 30 healthy base recordings, and uniquely identifies the correct pump in 113/120 fault recordings.

For TEP, each condition has 83 reserved base runs evaluated by three frozen model seeds. Thus `249` is 83 physical/simulation run units × 3 repeated model evaluations, not 249 independent runs. The paper reports 248/249 detections for IDV7, 249/249 for IDV14 and 9/249 healthy alarms. A separate set of 80 known base runs is retrospective and is not counted as new independent test evidence.

## Split and leakage audit

- The pump simulator has 30 base trajectories, each paired with one healthy and seven fault variants. Bootstrap uncertainty keeps the four primary pump-fault variants from a base together, but the paper does not explicitly state that every training/reference/calibration/test selection is grouped by base trajectory. Correlated variants could therefore cross functional subsets.
- The TEP experiment samples every three minutes and uses 384 predictions per estimate. Its 100 healthy reference, 150 calibration and 50 check recordings are distinct functional sets as reported.
- Three trained seeds reuse the same 83 TEP test base runs. Uncertainty and significance must use 83 as the independent test-unit count per condition, not 249.
- The paper notes that earlier project access to the benchmark cannot be excluded; this is an explicit benchmark-familiarity limitation, not proof of contamination.

## Reproduction boundary

This package records the exact V1 metadata, official MD5 checksums, split accounting and reported metrics. The 1.40 GB RData payload stays at Harvard Dataverse. No GitHub-only synthetic pump data/code is mirrored because its redistribution license was not established through an official data release.
