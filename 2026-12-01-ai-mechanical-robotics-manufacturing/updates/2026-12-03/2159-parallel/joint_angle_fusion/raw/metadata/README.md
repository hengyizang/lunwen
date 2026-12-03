# Joint angles from a mobile markerless application, an IMU and optical motion capture: aligned recordings (v1)

Data and analysis code for:

> Deepa Sri, R.; Kumar, S.P.; Saranya, S.; Kavitha, A. Fusion of a Mobile Markerless Motion Capture Application and an Inertial Sensor for Joint Angle Measurement: Three-System Comparison Against Optical Motion Capture. *Sensors*, under review. The year, volume, article number and DOI will be added on publication.

Please cite the paper when you use these data.

Licence: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/

Contact: the corresponding author of the paper, S Pravin Kumar (pravinkumars@snuchennai.edu.in).

## Contents

| Path | What it is |
|---|---|
| `signals/<code>_<joint>_<side>.csv` | 180 files, one per recording: the three joint angles aligned in time and resampled to 120 Hz |
| `recordings.csv` | one row per recording: class, agreement flag, number of repetitions |
| `repetitions.csv` | one row per repetition: peak angle and range of motion (ROM) from each system and from the fused estimate |
| `participants.csv` | one row per participant: sex, age, height, body mass index |
| `code/` | the analysis scripts, reading the files above |

Participants are identified only by a random code (`S01` to `S30`). The codes carry no information about the participants and are not the codes used in any other study material. `joint` is `knee`, `shoulder` or `elbow`; `side` is `L` (left) or `R` (right).

## Participants and protocol

Thirty healthy young adults aged 18 to 24 years (19 women, 11 men), each recorded in one session. Shoulder abduction/adduction, elbow flexion/extension and knee flexion/extension were recorded on both sides, 6 recordings per participant, 180 in total; the IMU and the markers were moved to the other limb between sides. All movements were performed standing. The participant faced the tablet for the shoulder and the elbow (frontal view) and stood side-on to it for the knee (sagittal view); six or seven participants held a chair for support during knee flexion. During elbow flexion the palm faced the body and the forearm moved sideways across the front of the body. The proximal segment was controlled by instruction only and was not strapped. After 10 s in the starting position, the participant moved through the comfortable maximum range and back, about four times, at a self-selected speed.

`participants.csv`: `code`; `sex` (`F`/`M`); `age` (years, whole years; left blank for the 4 participants whose age was not shared by any other participant of the same sex, as it could identify them within the cohort); `height_cm` (cm); `bmi` (body mass index, kg/m², 0.1 resolution).

## Systems and angle definitions (Section 2.2 of the paper)

All angles are in degrees.

| Column | System | Definition |
|---|---|---|
| `mmc_deg` | Mobile markerless motion capture (MMC): Android application with MediaPipe pose estimation, tablet on a tripod 2.2 m from the participant, 640 × 480 image, non-uniform frame rate (median 25.0 Hz) | Included angle at the middle of three landmarks, in the image plane (normalised image coordinates): hip-shoulder-elbow for the shoulder, shoulder-elbow-wrist for the elbow, hip-knee-ankle for the knee. Shoulder and elbow: unsmoothed angle. Knee (sagittal view): the angle as displayed by the application, i.e., exponentially smoothed (α = 0.2) and held until it changed by 2°; the unsmoothed knee angle was not stored. |
| `imu_deg` | One inertial sensor (Xsens DOT, 60 Hz) on the distal segment: lateral distal upper arm (shoulder), lateral distal forearm (elbow) or anterior mid-shank (knee), with the positive x axis along the segment towards the proximal joint | Change of the sensor pitch angle from its rest value. Elbow and knee: 180° minus this change. Shoulder: the change itself. Assumes that the proximal segment does not move. |
| `omc_deg` | Optical motion capture (OMC, OptiTrack V120 Duo, 120 Hz, factory calibration without a user wand calibration), the reference | Included angle at the middle of three reflective markers placed on the landmarks used by the MMC application, from the three-dimensional marker positions; no segment coordinate systems or joint centres were used. |

Sign conventions that follow from these definitions:

- Knee and elbow: about 180° with the joint extended; the angle decreases with flexion. The repetition peak is the minimum angle.
- Shoulder: small with the arm at the side; the angle increases with abduction. The repetition peak is the maximum angle.

## Signals (`signals/`)

Columns: `t_s`, `omc_deg`, `mmc_deg`, `imu_deg`, `in_window`.

- `t_s`: time in seconds from the first sample of the aligned record (starts at 0), uniform steps of 1/120 s.
- Sampling: each system was resampled to a common 120 Hz grid by linear interpolation. The OMC angle was placed on its true time base from the frame times.
- Gaps are `NaN`: OMC gaps longer than 0.25 s, and samples where a system had no data after alignment (no MMC or IMU sample at that time, or the first 3.5 s of the application record, which were discarded).
- Record extent: from 2.5 s before the OMC movement window to the end of that window.
- `in_window`: 1 inside the OMC movement window, 0 before it. The movement window is where the 1 s centred moving standard deviation of the OMC angle exceeds 8°, extended by 0.5 s at each end. Waveform errors in the paper are computed inside this window.
- Alignment (Sections 2.4 and 2.5): the clocks of the three systems were not synchronised. The MMC angle was aligned to the OMC angle by the time shift that maximised their correlation coefficient within ±30 s, with at least 80% overlap, inside the OMC movement window. The IMU angle was aligned to the MMC angle by cross-correlation of these two signals only (inside the MMC movement window), so that no OMC information is needed to align the IMU; its time base is therefore that of the aligned MMC angle.

## Recording classes (`recordings.csv`)

Columns: `code`, `joint`, `side`, `class`, `both_agree`, `n_reps`, `n_samples` (rows in the signal file), `omc_window_s` (length of the OMC movement window, s), `note`.

| `class` | n | Rule (after alignment) | Use in the paper |
|---|---|---|---|
| `valid` | 162 | At least one test system (MMC or IMU) correlates with OMC at r ≥ 0.95 | Main analysis |
| `suspect` | 16 | MMC and IMU correlate with each other at r ≥ 0.95, but neither does so with OMC (the reference is suspect) | Excluded from the main analysis; used in the sensitivity analysis |
| `unusable` | 2 | Neither of the above | Not analysed; signals given for completeness, alignment not reliable |

`both_agree` = 1 when both MMC and IMU correlate with OMC at r ≥ 0.95 (150 recordings), else 0. `n_reps` is the number of repetitions in `repetitions.csv` (blank for the unusable recordings).

## Repetitions (`repetitions.csv`)

Columns: `code`, `joint`, `side`, `rep`, then `<system>_peak_deg` and `<system>_rom_deg` for `omc`, `mmc`, `imu` and `fusion_phase`.

- 754 repetitions: 688 in the 162 valid recordings and 66 in the 16 suspect recordings.
- Repetitions were detected inside the OMC movement window from the peaks of the OMC angle (prominence at least 40% of the OMC range of the recording, at least 1 s apart); each repetition runs from midway between the previous peak and this one to midway between this peak and the next (or the window edge).
- Peak: minimum (knee, elbow) or maximum (shoulder) of each system's angle within the repetition. ROM: maximum minus minimum within the repetition.
- `fusion_phase`: linear fusion of the MMC and IMU angles (Equation (2) of the paper) followed by the movement-phase correction (Equation (3)), with σ taken over the movement window of the estimate itself. These are held-out predictions: the weights and phase coefficients for each participant were learned leave-one-participant-out on the reference-valid recordings of the other participants only (also for the suspect recordings), and no OMC data of the participant were used.
- `mmc` and `imu` are the angles as recorded (aligned), without correction.

## Code (`code/`)

Python 3.12 with numpy 2.5, pandas 3.1, scipy 1.18 and scikit-learn 1.9. The scripts read the package files through `data_io.py` and write to `results/` in the package folder (set `SENSORS_FUSION_DATA` and `SENSORS_FUSION_OUT` to change these). Run them from `code/` in this order:

| Script | What it does | Main outputs |
|---|---|---|
| `e3_methods.py` | All post-collection methods, leave-one-participant-out, on the 162 valid recordings; waveform RMSE, peak bias and 95% limits of agreement, ROM error | `pred.pkl`, `methods_summary.csv`, `methods_trials.csv`, `methods_reps.csv` |
| `s0_stress_reps.py` | Restricted-movement stress test: every held-out recording compressed to half its excursion about its rest level | `stress_summary.csv`, `stress_trials.csv`, `stress_reps.csv` |
| `s1_stats.py` | Friedman and Holm-corrected Wilcoxon tests, peak bias, spread of differences, variance components, ICC | `stat_*.csv` |
| `e9_truth.py` | Three-cornered hat: agreement with the true peak after removing the OMC share of the disagreement | `truth_adjusted.csv` |
| `a_sensitivity.py` | Sensitivity analysis adding the 16 suspect recordings | `A_*.csv`, `T178.pkl`, `pred178_validtrained.pkl` |
| `data_io.py` | Reads `recordings.csv` and `signals/` | |
| `alignment_reference.py` | Resampling, movement-window and alignment functions that produced `signals/` from the raw recordings (raw recordings not included; not run by the other scripts) | |

`e3_methods.py` and `s0_stress_reps.py` each take several minutes (gradient boosting and neural network training). Run on these files, the scripts reproduce the published values of the as-recorded angles, the linear methods, the Kalman smoother and the fusion + phase correction to within 0.0001°. Three things can differ slightly, because the recordings are now read in code order rather than in the original order: (1) the gradient boosting and neural network results, which depend on the order of the training samples (median RMSE within about 0.3°); (2) Holm-adjusted p values of the tests whose family includes those two methods; (3) bootstrap confidence intervals, whose resamples are drawn over participants in a different order.

## Notes

- No images or video of the participants are included; the MMC data are joint angles only.
- Data were collected with the approval of the Institutional Ethics Committee of Sri Sivasubramaniya Nadar College of Engineering (Ref: IEC/SSN CE/Pr.No.20/08.02.2025) and with written informed consent from every participant, including consent to share de-identified data.
