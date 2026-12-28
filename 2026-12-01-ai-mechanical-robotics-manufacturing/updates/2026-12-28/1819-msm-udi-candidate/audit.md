# MSM dataset + physics-guided UDI milling anomaly study — candidate audit

Audit date: 2026-12-28 (Asia/Shanghai)
Status: candidate; no P/D identifier assigned in this batch because many open PRs concurrently reserve conflicting P266/D477 identifiers. Do not infer an ID from the current maximum in main.

## New paper (separate from dataset release)
Aswin Karkadakattil, “A physics-guided unified damage index framework for explainable milling anomaly detection using interval-wise MTConnect multi-sensor fusion,” Journal of Intelligent Manufacturing and Special Equipment 7(3), 351–383. Publisher page gives online research-article date 2026-08-28; issue page says 13 October 2026. DOI: 10.1108/JIMSE-05-2026-0020. Use the explicit article online date, not issue date, as first-publication date.

## Underlying dataset (older, separate release)
Kim et al., “Multi-sensor and MTConnect dataset of metal cutting anomaly in milling from laboratory and industry settings,” Scientific Data, first online 2026-04-24, DOI 10.1038/s41597-026-07255-7. Dataset DOI/reference: 10.34740/kaggle/ds/8392825; Kaggle official entry is linked from the publisher paper. Dataset license explicitly CC BY 4.0. Do not call it a new August dataset: it predates the UDI paper by four months.

Three machines: lab Hurco VM20i (3-axis), lab Hurco VMX30Ui (5-axis), and industrial Haas VF-10 (3-axis, TMF Center). Modalities include MTConnect, vibration/accelerometers, sound (48 kHz/16-bit), power/current transformer signals, machine-state metadata and lab NC programs/videos. The complete source describes 8 h 12 min 23 s total, 4 h 44 min 38 s cutting time. The industrial VF-10 NC code is withheld for production confidentiality. Labels: 0 normal, 1 abnormal cutting requiring intervention, 2 intentionally defective tool under otherwise normal cutting; label 2 is not equivalent to an in-process anomaly.

## AI experiment in the new paper
The UDI paper uses active-cut intervals from the MSM MTConnect streams, combines spindle speed, feed, depth of cut, tool geometry, spindle/axis vibration, spindle load and power into a physics-guided Unified Damage Index, then trains XGBoost and interprets it with SHAP. Reported XGBoost parameters: 500 estimators, max_depth 6, learning_rate 0.03, subsample 0.90, colsample_bytree 0.90. Its final table reports 64 machining samples, 48 train (75%) and 16 test (25%) under stratified sampling; confusion matrix is TN=4, FP=1, FN=0, TP=11. Reported test metrics: accuracy 93.75%, precision 91.7%, recall 100%, F1 95.0%. Repeated stratified 5-fold mean accuracy is 88.85 ± 8.04%. SHAP identifies spindle vibration and X/Y-axis vibration as important features.

## Critical validity caveats
- The 64 sample count is the independent modeling unit in the UDI paper, not the full MSM corpus size and not the raw sensor-row count.
- The paper does not establish that the 64 paths were split by whole experiment, workpiece, tool family, or machine. A random path split may place correlated paths from the same workpiece/run in both train and test; treat 93.75% as a small internal holdout, not cross-run or cross-machine generalization.
- The test set contains only 16 observations (11 positives, 5 negatives); a single error changes accuracy by 6.25 percentage points. Zero false negatives is not strong evidence of reliable 100% recall.
- Five-fold CV is repeated stratified, but the accessible report does not document group-wise folds or nested feature/UDI construction. Bootstrap details and independence unit require scrutiny.
- The dataset's original labels are expert-defined and heterogeneous; “abnormal” is a broad intervention-needed class, not a single physical failure mechanism.
- The industrial subset is real production but its labels are post-hoc expert review; lab labels use contemporaneous observation plus post-collection analysis. The NC code for industrial production is not released.
- Code is available from the UDI author only upon reasonable request. The dataset is public, but the paper's exact 64-row derived feature table, split seed, and executable pipeline were not confirmed as an open artifact. Thus reproduction is partial.

## Decision
Keep as a candidate paper because it reports an actual AI experiment on an openly licensed, real multi-sensor machining dataset. Do not overstate the score. No source data were downloaded, transformed, or mirrored in this run, so no local checksum is claimed. The dataset itself is CC BY 4.0; the paper is also CC BY 4.0, but this does not make the derived 64-row analysis package independently available.

## Sources
See sources.md for publisher, PubMed/PMC and dataset source evidence.
