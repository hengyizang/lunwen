# Chronological validation for SECOM predictive quality control

**Research area:** AI × smart manufacturing / semiconductor process quality  
**Paper first publication:** 2026-12-15 (Springer Nature)  
**Dataset vintage:** SECOM production records, 2008-07-19 to 2008-10-17  
**Decision:** Qualifying paper–dataset pairing for the research ledger; original dataset is old and must not be described as newly released.

## Why it qualifies

The paper performs real model experiments on a publicly accessible production-line dataset and demonstrates that random cross-validation materially overstates forward-in-time performance. Five model families are compared: logistic regression, SVM, random forest, XGBoost, and MLP. The study uses random 5×5-fold CV, rolling-origin evaluation within the development period, and a final future holdout.

- Random-CV random-forest AUC: 0.768 ± 0.010.
- Rolling-origin mean AUC: 0.494–0.640.
- On the final future 30% holdout, a recall-oriented threshold catches 23/26 defects (recall 0.885), with precision 0.071; it flags 68.6% of units.
- 85.5% of sensors show significant distribution shift between development and future production.

## Original data

UCI SECOM, DOI 10.24432/C54305: https://doi.org/10.24432/C54305  
The paper reports 1,567 consecutively produced units, 590 anonymized process signals, 104 failures (6.64%), and a production interval of 2008-07-19 through 2008-10-17. The paper identifies the UCI dataset as CC BY 4.0.

## Reproducibility and limits

The paper states that study-generated analysis code is available from the corresponding author on reasonable request, not as an openly downloadable code release. The original dataset is public. The paper is retrospective and covers one production line over about three months; only 26 defects occur in the future holdout. Treat the proposed rule as inspection triage, not autonomous pass/fail control.

See `audit.md` for the detailed split/leakage review and `sources.md` for primary references.
