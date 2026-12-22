# Audit: servo-motor TinyML and multi-machine drive candidates

Date checked: 2026-12-22 (Shanghai)

## A. Embedded LSTM-autoencoder for FFT-guided BLDC motor fault detection

João P. Matos-Carvalho, Francisco Damião, Stefano Frizzo Stefenon, Laio Oriel Seman, Abdullah Polat, Paolo Calciati and Sérgio D. Correia, *Discover Artificial Intelligence*, volume 6, article 1014, 2026-12, DOI [10.1007/s44163-026-01397-8](https://doi.org/10.1007/s44163-026-01397-8). The institutional record identifies peer-reviewed status and month-only December 2026 publication; do not infer a specific day.

**Experiment:** reconstruction-based LSTM autoencoder deployed through STM32 X-CUBE-AI on an STM32H563. Three-phase current signals are selected around steady state and FFT-guided downsampled to 625 Hz. Reported mean accuracy is 96.04% across runs, with sub-second inference, 70 kB RAM and 490 kB Flash. This is a genuine constrained-device experiment.

**Data limitation:** the factory Normal/Abnormal BLDC dataset has no public dataset DOI, version, file inventory, sample/unit count or dataset licence in the checked institutional/publisher record. The article PDF's CC BY-NC-ND licence is not a licence for the factory data. Exclude from the formal paper–dataset list until the data or a documented access protocol is released.

**Non-equivalence:** do not pair this BLDC study with the Mendeley dataset in section B. That dataset was separately collected on a brushed 3PI12.06 PM DC servo motor.

## B. Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor, v14

Zhilevski, Slavov and Yordanov, Mendeley Data v14, published 2026-12-14, DOI [10.17632/g28trvywnx.14](https://doi.org/10.17632/g28trvywnx.14), [versioned record](https://data.mendeley.com/datasets/g28trvywnx/14). Licence: CC BY 4.0.

**Apparatus and scale:** brushed PM DC servo 3PI12.06 (55 V, 12.5 A, 2.7 N·m, 2,000 rpm), ELL 14010 four-quadrant thyristor converter, no external mechanical load. Acquired at Technical University of Sofia, 2026-06-15 to 2026-06-25. Four modalities: oscilloscope armature-current BIN (volts proportional to current; conversion factor to amperes not recorded), vibrometer WAV (44.1 kHz/16-bit stereo), smartphone M4A audio and vibrometer spot readings XLS. Four operating states × reversal/no-reversal × up to 13 speed setpoints give 98 operating points. Each sensor was recorded once per point, sequentially, not synchronously; these are not independent repetitions. The record reports 385 measurement files quality-checked.

**Integrity/gaps:** quality folder contains automated checks, SHA-256 checksums and a Python reader. One current file (normal with reversal at 100%) is incomplete and seven low-speed spot-measurement files are missing. Foundation loosening was not quantitatively measured.

**AI gate:** linked Data in Brief article DOI [10.1016/j.dib.2026.113451](https://doi.org/10.1016/j.dib.2026.113451) is a dataset descriptor. The checked sources do not establish an AI model trained and evaluated on this dataset. Keep as a high-priority dataset-only candidate, not a formal main-list entry.

## C. Experimentally Validated Adaptive Digital Twin for AI-Driven Fault Diagnosis and Predictive Health Monitoring of Multi-Machine Electric Drive Systems

Somayeh Soroush et al., *Machines* 14(10), 1126, published 2026-10-01, DOI [10.3390/machines14101126](https://doi.org/10.3390/machines14101126). Article licence: CC BY.

**Physical experiment:** Lucas-Nülle coupled platform with synchronous motor SM1, synchronous generator SG and synchronous motor SM2 (each 0.3 kW). The twin is calibrated/validated under five load conditions. Mean RMSE: torque 0.0391 N·m, current 0.1079 A, voltage 0.4555 V; mean NRMSE 4.16%.

**AI experiment:** Ensemble classifier on an eight-dimensional residual vector reports 98.61% test accuracy and macro-F1 0.9718; ANN 98.15%, SVM 97.69%. A stratified 70/30 holdout and training-only standardization are reported. However, current-sensor, voltage-sensor and torque-degradation faults are model-injected, not hardware-induced. Healthy-class recall is 84.6%; 15.4% of healthy test samples are misclassified as torque faults. The prognostic indicator is not RUL because there are no run-to-failure trajectories.

**Data limitation:** the data statement says original contributions are included in the article and further inquiries should go to the corresponding author. No versioned raw time-series archive or independently reusable dataset licence is linked. The 70/30 split is at derived feature-sample level and no grouping manifest by load condition/acquisition run is supplied; correlated samples may cross the split. Do not interpret 98.61% as generalization to unseen machines or real physical faults.

## Decision

A fails the accessible/licensed original-data gate; B lacks a verified AI experiment on the dataset; C uses model-injected faults and does not expose a versioned raw dataset/split manifest. No P/D identifiers, index edits, downloads, derived subsets or local checksums are claimed.
