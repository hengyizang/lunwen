# Data Appendix

**Dataset:** `data/analysis/motors_dudu_bldc_1_5.csv`  
**Rows:** 400

**Outlier policy:** No additional exclusions or corrections beyond documented preprocessing.

The appendix profiles the analysis-ready table without additional filtering,
normalisation, smoothing, or outlier removal. Histogram binning uses
`numpy.histogram_bin_edges(..., bins='auto')` for display only.

## Variables

### CURRENT (A) mean

- Type: `quantitative`
- Unit: `A`
- Description: Arithmetic mean of calibrated current within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 3.52944 |
| `std` | 0.703407 |
| `min` | 2.88767 |
| `p05` | 2.90531 |
| `p25` | 3.01119 |
| `p50` | 3.28716 |
| `p75` | 3.58388 |
| `p95` | 4.9721 |
| `max` | 5.72138 |

![Distribution of CURRENT (A) mean](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) mean.png>)

### CURRENT (A) std

- Type: `quantitative`
- Unit: `A`
- Description: Population standard deviation of calibrated current within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 0.907426 |
| `std` | 0.119429 |
| `min` | 0.723151 |
| `p05` | 0.762754 |
| `p25` | 0.819025 |
| `p50` | 0.913076 |
| `p75` | 0.978298 |
| `p95` | 1.03149 |
| `max` | 2.25168 |

![Distribution of CURRENT (A) std](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) std.png>)

### CURRENT (A) max

- Type: `quantitative`
- Unit: `A`
- Description: Maximum calibrated current within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 6.4992 |
| `std` | 1.09514 |
| `min` | 5.36 |
| `p05` | 5.6 |
| `p25` | 5.92 |
| `p50` | 6.16 |
| `p75` | 6.56 |
| `p95` | 8.24 |
| `max` | 16.72 |

![Distribution of CURRENT (A) max](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) max.png>)

### CURRENT (A) rms

- Type: `quantitative`
- Unit: `A`
- Description: Root-mean-square calibrated current within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 3.64744 |
| `std` | 0.696815 |
| `min` | 3.00057 |
| `p05` | 3.02322 |
| `p25` | 3.14344 |
| `p50` | 3.3822 |
| `p75` | 3.69935 |
| `p95` | 5.06444 |
| `max` | 5.94954 |

![Distribution of CURRENT (A) rms](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) rms.png>)

### CURRENT (A) peak_to_peak

- Type: `quantitative`
- Unit: `A`
- Description: Difference between maximum and minimum calibrated current in the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 5.896 |
| `std` | 0.854166 |
| `min` | 4.8 |
| `p05` | 4.96 |
| `p25` | 5.28 |
| `p50` | 5.84 |
| `p75` | 6.32 |
| `p95` | 6.72 |
| `max` | 14.48 |

![Distribution of CURRENT (A) peak_to_peak](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) peak_to_peak.png>)

### CURRENT (A) skew

- Type: `quantitative`
- Unit: `dimensionless`
- Description: Biased sample skewness of calibrated current in the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | -0.014581 |
| `std` | 0.185427 |
| `min` | -0.178267 |
| `p05` | -0.140402 |
| `p25` | -0.105411 |
| `p50` | -0.005611 |
| `p75` | 0.036208 |
| `p95` | 0.075274 |
| `max` | 2.28743 |

![Distribution of CURRENT (A) skew](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) skew.png>)

### CURRENT (A) kurtosis

- Type: `quantitative`
- Unit: `dimensionless`
- Description: Fisher excess kurtosis of calibrated current in the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | -0.275144 |
| `std` | 0.548959 |
| `min` | -0.498027 |
| `p05` | -0.445596 |
| `p25` | -0.38109 |
| `p50` | -0.315919 |
| `p75` | -0.258469 |
| `p95` | -0.178354 |
| `max` | 8.06948 |

![Distribution of CURRENT (A) kurtosis](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) kurtosis.png>)

### CURRENT (A) crest_factor

- Type: `quantitative`
- Unit: `dimensionless`
- Description: Window maximum divided by window mean, following the inherited preprocessing definition.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 1.85988 |
| `std` | 0.173713 |
| `min` | 1.54591 |
| `p05` | 1.62504 |
| `p25` | 1.78171 |
| `p50` | 1.84741 |
| `p75` | 1.95097 |
| `p95` | 2.04708 |
| `max` | 3.49667 |

![Distribution of CURRENT (A) crest_factor](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) crest_factor.png>)

### CURRENT (A) Frequency Center

- Type: `quantitative`
- Unit: `Hz`
- Description: Amplitude-weighted frequency centre of the one-sided unnormalised current FFT.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 2477.56 |
| `std` | 259.311 |
| `min` | 1834.8 |
| `p05` | 1944.44 |
| `p25` | 2507.66 |
| `p50` | 2564.22 |
| `p75` | 2633.76 |
| `p95` | 2721.81 |
| `max` | 2991.69 |

![Distribution of CURRENT (A) Frequency Center](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) Frequency Center.png>)

### CURRENT (A) Spectrum Area

- Type: `quantitative`
- Unit: `not specified`
- Description: Sum of magnitudes in the one-sided unnormalised current FFT; the unit is intentionally left unspecified.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 500921 |
| `std` | 54675.4 |
| `min` | 383454 |
| `p05` | 427601 |
| `p25` | 451294 |
| `p50` | 508649 |
| `p75` | 544792 |
| `p95` | 577237 |
| `max` | 735656 |

![Distribution of CURRENT (A) Spectrum Area](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) Spectrum Area.png>)

### CURRENT (A) Amp @ 1x RPM

- Type: `quantitative`
- Unit: `not specified`
- Description: Unnormalised current-spectrum magnitude returned by the inherited 1x lookup procedure.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 353.788 |
| `std` | 593.162 |
| `min` | 2.94247 |
| `p05` | 42.5137 |
| `p25` | 123.026 |
| `p50` | 265.303 |
| `p75` | 458.517 |
| `p95` | 731.026 |
| `max` | 9789.58 |

![Distribution of CURRENT (A) Amp @ 1x RPM](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) Amp @ 1x RPM.png>)

### CURRENT (A) Amp @ 2x RPM

- Type: `quantitative`
- Unit: `not specified`
- Description: Unnormalised current-spectrum magnitude returned by the inherited 2x lookup procedure.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 342.217 |
| `std` | 284.534 |
| `min` | 14.5317 |
| `p05` | 51.868 |
| `p25` | 139.904 |
| `p50` | 289.531 |
| `p75` | 469.539 |
| `p95` | 809.386 |
| `max` | 3193.03 |

![Distribution of CURRENT (A) Amp @ 2x RPM](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) Amp @ 2x RPM.png>)

### CURRENT (A) Amp @ 3x RPM

- Type: `quantitative`
- Unit: `not specified`
- Description: Unnormalised current-spectrum magnitude returned by the inherited 3x lookup procedure.
- Source dataset: `data/input/*.CSV`
- Source variable: `curr_1 [V]`
- Transformations: current calibration to amperes; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 274.738 |
| `std` | 217.019 |
| `min` | 13.5769 |
| `p05` | 45.6058 |
| `p25` | 132.377 |
| `p50` | 222.048 |
| `p75` | 374.955 |
| `p95` | 646.392 |
| `max` | 2038.99 |

![Distribution of CURRENT (A) Amp @ 3x RPM](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_CURRENT (A) Amp @ 3x RPM.png>)

### ROTO (RPM) mean

- Type: `quantitative`
- Unit: `RPM`
- Description: Arithmetic mean of pulse-reconstructed rotational speed within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 22368.1 |
| `std` | 1002.68 |
| `min` | 21086.8 |
| `p05` | 21394.2 |
| `p25` | 21697.1 |
| `p50` | 22091.5 |
| `p75` | 22250.4 |
| `p95` | 24353.9 |
| `max` | 24421.6 |

![Distribution of ROTO (RPM) mean](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) mean.png>)

### ROTO (RPM) std

- Type: `quantitative`
- Unit: `RPM`
- Description: Population standard deviation of pulse-reconstructed speed within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 135.371 |
| `std` | 118.048 |
| `min` | 61.8154 |
| `p05` | 91.1838 |
| `p25` | 116.594 |
| `p50` | 129.746 |
| `p75` | 136.437 |
| `p95` | 163.008 |
| `max` | 2408.13 |

![Distribution of ROTO (RPM) std](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) std.png>)

### ROTO (RPM) max

- Type: `quantitative`
- Unit: `RPM`
- Description: Maximum pulse-reconstructed speed within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 22625.2 |
| `std` | 977.438 |
| `min` | 21428.6 |
| `p05` | 21814.7 |
| `p25` | 21818.2 |
| `p50` | 22222.2 |
| `p75` | 22637.6 |
| `p95` | 24489.8 |
| `max` | 24489.8 |

![Distribution of ROTO (RPM) max](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) max.png>)

### ROTO (RPM) rms

- Type: `quantitative`
- Unit: `RPM`
- Description: Root-mean-square pulse-reconstructed speed within the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 22368.8 |
| `std` | 1002.36 |
| `min` | 21087.2 |
| `p05` | 21394.4 |
| `p25` | 21697.5 |
| `p50` | 22092 |
| `p75` | 22250.7 |
| `p95` | 24354.5 |
| `max` | 24422 |

![Distribution of ROTO (RPM) rms](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) rms.png>)

### ROTO (RPM) peak_to_peak

- Type: `quantitative`
- Unit: `RPM`
- Description: Difference between maximum and minimum pulse-reconstructed speed in the window.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 595.686 |
| `std` | 619.982 |
| `min` | 372.613 |
| `p05` | 386.1 |
| `p25` | 400.334 |
| `p50` | 489.796 |
| `p75` | 793.651 |
| `p95` | 815.702 |
| `max` | 11689.8 |

![Distribution of ROTO (RPM) peak_to_peak](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) peak_to_peak.png>)

### ROTO (RPM) skew

- Type: `quantitative`
- Unit: `dimensionless`
- Description: Biased sample skewness of pulse-reconstructed speed in the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | -0.145788 |
| `std` | 1.03008 |
| `min` | -3.57368 |
| `p05` | -1.6596 |
| `p25` | -0.814142 |
| `p50` | -0.204719 |
| `p75` | 0.516506 |
| `p95` | 1.48791 |
| `max` | 4.93532 |

![Distribution of ROTO (RPM) skew](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) skew.png>)

### ROTO (RPM) kurtosis

- Type: `quantitative`
- Unit: `dimensionless`
- Description: Fisher excess kurtosis of pulse-reconstructed speed in the retained window.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 1.11994 |
| `std` | 3.61327 |
| `min` | -1.43854 |
| `p05` | -1.32661 |
| `p25` | -1.2296 |
| `p50` | -0.450743 |
| `p75` | 2.18302 |
| `p95` | 8.29699 |
| `max` | 24.3375 |

![Distribution of ROTO (RPM) kurtosis](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) kurtosis.png>)

### ROTO (RPM) crest_factor

- Type: `quantitative`
- Unit: `dimensionless`
- Description: Window maximum divided by window mean for pulse-reconstructed speed.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 1.01158 |
| `std` | 0.006743 |
| `min` | 1.0014 |
| `p05` | 1.00335 |
| `p25` | 1.00605 |
| `p50` | 1.01009 |
| `p75` | 1.01671 |
| `p95` | 1.02098 |
| `max` | 1.07265 |

![Distribution of ROTO (RPM) crest_factor](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) crest_factor.png>)

### ROTO (RPM) Frequency Center

- Type: `quantitative`
- Unit: `Hz`
- Description: Amplitude-weighted frequency centre of the reconstructed-speed FFT; not numerically comparable with v1.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 23.3216 |
| `std` | 31.0574 |
| `min` | 6.32347 |
| `p05` | 9.46375 |
| `p25` | 13.6302 |
| `p50` | 19.811 |
| `p75` | 27.3177 |
| `p95` | 36.8661 |
| `max` | 551.65 |

![Distribution of ROTO (RPM) Frequency Center](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) Frequency Center.png>)

### ROTO (RPM) Spectrum Area

- Type: `quantitative`
- Unit: `not specified`
- Description: Sum of magnitudes in the reconstructed-speed FFT; the unit is intentionally left unspecified.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 3.78028e+08 |
| `std` | 2.12546e+07 |
| `min` | 3.54534e+08 |
| `p05` | 3.59558e+08 |
| `p25` | 3.66812e+08 |
| `p50` | 3.71425e+08 |
| `p75` | 3.75254e+08 |
| `p95` | 4.12193e+08 |
| `max` | 6.05933e+08 |

![Distribution of ROTO (RPM) Spectrum Area](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) Spectrum Area.png>)

### ROTO (RPM) Amp @ 1x RPM

- Type: `quantitative`
- Unit: `not specified`
- Description: Physically invalid inherited harmonic lookup output, retained for layout compatibility only.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

> **Use restriction:** not recommended for modelling; not recommended for physical interpretation; retained for compatibility only.

| Statistic | Value |
| --- | ---: |
| `mean` | 94.0552 |
| `std` | 305.095 |
| `min` | 0.000441 |
| `p05` | 0.078954 |
| `p25` | 16.5122 |
| `p50` | 59.7226 |
| `p75` | 118.648 |
| `p95` | 193.696 |
| `max` | 5641.08 |

![Distribution of ROTO (RPM) Amp @ 1x RPM](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) Amp @ 1x RPM.png>)

### ROTO (RPM) Amp @ 2x RPM

- Type: `quantitative`
- Unit: `not specified`
- Description: Physically invalid inherited harmonic lookup output, retained for layout compatibility only.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

> **Use restriction:** not recommended for modelling; not recommended for physical interpretation; retained for compatibility only.

| Statistic | Value |
| --- | ---: |
| `mean` | 94.0552 |
| `std` | 305.095 |
| `min` | 0.000441 |
| `p05` | 0.078954 |
| `p25` | 16.5122 |
| `p50` | 59.7226 |
| `p75` | 118.648 |
| `p95` | 193.696 |
| `max` | 5641.08 |

![Distribution of ROTO (RPM) Amp @ 2x RPM](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) Amp @ 2x RPM.png>)

### ROTO (RPM) Amp @ 3x RPM

- Type: `quantitative`
- Unit: `not specified`
- Description: Physically invalid inherited harmonic lookup output, retained for layout compatibility only.
- Source dataset: `data/input/*.CSV`
- Source variable: `omega_digital [V]`
- Transformations: rising-edge RPM reconstruction and interpolation; 2-second cutoff and residual steady-state rejection; 0.8-second window feature extraction
- Non-missing observations: 400
- Missing observations: 0

> **Use restriction:** not recommended for modelling; not recommended for physical interpretation; retained for compatibility only.

| Statistic | Value |
| --- | ---: |
| `mean` | 94.0552 |
| `std` | 305.095 |
| `min` | 0.000441 |
| `p05` | 0.078954 |
| `p25` | 16.5122 |
| `p50` | 59.7226 |
| `p75` | 118.648 |
| `p95` | 193.696 |
| `max` | 5641.08 |

![Distribution of ROTO (RPM) Amp @ 3x RPM](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_ROTO (RPM) Amp @ 3x RPM.png>)

### Class

- Type: `categorical`
- Unit: `not applicable`
- Description: Four-state fault label derived from motor population and cable-tie condition; electrical states are motor-confounded.
- Source dataset: `data/input/*.CSV`
- Source variable: `source filename`
- Transformations: deterministic filename-to-class mapping
- Non-missing observations: n/a
- Missing observations: 0

| Category | Count | Percent |
| --- | ---: | ---: |
| `Elec_Damage` | 120 | 30% |
| `Mech_Elec_Damage` | 120 | 30% |
| `Healthy` | 80 | 20% |
| `Mech_Damage` | 80 | 20% |

![Distribution of Class](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_Class.png>)

### motor_id

- Type: `categorical`
- Unit: `not applicable`
- Description: Physical motor identifier; only five motors are present.
- Source dataset: `data/input/*.CSV`
- Source variable: `source filename prefix`
- Transformations: none
- Non-missing observations: n/a
- Missing observations: 0

| Category | Count | Percent |
| --- | ---: | ---: |
| `F1` | 80 | 20% |
| `F3` | 80 | 20% |
| `F8` | 80 | 20% |
| `NOWY` | 80 | 20% |
| `NOWY2` | 80 | 20% |

![Distribution of motor_id](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_motor_id.png>)

### condition

- Type: `categorical`
- Unit: `not applicable`
- Description: Filename condition token indicating absence or presence of the cable-tie mechanical imbalance.
- Source dataset: `data/input/*.CSV`
- Source variable: `source filename condition token`
- Transformations: none
- Non-missing observations: n/a
- Missing observations: 0

| Category | Count | Percent |
| --- | ---: | ---: |
| `beztrytytki` | 200 | 50% |
| `trytytka` | 200 | 50% |

![Distribution of condition](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_condition.png>)

### window_index

- Type: `quantitative`
- Unit: `window position`
- Description: Zero-based source-window position after the fixed two-second cutoff; gaps may remain after residual rejection.
- Source dataset: `data/input/*.CSV`
- Source variable: `sample order`
- Transformations: 0.8-second non-overlapping window indexing
- Non-missing observations: 400
- Missing observations: 0

| Statistic | Value |
| --- | ---: |
| `mean` | 3.76 |
| `std` | 2.54137 |
| `min` | 0 |
| `p05` | 0 |
| `p25` | 2 |
| `p50` | 4 |
| `p75` | 6 |
| `p95` | 7 |
| `max` | 14 |

![Distribution of window_index](<../outputs/data_appendix/figures/motors_dudu_bldc_1_5_window_index.png>)

## Variables not profiled

| Variable | Reason |
| --- | --- |
| `Unnamed: 0` | identifier |
| `recording_id` | identifier |
