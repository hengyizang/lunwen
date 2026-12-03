# Revised wheel-level diagnosis reproducibility package

Status: release candidate with reserved DOI 10.17632/jgh87tpkmn.1 (not yet activated; will be activated upon publication). This package supports the revised ASC manuscript. It is not the dataset at DOI 10.17632/n5rzmpx7zx.2, which accompanies the earlier protocol.

## Contents and unpacking
Unzip all five archives into the same empty directory, preserving paths:
- code_results.zip (this archive): code, manifests, checkpoints, predictions, README.
- simulation_data_part1.zip: observation windows for run01-run09.
- simulation_data_part2.zip: observation windows for run10-run18 and remaining data.
- measured_support.zip: healthy measured CAN records, DBC and speed-agreement check.
- external_hydraulic_validation.zip: preprocessing, fixed group split, 15 training runs, checkpoints and predictions on the UCI hydraulic benchmark.

Do not extract into the original experiment archive. MANIFEST.json gives SHA-256 hashes of every payload file in code_results.zip. Original snapshots remain untouched; three path adaptations are recorded in PORTABILITY_CHANGES.json. Historical embedded paths in result metadata are provenance, not required runtime locations.

- main39/run01..run18: 234 integrated trajectories, 702 class–run combinations, 15,444 windows; 5,148 windows per train/validation/test split.
- main39/training: 12 original benchmark checkpoints and saved predictions.
- main39/representation_ablation: six additional representation checkpoints.
- main39/independent_realizations: six new realizations, 78 trajectories, 5,148 windows and evaluation of 12 frozen representation checkpoints.
- real_background_sensor_20261023 and real_aligned_50hz: synthetic sensor corruption on measured healthy backgrounds; not measured actuator faults.
- CAN_raw and check_can_agreement.py: source records/DBC for speed agreement.

## Data format
windows_actual.bin and windows_reference.bin contain little-endian float32. Read with numpy.fromfile(..., dtype='<f4').reshape(-1,1000,21), then transpose to (window,channel,time) if needed. Each manifest row identifies its window, class and run. Sampling is 1 kHz; windows last 1 s with 0.5 s stride. Channel order: vehicle speed; longitudinal and lateral body-velocity derivatives; body yaw rate; roll and pitch; six wheel speeds; six motor torques; front, middle and rear steering. Wheel order is FL,FR,ML,MR,RL,RR. See generation source for units and class_map.json for labels. In the reference input version, six torque observations are replaced by noise-free upstream motor states. Training normalization is stored in each best.pt checkpoint.

## Quick checks (no training)
python verify_payload.py
python verify_saved_predictions.py
python check_can_agreement.py

## Evaluation and regeneration
Install dependencies in requirements.txt in a suitable Python environment. environment_packaging_runtime.json records the packaging environment; recorded training results separately identify their original torch version/device. To re-evaluate frozen checkpoints:
python main39/independent_realizations/evaluate_fixed.py
This writes regenerated confirmation outputs in the extracted copy. Load only the trusted supplied checkpoints, because their format contains Python objects.
For sensor-background reproduction:
python real_background_sensor_20261023/analysis/run_sensor_background.py
This regenerates its outputs from the five aligned healthy records. Training scripts live in main39/src/train_full.py and main39/representation_ablation/src/train_ablation.py. They reuse existing result files; move training outputs to a backup in your extracted copy before requesting a fresh training run. Do not remove the source archive.

MATLAB R2023a was used for dynamics generation. Add main39/src to the MATLAB path and run generate_full_run(i) for i=1:18 in a separate extracted copy. Existing completed runs are intentionally reused. Confirmation generation uses its own src/generate_full_run.m (different seeds); use a separate MATLAB session/path to avoid resolving the original generator. For audit_full.py, make matlab available on PATH or set MATLAB_EXECUTABLE to the executable.

## Scientific scope
Run separation keeps paired trajectories and overlapping windows together. Seed variation describes optimization variability, not independent vehicles. Confirmation concerns new stochastic realizations in the same model family. CAN speed agreement is not absolute metrological calibration; synthetic sensor corruptions do not constitute measured actuator-fault validation.

## License
Code and data are released under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). MATLAB and Python third-party dependencies are not bundled.
