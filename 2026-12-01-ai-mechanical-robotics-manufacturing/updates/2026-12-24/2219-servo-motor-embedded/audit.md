# AI × Mechatronics — brushed DC servo and embedded BLDC anomaly detection

Audit date: 2026-12-24 (Asia/Shanghai)

## Status and inclusion decision

This is a substantive version/publication update for the brushed-DC-servo resource previously seen at Mendeley V12. The current Mendeley record is **V13**, DOI **10.17632/g28trvywnx.13**, published 2026-10-12. A related *Data in Brief* descriptor is online 2026-11-19 (DOI **10.1016/j.dib.2026.113451**; journal issue metadata says Aug 2026). These dates must not be conflated.

**Main-list gate:** the brushed-DC-servo descriptor documents a reusable raw dataset but reports no AI model benchmark or trained-model experiment on that dataset. Therefore keep it as a high-value *dataset candidate / experiment-ready resource*, not yet as a fully qualified main-list AI-experiment entry. The separate BLDC embedded study below is a qualified AI experiment, but its factory dataset is different and is not openly downloadable; do not imply that it validates the brushed-DC dataset.

## Dataset candidate: Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor

- Authors: Marin Zhilevski, Danail Slavov, Nikolay Yordanov; Technical University of Sofia.
- Current record inspected: Mendeley Data V13, DOI 10.17632/g28trvywnx.13; published 2026-10-12.
- Data paper: *Multi-sensor condition-monitoring dataset of a brushed DC servo motor*, Data in Brief 69 (article 113451), DOI 10.1016/j.dib.2026.113451; e-published 2026-11-19. PubMed indexes the collection month as Aug 2026; use the explicit e-publication date for online-publication chronology.
- Data acquisition: 2026-06-15 to 2026-06-25, Technical University of Sofia.
- Official access: https://data.mendeley.com/datasets/g28trvywnx/13
- License: CC BY 4.0, as stated on the versioned Mendeley record and in the article's file inventory.
- Motor/drive: brushed PM DC servo 3PI12.06, ELL 14010 four-quadrant thyristor converter; 55 V, 12.5 A, 2.7 N·m, 2000 rpm; no external mechanical load.
- Coverage: 8 conditions (four states × with/without direction reversal), up to 13 speed setpoints (1–100% rated speed), 98 condition × speed operating points.
- States: normal, deliberately loose foundation, suboptimal speed-regulator tuning, suboptimal current-regulator tuning.
- Modalities/formats: armature-current BIN (1 MS/s; volts proportional to current, conversion factor to amperes not recorded), vibrometer WAV (44.1 kHz, 16-bit stereo), smartphone M4A, vibrometer spot measurements XLS (velocity/acceleration/displacement), plus metadata, oscilloscope setup, README, quality-check script and SHA-256 list.
- Inventory described by the data paper: 386 files (98 BIN, 98 WAV, 98 M4A, 91 XLS, one STP) plus documentation and quality folder. The versioned page's detailed procedure says 385 measurement files passed automated checks; one current capture is incomplete and seven low-speed spot-measurement files are missing. Preserve both counts and the discrepancy context; do not silently report 386 complete measurements.
- Reproducibility: repository includes per-file metadata, QC script/readers, requirements, per-file QC results and SHA-256 checksums. Each sensor is recorded sequentially at the same operating point, not simultaneously; the modalities are matched by condition but not time-synchronized and are not independent repetitions.
- Experimental unit: one motor, one test rig, 98 condition-speed points, each modality captured once per point. Do not treat 98 points or windows as independent motors.
- Recommended validation: group by operating point and leave one speed level/condition out; because there is only one physical motor and no independent repetitions, no claim of cross-motor generalization is supported. Treat manual looseness as weakly quantified (four bolts loosened by hand; degree not measured). Controller-tuning faults are control-setting changes, not physical component failures.
- The data paper explicitly recommends grouped splits such as leave-one-speed-out. Do not randomly split overlapping windows across train/test.

## Separate qualified AI experiment: embedded BLDC production-line anomaly detection

- Paper: *Embedded LSTM-autoencoder for FFT-guided BLDC motor fault detection*.
- DOI: 10.1007/s44163-026-01397-8; published online 2026-06-20.
- Publisher: https://link.springer.com/article/10.1007/s44163-026-01397-8
- Dataset is a separate factory dataset: 181 nominal and 181 abnormal motor units/recordings, each approximately 14 s at 20 kHz. Signals collected include three-phase currents, torque, vibration and noise; embedded model uses only three-phase currents. The authors state that data will be provided on request; no public download URL or dataset license was found.
- Model/task: LSTM autoencoder for one-class anomaly detection; FFT-guided decimation to 625 Hz, steady-state interval selection, 128 × 3 windows; deployed via X-CUBE-AI on STM32H563.
- Evaluation: split at motor level (not window level); nominal motors divided into training, validation and nominal test; abnormal motors reserved for test-time anomaly analysis. This is a meaningful leakage control.
- Reported mean accuracy: 96.04% ± 0.81% across runs. MCU footprint about 70 kB SRAM and 490 kB Flash; inference 450–500 ms/window, end-to-end cycle about 750 ms.
- Limitations: only known production conditions and one product family; no broader motor-type/fault robustness. Accuracy for an anomaly detector needs to be read with its class composition and threshold procedure; do not equate it with balanced multiclass accuracy. The factory dataset is request-only and separate from the public brushed-DC-servo dataset.

## Research use

The public brushed-DC resource is suitable for a controlled benchmark on sensor modality comparison, speed-conditioned anomaly detection, condition recognition, and domain shift across operating points. Because sensor streams are sequentially acquired rather than synchronized, do not describe them as synchronized multimodal fusion. Because the motor is unloaded and singular, state this limitation in any derived benchmark.

No raw files were downloaded or redistributed in this audit; no new checksum was calculated. Existing author-provided SHA-256 values are present in the official dataset quality folder.
