# 2026-12-12 01:19 — tactile zipper dataset and machine-tool HFNO audit

## Executive decision
No new P/D identifiers or core-index edits in this batch. Two high-relevance research leads were checked against primary publication/data pages; neither currently satisfies every required admission condition.

## A. Predictive tactile dataset for transition-based anomaly detection
- Official data record: https://zenodo.org/records/23420547
- DOI: 10.5281/zenodo.23420547
- Published 2026-10-16, version v1; file `predictive_tactile_dataset_v1.0.0.zip`, 20.3 MB; Zenodo MD5 `78417190936303be0eb501016946bf52`.
- License: CC BY 4.0.
- Data card describes 30 physical zipper-manipulation trials × 500 frames/trial, 200 Hz, 44×44 tactile array; raw ADC frames, frame-level event labels, trial conditions, predefined train/validation/test split and trial metadata. Conditions include normal, weak/strong jam, unilateral/bilateral slip and normal end-stop controls.
- Relevant ML study is described as “transition-based predictive tactile anomaly detection”; a public analysis-code repository surfaced, but the primary publisher/preprint paper and its quantitative model/baseline table could not be independently identified in this run. Accordingly, the required actual AI experiment and evaluation evidence remain unverified from an acceptable primary source.
- Split risk: the Zenodo card says predefined splits, but their group key and trial IDs per split were not visible in the landing-page metadata. Do not assume trial-level isolation without inspecting the manifest.
- Download/redistribution: file is openly downloadable under CC BY 4.0. Attempted retrieval in this run failed at the runtime network layer; no file was extracted, cleaned, mirrored, or hashed locally. The Zenodo MD5 above is publisher-provided, not a locally recomputed checksum.
- Decision: high-priority candidate only; no D number until associated study and split protocol are confirmed.

## B. Physics-guided hybrid Fourier neural operator for a machine-tool worktable
- Publisher article: https://www.nature.com/articles/s41598-026-83590-4
- DOI: 10.1038/s41598-026-83590-4
- Published online 2026-12-09 (received 2026-09-20; accepted 2026-12-03; article-in-press version).
- Actual experiment: physics benchmark model calibrated by discrete measurements; GPR residual-field reconstruction; MCTS-optimized K-D-tree adaptive domain decomposition; region-specific hybrid Fourier neural operator (HFNO) for 3-directional equivalent static loads. Reported MAE 0.94 MPa across independent test conditions; with 70% measurement points retained, MAE 0.985 MPa; ablations for physical baseline, decomposition and boundary continuity.
- Scope limitation: publisher full text states data generated/analyzed are available from corresponding author on reasonable request. No open raw measurement package, fixed data version, or independent public split manifest found. Validation is mainly central-region equivalent static loads; authors explicitly leave eccentric/moving loads, time-varying cutting excitation, dynamic response, and other worktable geometries for future work.
- Article license: CC BY-NC-ND 4.0; no permission to redistribute adapted material.
- Decision: important new mechanical-AI paper, but fails open-data criterion; retain as literature watch item, not a main-list P/D entry.

## C. Existing mechanical vibration benchmark — duplicate check
- The 7,000-signal modular transmission benchmark is already registered in the repository as P47/D50 (DOI 10.1038/s41597-026-07435-5; Zenodo DOI 10.5281/zenodo.18151812). No duplicate record created.
- Publisher reports 7,000 vibration signals and evaluates supervised/unsupervised methods; current index already records the key caveat that sensor-level stratified folds may mix sensors from the same acquisition/configuration, so near-perfect RF accuracy is not evidence of cross-session or cross-assembly generalization.

## D. Other lead: BLADES2BUILD
- Zenodo record: https://zenodo.org/records/25016157, DOI 10.5281/zenodo.25016157, version v3, published 2026-12-09, CC BY 4.0.
- Small artifact bundle (328 kB) lists curated mixture data, external mix validation data, MLP/RF/SVM/RSM and expert-informed MLP-E scripts, SHAP and Monte Carlo robustness scripts. README says Python 3.10 and describes fixed-seed reproducibility where applicable.
- Data combines literature-derived and in-house experimental WTBW paste/mortar/concrete mixtures; targets include 28-day compressive strength. This is manufacturing/materials-adjacent, but no corresponding peer-reviewed/preprint paper with independently checkable metrics and sample-level split protocol was identified in this run. File download also failed in the runtime.
- Decision: candidate only; do not create D entry until actual AI results and dataset unit/size are verified from the manuscript and the files can be inspected.

## Integrity
- No raw data was copied into this repository.
- No SHA-256 was fabricated. Zenodo MD5s above are copied as publisher metadata only.
- No existing file or same-day batch was overwritten.
- No core CSV or README index change was justified by the evidence available in this run.
