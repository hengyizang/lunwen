# Data sources

## March 2026 raw recordings

The input consists of 50 preserved DASYLab CSV recordings in `data/input/`.
Their embedded headers identify DASYLab 2024, a recording date of 9 March
2026, a sampling interval of `5E-05` seconds (20 kHz), and nine recorded
channels. The preprocessing pipeline uses measurement time,
`omega_digital [V]`, and `curr_1 [V]`; it does not modify the input files.

The measurements were conducted at the Laboratory of Digital Control, AGH
University of Krakow, by Marek Karbowniczyn under the supervision of Paweł
Piątek, with assistance from Paweł Kocwa. Agnieszka Piątek preprocessed the
data under the supervision of Jerzy Baranowski.

The documented test stand uses a Fein EC48 BLDC motor in a 3D-printed mount on
an aluminium base, powered by the original Fein ASCM 18 QM drive unit and an
18 V, 6 Ah Li-ion battery. Total current is measured between the battery and
controller using an Allegro ACS712-20 Hall-effect sensor (nominal sensitivity
100 mV/A and stated accuracy ±1.5%). Shaft speed is measured by a Lasergage
A2108/LSR non-contact laser tachometer (stated range 10–60,000 RPM and stated
accuracy ±0.1%). The supplied DAQ identification is MCC USB-1608FS-Plus.

The preserved March 2026 headers and preprocessing code establish the actual
20 kHz sampling rate used for this release. The current conversion implemented
by the authoritative preprocessing pipeline is `(voltage - 2.5) * 20 / 2.5`
A. This pipeline calibration is equivalent to 125 mV/A and therefore differs
from the sensor's nominal 100 mV/A sensitivity; the discrepancy is documented
rather than silently corrected.

All inputs and derived dataset material are approved for unrestricted public
release under CC BY 4.0.

The exact demagnetisation severity for motors F1, F3, and F8 is not available
in the supplied metadata and is therefore undocumented. A dataset DOI is also
intentionally absent until a later repository deposit assigns one.

## Processed feature table

`data/analysis/motors_dudu_bldc_1_5.csv` is generated from all 50 recordings by
`scripts/processing/preprocess_recordings.py`. The current conversion is
`(voltage - 2.5) * 20 / 2.5` A. RPM is reconstructed from rising edges of the
digital pulse channel. The first 2 seconds are removed, residual low-speed
windows below 90% of the recording-specific 75th-percentile window speed are
rejected, and the first 8 surviving windows per recording are retained.

The resulting table contains 400 rows, 26 engineered features, one class
label, and four provenance fields (`recording_id`, `motor_id`, `condition`,
`window_index`), plus the layout-compatible row-index column.

No additional outlier exclusion or correction is applied beyond the fixed
two-second cutoff, residual steady-state rejection, and equal-window selection
described above.
