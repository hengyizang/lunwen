# P248 / D461 — BEACON bearing robustness and AITHE raw-data linkage

Audit date: 2026-12-11 (Asia/Shanghai)

## Decision
Admit P248 and D461. P248 is a newly published AI-method paper; D461 is an older, independently released raw dataset newly linked to this paper. Do not treat the dataset as newly released in 2026.

## P248 — paper
Ji, J., Xiao, L., Ma, J., Ping, M., Wang, Z., & Li, C. “BEACON: continuous-depth convolution for bearing fault diagnosis.” Scientific Reports (Article in Press), published online 2026-12-03. DOI: https://doi.org/10.1038/s41598-026-83237-4. Received 2026-08-06; accepted 2026-11-27. The online-first date, not a future issue date, is used.

Method: three NODEBlockConv1D blocks (32/64/128 channels), Neural ODE integration with Dormand–Prince 5(4), followed by temporal pooling and a lightweight classifier. DSNA independently samples a cosine-scaled noise level per training example and applies Gaussian perturbation, uniform jitter and pointwise masking. Main settings: Adam, LR 1e-3, batch 16, 50 epochs; Python 3.12, PyTorch 2.12.0, TorchDyn 1.0.6; RTX 4090. Matched CNN, residual, wide-kernel and residual-shrinkage controls plus component/strength ablations.

## Raw data and experimental units
- CWRU: official Case Western Reserve University Bearing Data Center raw MATLAB recordings, 12 kHz drive-end signals. The paper uses 1,741 non-overlapping 2,048-point windows, 10 classes, 30 distinct source records and held-out load/record protocols. Load 2 is excluded after auditing duplicated normal baseline arrays (official files 98 and 99). No source record or raw interval crosses a split. This is recording/load holdout, not physical-bearing holdout or independent-rig transfer.
- AITHE: Mendeley Data v1, DOI 10.17632/6x5s5hm6kr.1, originally published 2021-11-24. The official package contains Data.mat (1.98 MB), Targets.mat (204 B), and a setup image; CC BY 4.0. The paper uses a released tensor of shape 178 × 1 × 3571, nine classes, 17.85 kHz, 1,900 rpm. Three repeated stratified five-fold partitions (seeds 2026–2028); each outer training fold reserves 20% validation, yielding 113–114 train, 29 validation and 35–36 test rows. No exact duplicate rows were found, but acquisition/recording IDs are absent, so independence at recording level cannot be certified.
- The paper's Data Availability statement says supporting data are available from the corresponding author on reasonable request; the CWRU and AITHE source datasets themselves are separately accessible from their official repositories. The paper does not republish those source datasets.

## Results and interpretation
Clean ODE accuracy: CWRU 84.47 ± 9.82%; AITHE 95.30 ± 3.82%. Clean ODE+DSNA: CWRU 77.54 ± 6.53%; AITHE 92.17 ± 6.43%. Thus DSNA reduces clean accuracy in the main configuration.
At 10 dB Gaussian noise, the same ODE backbone with augmentation rises from 33.67% to 75.41% on CWRU and 47.01% to 90.49% on AITHE. ODE prediction agreement at 10 dB rises from 39.2% to 96.1% on CWRU and 47.6% to 92.7% on AITHE. These are controlled synthetic-noise tests, not field-noise or sensor reliability tests.
The paper explicitly states CWRU load separation does not establish independence of physical fault specimens or transfer to a new rig. AITHE lacks acquisition identifiers. Repeated folds share the same finite pool; fold/seed repetitions are not independent new physical experiments. The paper's code availability statement points to Zenodo DOI 10.5281/zenodo.22907746; the DOI is recorded as author-stated, but its landing page/file accessibility was not independently confirmed in this audit.

## Reproducibility and limitations
Exact CWRU record IDs, offsets, checksums and indices are said to be retained by the authors. The full training protocol and software versions are disclosed. However, code DOI resolution and downloadable code files require a separate verification; the paper's data availability statement is request-based. Do not claim complete one-click reproduction until code and manifests are fetched and tested.
No raw data were downloaded, extracted, cleaned, mirrored or re-distributed in this batch. No new local SHA-256 was computed. The small AITHE files are legally eligible for reuse under CC BY 4.0, but no binary extraction was completed here.

## Related resources not added
- TacClaw-Infinity/Daimon-Infinity is already P217/D231; no duplicate registration.
- TouchAtlas / TouchCompass (arXiv:2612.13532, first submitted 2026-12-08) reports 32,081 trajectories, 105 tasks, 26 contact behaviors and real-robot TouchCompass scores 73.75 (79.75 with TouchAtlas pretraining). However the paper says the full dataset and code will be released upon publication, and the official project page did not expose a verified download or license in this check. Keep as a watch item, not a main-list dataset.
- TacClaw public subset remains CC BY-NC-SA 4.0 and is already recorded; do not copy it again.
