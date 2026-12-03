# Dataset for integer-cycle aligned windowing and int8 fault diagnosis of a PMSM current-sampling channel

## 1. What this dataset is

Feature windows extracted on board a Ruiyii RY7212 controller (Cortex-M0, 48 MHz, 32 KB flash,
4 KB SRAM, no floating-point unit) driving a 57BL55S06 permanent-magnet synchronous machine
(24 V, 60 W, 3000 r/min, five pole pairs) under sensorless field-oriented control.

Each row is **one feature window** computed inside the 12.5 kHz ADC interrupt by incremental
integer accumulators; raw current samples are never stored.

* `fault_dataset.csv` - 13 500 rows, integer-electrical-cycle aligned window (N = 2 cycles).
* `fault_dataset_10800.csv` - 10 800 rows, legacy fixed-length window (256 samples), used for
  the window-length comparison in the paper.
* `fault_dataset_manifest.csv` - one line per acquisition condition of the aligned-window set
  (54 conditions x 250 windows).

Class balance is exact: 1500 rows per joint class, nine joint classes.

## 2. Column dictionary (both CSV files, same 15 columns)

| Column | Unit | Meaning |
|---|---|---|
| `iu_rms`, `iv_rms`, `iw_rms` | counts | RMS of the phase-U / phase-V / derived phase-W current over the window |
| `iu_mean`, `iv_mean` | counts | DC mean of the phase-U / phase-V current |
| `iu_p2p`, `iv_p2p`, `iw_p2p` | counts | Peak-to-peak value within the window |
| `smo_rb_rms` | counts | RMS of the beta-axis sliding-mode-observer residual |
| `iqerr_rms` | counts | RMS of the q-axis current error |
| `win` | samples | Window length actually used for that row |
| `label` | - | Fault type: 0 normal, 1 gain, 2 offset, 3 saturation, 4 open circuit |
| `sensor` | - | Injected phase: 0 = U, 1 = V (not applicable when `label` = 0) |
| `rpm` | r/min | Measured mechanical speed |
| `iq_ref` | counts | Commanded q-axis current |

Current scale: **16 384 counts = 12.5 A**. Full scale is +/-16 384 counts.

Joint class index used in the paper: `joint = 0` when `label = 0`, otherwise
`joint = 2 x label - 1 + sensor`. This gives 0 normal, 1 gain_U, 2 gain_V, 3 offset_U,
4 offset_V, 5 sat_U, 6 sat_V, 7 open_U, 8 open_V.

## 3. Acquisition protocol

Condition matrix: speed target (200 / 300 / 400 r/min) x current command (two levels) x state
(normal + four faults) x injection phase (U / V) = 54 conditions. For every condition the drive
is stopped, the fault is re-injected, the drive is restarted, the first 40 rows of the
transition are discarded, and 250 consecutive windows are acquired after a 1.5 s settling time.

Faults are **injected in software** into the diagnostic copies of the phase currents only; the
control loop and the observer keep using the unmodified currents. The experiments are open-loop
and unloaded (motor only, no mechanical load).

## 4. Known artefacts

* `rpm` is the measured speed, not the commanded one, so it spreads around the three operating
  points (e.g. 168-191 r/min for the 200 r/min target).
* Four rows carry `rpm` below 150 and three rows carry an unusual `iq_ref` (0 or 80 counts);
  these are windows retained from restart transients (0.05 % of the set). They are left in place
  so that the published numbers can be reproduced exactly.
* Criterion (i) of the data-quality check (peak-to-peak a multiple of 8) is violated by the gain
  class by construction: a gain of 1.5 maps a multiple of 8 onto a multiple of 4.

## 5. Reproducing the published results

Main result (nine classes, pooled macro-F1 0.9991 under leave-one-condition-out):

```
python tools/train_mlp.py --data fault_dataset.csv --features core10 --target joint \
    --eval loco --loco-unit cond --early-stopping off --hidden 32,16 --epochs 400 --seed 42
```

Feature set `core10` = `iu_rms, iv_rms, iw_rms, iu_mean, iv_mean, iu_p2p, iv_p2p, iw_p2p,
smo_rb_rms, iqerr_rms`.

## 6. License and citation

License: CC BY 4.0. Please cite the article and this dataset (DOI to be inserted after
publication).
