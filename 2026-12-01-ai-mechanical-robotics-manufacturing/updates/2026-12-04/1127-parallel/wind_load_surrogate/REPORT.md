# Mechanical candidate: location-agnostic wind-turbine fatigue-load surrogates

## Primary public evidence

- Publisher preprint: Adrien Guilloré, Andreas Vad, Filippo Campagnolo, and Carlo L. Bottasso, *Design and implementation of a location-agnostic and control-oriented load surrogate model for wind turbines*, Wind Energy Science Discussions, DOI [10.5194/wes-2026-191](https://doi.org/10.5194/wes-2026-191). Received 2026-10-14; discussion first published 2026-10-23; still under review as of the 2026-12-04 check. The preprint is CC BY 4.0.
- Official data/code fixed record: Zenodo [10.5281/zenodo.23389387](https://doi.org/10.5281/zenodo.23389387), created 2026-10-15, version string “Submission of the manuscript to Wind Energy Science”, CC BY 4.0. Concept DOI: [10.5281/zenodo.23372270](https://doi.org/10.5281/zenodo.23372270).
- The sole official ZIP is 313,411,604 bytes, MD5 `5c4fd5eb95ac4db6a0f8a4010022a3a2`; its 142-entry central-directory inventory is retained in `official_zip_inventory.csv`. Total uncompressed content is 1,091,985,639 bytes.

## Data and AI experiment

- Training/validation source: 10,261 FAST.Farm operating cases, expanded to exactly 30,783 turbine-level rows (three IEA 3.4 MW turbines per case), each row averaging 24 turbulent realizations. The HDF5 exposes 323 named channels.
- Published split: row-random seed 42, 24,626 train / 6,157 validation.
- Independent test: 147 new wind-farm operating cases × five turbines = 735 turbine-level rows, each averaging 24 turbulent realizations. It changes from aligned three-turbine layouts to an irregular five-turbine layout but retains the same IEA 3.4 MW turbine, controller, FAST.Farm wake/aeroelastic framework and simulation assumptions.
- Model: separate fully connected MISO ANN per load channel; tanh hidden layers, linear output, Adam/MSE, standardized on train only. A 16-architecture grid (1–4 layers × 8/16/32/64 units), maximum 400 epochs, batch 16 and early stopping patience 50 is selected by validation NRMSE.
- Released DWM recommendation uses SAWS4A + rotor-averaged TI + yaw + power demand. Directly executing the released Keras weights with the released scalers and five-turbine test HDF5 produced:

| output | validation NRMSE / R² | independent-test NRMSE / R² |
| --- | ---: | ---: |
| blade-root projected DEL | 1.150962% / 0.995216 | 1.255331% / 0.977384 |
| shaft projected DEL | 1.450777% / 0.994625 | 2.365484% / 0.918849 |
| yaw-bearing projected DEL | 1.337388% / 0.995487 | 2.054698% / 0.939693 |
| tower-base projected DEL | 1.488089% / 0.994160 | 2.957591% / 0.935241 |

The validation results reproduce the official per-model CSVs to numerical precision. `independent_test_metrics.csv` records the reproduced values. The evaluation used a NumPy forward pass over the Keras weight archives; scikit-learn warned that the released StandardScaler pickles were produced by 1.7.2 while the audit environment has 1.8.0, but only stored affine statistics were used and the official validation metrics reproduced.

## Split and leakage audit

- Every one of the 10,261 simulation cases contributes exactly three turbine rows.
- The published row-random split places **4,900 simulation cases in both train and validation**.
- Those shared cases account for 5,875 / 6,157 validation rows (**95.4198%**) and 8,825 training rows. Thus the validation score is not simulation-case-disjoint and shares atmospheric/farm simulation conditions across splits.
- The 735-row five-turbine test is genuinely separate at the operating-case/layout level and is the stronger evaluation. It is not independent physical validation: the turbine, controller and FAST.Farm physics remain the same. This exact limitation is also raised in the public WES discussion comment [10.5194/wes-2026-191-CC1](https://doi.org/10.5194/wes-2026-191-CC1).
- Test descriptor values remain within the train/validation range by design, so the result is interpolation into a new layout, not extrapolation or validation against measured turbine loads.

## Reproducibility and retained files

- Retained official originals: the complete 735-row independent-test HDF5, all three top-level scripts, channel dictionary, official README, four DWM model weights/scalers/metrics, grid results and one exact training NPZ. The 30,783-row training/validation HDF5 was used for the split audit and metric reproduction, but remains at the fixed Zenodo entrance rather than being mirrored in this delivery.
- `representative_rows_60.csv` is a deterministic, split-aware 60-row extraction (20 train, 20 validation, 20 independent test) carrying all 323 official channels plus source row and split.
- Representative SHA-256: `0265da5c563aa49a22e07e3eccede0dd5dc60aa0e60f71fbccfffedf0c0f4327`.
- The retained test/model subset reproduces the independent-test predictions. Re-running the train/validation leakage audit requires restoring the 30,783-row HDF5 from the fixed official ZIP. Directories advertised for all paper surrogates and all paper training/evaluation routines contain only “will be completed upon acceptance” notes, so the public package does not yet reproduce every experiment in the 75-page preprint.
- `selected_SHA256SUMS` covers every retained official file. The two averaged HDF5 SHA-256 values are:
  - training/validation: `6e1b618c1cd9344f90b8977da21a42ca665cd3cf2001b0130b23525b6945b740`
  - independent test: `30dcbed63a60898b8f44b2bbdb74bb0f52edd584e26fc4ef80e0282d8738a326`

## Recommendation

Qualifies as a new AI × mechanical main-list entry, with the paper explicitly labelled **preprint under review**, the data release dated separately, and the row-level validation leakage stated prominently. The five-turbine test, rather than the leaked row-random validation, should be the headline evaluation.
