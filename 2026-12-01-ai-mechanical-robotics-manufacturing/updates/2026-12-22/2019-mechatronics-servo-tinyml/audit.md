# Audit: servo-motor TinyML and multi-machine drive candidates

Date checked: 2026-12-22 (Shanghai)

## A. Embedded LSTM-autoencoder for FFT-guided BLDC motor fault detection

**Bibliographic record.** João P. Matos-Carvalho, Francisco Damião, Stefano Frizzo Stefenon, Laio Oriel Seman, Abdullah Polat, Paolo Calciati and Sérgio D. Correia, *Discover Artificial Intelligence*, volume 6, article 1014, 2026-12, DOI [10.1007/s44163-026-01397-8](https://doi.org/10.1007/s44163-026-01397-8). The institutional research record identifies it as peer-reviewed and published in December 2026; do not infer a specific day from the month-only publication metadata.

**Actual AI experiment.** A reconstruction-based LSTM autoencoder is deployed through STM32 X-CUBE-AI on an STM32H563 microcontroller. The pipeline uses three-phase current measurements, steady-state selection and FFT-guided downsampling to 625 Hz. The institutional record reports 96.04% mean accuracy across runs, sub-second inference, 70 kB RAM and 490 kB Flash. This is unusually relevant to embedded mechatronics because it reports an actual constrained target rather than only desktop inference.

**Data limitation.** The abstract and institutional record describe factory datasets with nominal and faulty BLDC motors but provide no public dataset DOI, version, file inventory, unit count, or dataset licence. The article PDF itself is CC BY-NC-ND; that does not license the factory data. Thus the AI result is real but its underlying original data are not publicly accessible/reproducible from the checked source. Exclude from the formal paper–dataset main list; retain as a paper-only candidate until the authors release data or an access protocol.

**Critical non-equivalence.** Do not attach the Mendeley brushed-DC servo dataset in section B to this BLDC study. BLDC and brushed PM DC are different motor types and the paper's abstract explicitly refers to factory BLDC production data. The Mendeley resource is separately authored and acquired on a brushed 3PI12.06 motor.

## B. Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor, v14

**Canonical record.** Zhilevski, Slavov and Yordanov, Mendeley Data v14, published 2026-12-14, DOI [10.17632/g28trvywnx.14](https://doi.org/10.17632/g28trvywnx.14), [versioned record](https://data.mendeley.com/datasets/g28trvywnx/14). Licence shown on the record: CC BY 4.0.

**Original apparatus and scale.** Brushed PM DC servo motor 3PI12.06, rated 55 V, 12.5 A, 2.7 N·m and 2,000 rpm; ELL 14010 four-quadrant thyristor converter; no external mechanical load. Data acquired at Technical University of Sofia, 2026-06-15 to 2026-06-25. Four sensor modalities: oscilloscope armature-current BIN waveforms (volts proportional to current; conversion factor to amperes not recorded), vibrometer WAV at 44.1 kHz/16-bit stereo, smartphone M4A audio, and vibrometer spot readings in XLS. Four operating states × reversal/no-reversal × up to 13 speed setpoints give 98 operating points. Each sensor was recorded once per operating point, sequentially rather than synchronously. The record says 385 measurement files were quality-checked.

**Integrity and gaps.** The v14 record describes a quality folder with automated integrity checks, SHA-256 checksums and a Python reader. One current file (normal with reversal at 100%) is incomplete and seven low-speed spot-measurement files are missing. The manually loosened foundation condition has no measured loosening magnitude. The recordings are condition-matched, not time-synchronized and not independent repeated trials. These facts constrain multimodal fusion and inferential statistics.

**AI experiment gate.** The linked article is Data in Brief DOI [10.1016/j.dib.2026.113451](https://doi.org/10.1016/j.dib.2026.113451), a dataset descriptor. The checked record does not establish an AI model trained and evaluated on this dataset. The dataset itself is openly accessible and reusable under CC BY 4.0, but the required paper–data–AI experiment linkage is missing. Keep it as a high-priority dataset-only candidate, not a formal main-list entry. A future reproducibility project could build grouped operating-condition baselines, but must not claim that as a published experiment.

## C. Experimentally Validated Adaptive Digital Twin for AI-Driven Fault Diagnosis and Predictive Health Monitoring of Multi-Machine Electric Drive Systems

**Bibliographic record.** Somayeh Soroush et al., *Machines* 14(10), 1126, published 2026-10-01, DOI [10.3390/machines14101126](https://doi.org/10.3390/machines14101126). Article licence is CC BY.

**Physical experiment.** Lucas-Nülle coupled platform with synchronous motor SM1, synchronous generator SG and synchronous motor SM2 (each rated 0.3 kW); the digital twin is calibrated/validated against five load conditions. Reported mean RMSEs: torque 0.0391 N·m, motor current 0.1079 A, motor voltage 0.4555 V; mean NRMSE 4.16%.

**AI experiment.** An Ensemble classifier over an eight-dimensional digital-twin residual feature vector reports test accuracy 98.61%, macro-F1 0.9718; ANN 98.15%, SVM 97.69%. The article states a stratified 70/30 holdout and training-only standardization. Healthy measured data are used to validate the twin, then current-sensor, voltage-sensor and torque-degradation faults are injected in the model. The authors explicitly state these are simulated fault conditions, not hardware-induced faults. Healthy-class recall is 84.6%, with 15.4% of healthy samples misclassified as torque faults. No run-to-failure trajectory exists, so the prognostic indicator is not RUL.

**Data availability and unit limitation.** The statement says original contributions are included in the article and further inquiries should go to the corresponding author. The paper gives 45 calibration operating points and five load conditions, but the checked source does not expose a versioned raw time-series dataset/download archive or an independently reusable dataset licence. The 70/30 split is at the derived feature-sample level; the article does not provide a grouping manifest by load condition or acquisition run. Repeated or highly correlated samples from the same operating condition may therefore cross the split. Do not interpret 98.61% as generalization to unseen physical machines or real injected hardware faults.

## Decision

All three are useful mechatronics leads, but each fails a different mandatory gate:
- A: no accessible/licensed original factory dataset;
- B: accessible licensed dataset, but no verified AI experiment on that dataset;
- C: real calibration experiment and AI classifier, but fault labels are model-injected and no versioned raw dataset/split manifest is exposed.

No P/D identifiers, no index edit, no data download, no derived subset and no checksum are claimed.
