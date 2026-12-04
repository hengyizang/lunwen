# Simulation Dataset for Battery Current-Based Fault Diagnosis in Electric Vehicle Traction Systems

## 1. Dataset overview

This dataset was developed to investigate the diagnostic potential of battery terminal current for detecting and identifying multiple faults in electric vehicle (EV) traction systems under varying operating conditions.

The dataset contains 382 numerical simulation scenarios, including healthy operating conditions and six fault categories affecting the induction motor, power inverter, and measurement sensors.

Battery terminal current and motor phase-A current are provided for comparative investigations of current-based fault diagnosis.

The dataset includes processed time-domain current signals, scenario metadata, spectral features, a fixed training and testing partition, and a standalone MATLAB script for spectral feature reproduction and numerical validation.

## 2. Simulation model

The data were generated using a MATLAB/Simulink model of an electric vehicle traction system comprising:

- Lithium-ion battery.
- DC-link capacitor.
- Three-phase voltage source inverter (VSI).
- 50 kW induction motor.
- Direct torque control (DTC).
- Outer speed control loop.
- Longitudinal vehicle dynamics model.

Different operating conditions were investigated by varying the reference speed, road slope, and wind speed.

Faults were injected during system operation.

## 3. Dataset composition

The dataset contains 382 scenarios distributed across seven diagnostic classes.

| Diagnostic class | Total | Training | Testing |
|---|---:|---:|---:|
| Healthy | 143 | 100 | 43 |
| Stator inter-turn short circuit (ITSC) | 48 | 33 | 15 |
| Motor phase loss | 21 | 15 | 6 |
| Inverter open-switch fault | 21 | 15 | 6 |
| Inverter switch stuck-on fault | 21 | 15 | 6 |
| Current sensor fault | 64 | 45 | 19 |
| Speed sensor fault | 64 | 45 | 19 |
| **Total** | **382** | **268** | **114** |

Current sensor faults include bias and failure conditions.

Speed sensor faults include drift and failure conditions.

The internal label "ShortCircuit" corresponds to the inverter switch stuck-on fault category.

Each scenario is identified by a unique SampleID.

## 4. Simulation and signal acquisition parameters

| Parameter | Value |
|---|---|
| Simulation duration | 4 s |
| Fault injection time | 1.6 s |
| Original sampling time | 2 µs |
| Original sampling frequency | 500 kHz |
| Analysis window start | 2.6 s |
| Analysis window end | 3.6 s (exclusive) |
| Analysis window duration | 1 s |
| Shared sampling frequency | 5 kHz |
| Samples per shared signal | 5000 |
| Current measurement unit | A |
| Number of recorded current types provided | 2 |

No fault is injected in healthy scenarios.

## 5. Dataset organization

The dataset is organized into four main directories.

**01_Resampled_Signals**

- Battery_Current_5kHz.mat
- Motor_PhaseA_Current_5kHz.mat
- Battery_Current_Interpolated_5kHz.mat
- Motor_PhaseA_Interpolated_5kHz.mat

**02_Dataset_Metadata**

- Dataset_Metadata.csv
- Dataset_Metadata.mat
- Train_Test_Split.csv
- Class_Distribution.csv

**03_Spectral_Features**

- Battery_Current_Features.csv
- Battery_Current_Features.mat
- Motor_PhaseA_Features.csv
- Motor_PhaseA_Features.mat

**04_MATLAB_Codes**

- Reproduce_Spectral_Features.m

**README.txt**

Documentation describing the dataset structure, processing methodology, and reproduction procedure.

## 6. Shared current signals

To reduce storage requirements while preserving the information required for spectral feature extraction, the shared dataset contains two processed versions of each current signal.

The original full-length signals acquired at 500 kHz are not included.

Each shared current matrix contains 382 rows and 5000 columns.

Each row represents one simulation scenario, and each column represents one time sample.

| File | Main signal variable | Processing method |
|---|---|---|
| Battery_Current_5kHz.mat | BatteryCurrent | Anti-aliasing resampling |
| Motor_PhaseA_Current_5kHz.mat | MotorPhaseA | Anti-aliasing resampling |
| Battery_Current_Interpolated_5kHz.mat | BatteryInterpolated | Linear interpolation |
| Motor_PhaseA_Interpolated_5kHz.mat | MotorInterpolated | Linear interpolation |

The shared signals are stored before DC-component removal, windowing, and FFT computation.

The SampleID variable identifies the scenario associated with each row.

The relative time vector spans 0 to 0.9998 s, corresponding to the one-second analysis window beginning at 2.6 s.

## 7. Dataset metadata

The metadata files contain 17 variables describing the simulation scenarios, operating conditions, diagnostic labels, and signal acquisition parameters.

| Variable | Description |
|---|---|
| SampleID | Unique simulation scenario identifier |
| DatasetSplit | Training or testing assignment |
| FaultType | Detailed original fault label |
| FaultClass | Merged seven-class diagnostic label |
| FaultLabel | Binary label: 0 for healthy and 1 for faulty |
| ReferenceSpeed | Reference speed used in the simulation |
| WindSpeed | Wind speed operating condition |
| RoadSlope | Road slope operating condition |
| PolePairs | Number of motor pole pairs |
| FundamentalFrequencyHz | Reference fundamental frequency used for spectral order calculation |
| SimulationDuration_s | Total simulation duration in seconds |
| FaultTime_s | Fault injection time in seconds |
| OriginalSamplingFrequency_Hz | Original signal sampling frequency |
| SharedSamplingFrequency_Hz | Shared signal sampling frequency |
| AnalysisStart_s | Analysis window starting time |
| AnalysisEnd_s | Exclusive analysis window ending time |
| SamplesPerSignal | Number of samples in each shared signal |

For healthy scenarios, FaultTime_s is represented by NaN in the MATLAB metadata because no fault is injected.

The SampleID variable provides the common identifier linking the metadata, current signals, spectral features, and training/testing assignments.

## 8. Spectral feature extraction

Three spectral feature representations are provided for each current signal.

### 8.1 Dominant Spectral Peak Features (DSPF20)

DSPF20 consists of 20 features representing the spectral orders and magnitudes of ten selected dominant spectral peaks.

The processing procedure comprises:

1. Linear interpolation onto a uniform 5 kHz sampling grid.
2. DC-component removal.
3. FFT computation using a rectangular analysis window.
4. Single-sided amplitude spectrum calculation.
5. Conversion of frequency into spectral order using the reference fundamental frequency.
6. Selection of spectral components within the order range from 0.5 to 20.
7. Dominant peak selection with a minimum order separation of 0.5.
8. Ranking of the selected components by descending magnitude.

When fewer than ten suitable local peaks are available, additional spectral components are selected according to their magnitudes while preserving the minimum order separation.

The resulting features are stored as ten order–magnitude pairs.

### 8.2 Global Spectral Statistical Features (GSSF14)

GSSF14 consists of 14 features describing the global spectral distribution.

The processing procedure comprises:

1. Anti-aliasing resampling at 5 kHz.
2. DC-component removal.
3. Application of a periodic Hann window.
4. FFT computation and single-sided amplitude spectrum calculation.
5. Selection of positive-frequency components up to 500 Hz.
6. Extraction of the following spectral descriptors.

| Feature | Description |
|---|---|
| SpecMean | Mean spectral magnitude |
| SpecStd | Standard deviation of spectral magnitudes |
| SpecSkewness | Spectral magnitude skewness |
| SpecKurtosis | Spectral magnitude kurtosis |
| SpecTotalEnergy | Sum of squared spectral magnitudes |
| SpecEnergyLow | Spectral energy in the range 0 < f ≤ 50 Hz |
| SpecEnergyMid | Spectral energy in the range 50 < f ≤ 200 Hz |
| SpecEnergyHigh | Spectral energy in the range 200 < f ≤ 500 Hz |
| SpecCentroid | Power-weighted spectral centroid |
| SpecSpread | Power-weighted spectral spread |
| SpecEntropy | Normalized spectral entropy |
| SpecFlatness | Spectral flatness |
| SpecRolloff85 | Frequency containing 85% of cumulative spectral energy |
| SpecCrestFactor | Ratio of maximum spectral magnitude to RMS spectral magnitude |

The exact mathematical implementation is provided in the accompanying MATLAB script.

### 8.3 Combined Spectral Features (CSF34)

CSF34 combines the two complementary spectral representations:

CSF34 = DSPF20 + GSSF14

The first 20 feature columns correspond to DSPF20, and the remaining 14 feature columns correspond to GSSF14.

Each current type is therefore represented by a spectral feature matrix containing 382 scenarios and 34 features, excluding the metadata columns.

## 9. Training and testing partition

A fixed partition is provided to support consistent comparisons between battery terminal current and motor phase-A current.

- Training set: 268 scenarios.
- Testing set: 114 scenarios.
- Overlapping SampleIDs: 0.

For binary fault detection, all 382 scenarios are considered.

For six-class fault identification, only faulty scenarios are considered:

- Faulty training scenarios: 168.
- Faulty testing scenarios: 71.

The same scenario assignments are provided for both current types.

Users are encouraged to preserve the supplied partition when conducting comparative diagnostic investigations.

## 10. Diagnostic framework

The associated research investigates a hierarchical two-stage diagnostic framework combining Random Forest (RF) and Artificial Neural Network (ANN) classifiers.

The framework comprises:

- Stage 1: Binary fault detection using RF and CSF34.
- Stage 2: Six-class fault identification using ANN and GSSF14.

The dataset can also be used to investigate alternative machine learning algorithms, feature selection methods, and signal processing approaches.

The supplied MATLAB script reproduces the spectral feature extraction stage. It does not retrain or evaluate the complete RF–ANN classification framework.

## 11. Reproduction instructions

Software requirements:

- MATLAB.
- Signal Processing Toolbox.
- Statistics and Machine Learning Toolbox.

To reproduce the spectral features:

1. Download the dataset and preserve its directory structure.
2. Open MATLAB.
3. Open Reproduce_Spectral_Features.m from the 04_MATLAB_Codes directory.
4. Run the script.
5. Review the numerical validation results displayed in the MATLAB Command Window.

The script automatically locates the shared signal files, metadata, and reference spectral feature matrices using relative paths.

No original Simulink model, high-frequency simulation files, or previously initialized workspace variables are required.

The script generates validation reports in a directory named Reproduction_Results without modifying the original dataset files.

## 12. Numerical validation

The standalone MATLAB script was successfully executed using the shared dataset files.

All spectral features were independently reconstructed and compared against the corresponding reference feature matrices.

| Feature representation | Matched values | Agreement | Maximum absolute error |
|---|---:|---:|---:|
| Battery DSPF20 | 7640/7640 | 100% | 0 |
| Battery GSSF14 | 5348/5348 | 100% | 0 |
| Motor DSPF20 | 7640/7640 | 100% | 0 |
| Motor GSSF14 | 5348/5348 | 100% | 0 |
| Battery CSF34 | 12988/12988 | 100% | 0 |
| Motor CSF34 | 12988/12988 | 100% | 0 |

Overall numerical validation:

- Validated scenarios: 382.
- Total distinct feature values compared: 25,976.
- Matched feature values: 25,976.
- Numerical agreement: 100%.
- Maximum absolute error: 0.
- Observed feature extraction time: 0.86 s.

The comparison used an absolute tolerance of 10⁻⁸ and a relative tolerance of 10⁻⁶.

Exact numerical agreement was observed in the reported validation run. Execution time and floating-point results may vary across MATLAB versions and computing platforms.

These results demonstrate that the shared reduced-size signals preserve the information required to reproduce the supplied spectral feature matrices.

## 13. Intended applications

The dataset may support research in:

- Electric vehicle traction system fault diagnosis.
- Battery terminal current-based condition monitoring.
- Induction motor fault diagnosis.
- Power inverter fault diagnosis.
- Sensor fault detection and identification.
- Spectral signal processing.
- Machine learning-based fault classification.
- Spectral feature selection and comparison.
- Comparative evaluation of diagnostic current signals.

## 14. Limitations and reproducibility scope

All data were generated through numerical simulations. No experimental measurements or real-world vehicle recordings are included.

Only the processed one-second current segments sampled at 5 kHz are provided. The original full-length, high-frequency signals and the complete Simulink model are not included.

The shared dataset represents the selected reconstructed signal and feature version. An internal comparison identified