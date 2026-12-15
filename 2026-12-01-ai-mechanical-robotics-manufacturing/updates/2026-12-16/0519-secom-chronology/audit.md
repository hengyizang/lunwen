# P292 — Chronologically validated SECOM predictive quality control

## Identity and chronology
Aida Allahverdi & Siavash Akbarzadeh, “Chronologically validated machine learning for predictive quality control: evidence from the SECOM semiconductor production line”, Journal of Engineering and Applied Science (2026). Publisher first-online: 2026-12-15. DOI: 10.1186/s44147-026-01371-2. Article CC BY 4.0.
The data are not new: UCI SECOM, DOI 10.24432/C54305, production period 2008-07-19 to 2008-10-17; 1,567 consecutively produced units, 590 anonymized process signals, 1,463 pass and 104 fail (6.64%).

## Actual AI experiment
Five model families: logistic regression, SVM, random forest, XGBoost and MLP, tuned by grid search.
- Random 5×5-fold CV on earliest 70% (1,096 units): RF ROC-AUC 0.768 ± 0.010; XGBoost 0.748.
- Rolling-origin evaluation: initial 235-unit train window followed by five consecutive test blocks of 172–173 units; mean ROC-AUC RF 0.615, XGBoost 0.640.
- Final chronological holdout: train first 60%, choose threshold on next 10% by F2, apply unchanged to final 30%. On 26 future defects, recall 0.885 (23/26), precision 0.071; flags 68.6% of units. This is inspection triage, not autonomous classification.
- 85.5% of 468 retained sensors shift significantly between development and future holdout; score-outcome interaction p=0.69 did not demonstrate concept drift (low power).

## Leakage and external validity
The paper explicitly notes random CV lets near-duplicate neighbouring units produced minutes apart under similar conditions fall across train/test, leaking short-term process state. Chronological holdout is decision-relevant. The study covers one line and three months; 104 defects total and 26 in final holdout. Sensor identities are anonymized, so SHAP's dominant signal cannot be mapped to a physical process variable. The concept-drift test has low power; absence of significance is not proof of stability.

## Data and reproducibility
- Official source: UCI SECOM dataset 179, DOI 10.24432/C54305; CC BY 4.0.
- Unit: production unit/record, not sensor-time samples; 1,567×590 plus timestamps and binary outcome.
- Original production period 2008, not 2026.
- Authors say analysis code is available from corresponding author on reasonable request; no turnkey public reproduction package. Reproduction requires implementing preprocessing, tuning and chronological splits from methods.
- Reuses existing D213; no new dataset ID or raw file copied.
- No new binary download, extraction, cleaning or local checksum was performed.

## Classification
Eligible new paper P292 linked to existing D213. Dataset remains the 2008 UCI source.
