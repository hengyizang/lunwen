# P283 / D495 — Explainable deep learning for rotary draw bending geometry

## Admission decision
Admit the paper as a new AI experiment on an already-public, independently released real-world dataset. Register the dataset as a linked pre-existing resource, not as a December 2026 release. No dataset bytes were downloaded or redistributed in this batch.

## Paper identity and date
Alireza Yazdani, Arman Niaruhi, Jonas Knoche, Kristof Van Laerhoven, Bernd Engel et al., “Explainable deep learning for sensor-based prediction of cross-sectional geometry in rotary draw bending,” *Production Engineering*.
- DOI: https://doi.org/10.1007/s11740-026-01493-9
- First online / version of record: 2026-12-14.
- The displayed issue metadata says Volume 21, article 11 (2027); do not use the future issue year as the first-publication date.
- Open-access article. The precise article reuse licence was not independently extracted in this audit; do not infer that the article and dataset share a licence.

## Actual AI experiment
Task: predict two final cross-sectional geometry profiles, radial dimension HR and perpendicular dimension HQ, at 45 ordered angular positions (0°–44°) along a bent tube, from the complete controller-recorded process history.

Inputs:
- 13 channels after removing five constant, redundant, noisy or inconsistent channels: seven controller-reported motor-load channels and six measured movement/rotation channels.
- Common time base 20 Hz (0.05 s).
- Direct tool-force data are present in the underlying TubeBEND resource at a separate 100-Hz acquisition rate, but were not fed to this study's models.

Models:
- Hybrid temporal convolutional network (TCN) + LSTM, with cross-section-specific additive/Bahdanau attention and two regression heads.
- Random Forest using channel summaries as a baseline.
- Eight TCN–LSTM configurations were compared; the reported comparison is one training run per configuration, not a multi-seed ranking.
- Explainability: attention, window occlusion, Integrated Gradients.

Reported internal-validation results:
- TCN–LSTM: HR R²=0.907; HQ R²=0.684.
- Random Forest: HR R²=0.916; HQ R²=0.754, numerically better than the sequence model on both targets.
- The paper's abstract and detailed results agree on these headline values.

## Experimental units and split audit
Underlying dataset: 318 bending cycles, including three failed records (IDs 1, 48, 166); 315 usable cycles remain, from 100 physical bending setups. A setup is a unique physical tube + machine-setting combination; each setup contributes 1–6 cycles (median 3).

Documented partition:
- Train: 234 cycles from 78 physical setups.
- Validation: 81 cycles from 22 physical setups.
- Whole setup groups are kept on one side; no setup overlap is reported.
- Split allocation is stratified within combinations of collet boost and mandrel-retraction timing, random seed 42.
- There is no separate held-out test set. Validation was used for model development and reported evaluation.

Important leakage/validation caveats disclosed by the authors:
1. Standardization means and standard deviations were estimated before train/validation separation, allowing validation observations to influence preprocessing.
2. The validation partition was used during model development; it is not an untouched final test.
3. The reported eight-configuration architecture comparison is single-run; no ten-random-partition comparison was performed.
4. Attention, occlusion and Integrated Gradients aggregate different populations (64, 81 and one illustrative sample respectively), so their magnitudes are not directly comparable.
5. Only one machine and one material/nominal tube configuration are represented; cross-machine/material transfer is untested.
6. No causal process intervention or FE validation is included.
7. The random-forest baseline outperforms the proposed TCN–LSTM numerically, so do not describe the hybrid as the best model.

## Linked raw dataset D495 — older data, new paper
Zeyneddin Oz et al., “Rotary Tube Bending Process Dataset,” Zenodo v1.
- DOI: https://doi.org/10.5281/zenodo.16614082
- Dataset version: v1.
- Published: 2025-07-30 (not 2026-12-14).
- Raw resource: one Python pickle, experiments_process_and_results.pkl, 797.2 MB; accompanying dataset paper PDF 2.2 MB.
- 318 real rotary tube-bending cycles; 3 failed records; process histories, machine/tool settings, direct force measurements and resulting geometry.
- Zenodo record: https://zenodo.org/records/16614082
- University of Siegen institutional record identifies CC BY-SA 4.0: https://dspace.ub.uni-siegen.de/entities/publication/7856dbc5-0aaa-4fb3-b102-559aed6ed0a1
- The dataset is a 2016 WAFIOS RBV 35 rotary draw bending machine resource. The study's usable subset is 315 cycles, not 318.

Reproducibility:
- The dataset is downloadable from Zenodo and includes a dataset paper.
- The new model paper describes preprocessing, architecture, split file, seed and evaluation metrics. A standalone training-code repository, trained weights, and exact environment lockfile were not verified in this pass.
- The pickle is large (~797 MB); no partial mirror is made.
- CC BY-SA 4.0 is share-alike: any redistributed adapted dataset must preserve attribution and compatible licensing. Do not assume model code or article figures inherit the dataset licence.

## Recommended reproduction / stronger evaluation
- Refit all preprocessing statistics on train setups only.
- Preserve the 78/22 setup-group split for a faithful reproduction, but reserve an untouched setup-level test group for model selection-free reporting.
- Repeat across multiple grouped seeds and report confidence intervals over physical setups, not 45×2 output positions or 315 cycles as independent samples.
- Add leave-one-machine/material/parameter-region-out tests when new data become available.
- Compare controller-only inputs with the separately sampled direct force channels under a properly aligned protocol.
- Evaluate calibration/uncertainty for geometry profiles, not just point R².

## Acquisition record
No raw data download, extraction, cleaning, subset redistribution or local SHA-256 calculation was performed in this batch. This record is a verified catalogue/audit entry, not a claim that the 797.2-MB file was locally checked.
