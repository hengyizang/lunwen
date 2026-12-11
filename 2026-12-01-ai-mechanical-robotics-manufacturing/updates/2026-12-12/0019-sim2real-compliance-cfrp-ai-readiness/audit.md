# 2026-12-12 00:19 — Sim-to-real compliance and CFRP machine AI-readiness audit

## Scope and decision
Two publisher-first studies were checked for AI × robotics/mechatronics/manufacturing relevance. Neither qualifies for the main paper/dataset index because neither exposes a reusable raw experimental dataset with an explicit dataset-level licence. This is an audit-only batch; no P/D identifier is assigned.

## Candidate A — mechanical compliance as zero-shot embodiment augmentation
- Paper: Jiwon You, Cheng Pan, Sudong Lee, Josie Hughes, “Sim-to-real transfer for manipulation with zero-shot embodiment augmentation via mechanical compliance”.
- DOI: 10.3389/frobt.2026.1942059.
- Publisher publication date: 2026-12-08 (received 2026-07-19; revised 2026-08-25; accepted 2026-09-28). Article CC BY.
- Actual AI pipeline: IsaacLab PPO teacher using privileged object state and an MLP; behavior-cloned student using three RGB views, frozen DINOv2 ViT-S/14 encoders and a trainable MLP head; visual domain randomization and performance-gated velocity curriculum.
- Real experiment: UR3 + UMI parallel-jaw gripper, tabletop pick-and-lift, same fixed policy tested zero-shot with rigid vs compliant gripper across object/environment perturbations. Under +6 mm table-height perturbation, lift rate rose 36.7%→63.3%; safety-stop occurrence fell 53.3%→16.7%.
- Statistical caution: across 210 matched comparisons over seven variations, full Lift&hold was 51.4% compliant vs 44.8% rigid, exact McNemar p=0.135 (not significant); combined lift outcomes were 60.5% vs 51.9%, p=0.041. Thus abstract's particular +6 mm slice should not be generalized as an overall statistically significant full-task improvement.
- Reproducibility: publisher data statement links simulation training/distillation code and physical deployment/evaluation code plus experiment logs at two author GitHub repositories. No standalone raw dataset archive or dataset licence is stated; paper CC BY does not automatically license repository logs as a redistributable dataset.
- Leakage/split: policy training is simulation-based, but this is a controlled embodiment comparison, not a dataset benchmark with a train/test split. One robot, one pick-and-lift task, limited geometry/environment variations. Authors identify fixed-condition repeatability and wider task coverage as future work.
- Decision: retain as a high-value reproducible robotics-method paper candidate, but exclude from open-data master list.

## Candidate B — CFRP hybrid additive manufacturing machine telemetry readiness
- Paper: Austin D. Harper et al., “Evaluating Machine Tools for ‘Out-of-the-Box’ AI Readiness: A Carbon Fiber-Reinforced Polymer (CFRP) Hybrid Additive Manufacturing Case Study”.
- DOI: 10.3390/jmmp10120554; publisher date 2026-12-02; MDPI article CC BY 4.0.
- Machine data: 23 original CSV files; 1,174,805 native rows; 208 native features; BMv1 435,893 rows; BMv2 425,601 rows, 134 columns after feature and ID/label processing.
- Actual AI experiments: Decision Tree, Random Forest, KNN, Logistic Regression, SVM; XGBoost with embedded feature selection and 5-fold CV; KNN with embedded feature selection. Binary Pass/Fail classification; Wisconsin Breast Cancer Dataset used only as a pipeline control, not a manufacturing comparator.
- Key methodological result: BMv1's row-level stratified 80/20 split allows rows from the same print run in both train and test, and cumulative counter features leak labels. Authors explicitly identify misleadingly perfect performance. BMv2 removes 80 counter-derived features and uses entity_id print-run splitting; after mitigation XGBoost AUC-ROC is 0.3884 and KNN AUC-ROC 0.39, with severe minority-class imbalance and zero true negatives in one test analysis. This is evidence that the native machine telemetry does not reliably predict part quality.
- Data restriction: publisher statement says data are not readily available due to legal requirements and competitive nature; access by request to corresponding author. No public raw data package/version/license.
- Decision: exclude from open dataset master list; valuable negative result and data leakage case study.

## Index and repository handling
- Existing P57/D59 record for the induction-motor vibration dataset was checked and found already present; no duplicate created.
- No new P/D row, no changes to papers.csv or datasets.csv.
- This audit records only two newly verified candidate studies and their data-access limitations.
