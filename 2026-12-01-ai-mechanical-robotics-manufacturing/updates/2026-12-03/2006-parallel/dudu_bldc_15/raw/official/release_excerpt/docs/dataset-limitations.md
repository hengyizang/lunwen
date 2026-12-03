# Dataset limitations and use restrictions

1. Electrical fault state is confounded with motor identity: NOWY and NOWY2
   provide Healthy/Mech_Damage, whereas F1, F3, and F8 provide
   Elec_Damage/Mech_Elec_Damage.
2. Windows from the same recording are correlated. Split by `recording_id`;
   never place windows from one recording in both training and test sets.
3. Current values were stored with two decimal places.
4. The stored current precision corresponds to approximately 0.08 A
   resolution after calibration.
5. Pulse-derived speed has coarse instantaneous resolution.
6. The acquisition configuration and speed representation differ from
   DUDU-BLDC v1: this campaign uses 20 kHz DASYLab acquisition and a digital
   pulse-derived speed channel rather than the v1 50 kHz analog `ROTO (V)`
   channel. The supplied metadata names the MCC USB-1608FS-Plus DAQ model, so
   a physical DAQ-model difference is not claimed.
7. Several spectral features are not numerically comparable between v1 and
   v1.5 because sampling, window length, bandwidth, and speed sensing differ.
8. The inherited lookup procedure makes the three ROTO harmonic features
   physically invalid.
9. The campaign contains only five physical motors.
10. The dataset must not be used to claim universal demagnetization
    generalisation.

The exact demagnetisation severity for F1, F3, and F8 is undocumented.

The supplied current-sensor metadata gives a nominal sensitivity of 100 mV/A,
while the approved preprocessing calibration `(voltage - 2.5) * 20 / 2.5` is
equivalent to 125 mV/A. The release preserves the approved pipeline and reports
this discrepancy; it does not retroactively recalibrate the raw data.

The following layout-compatible columns are retained for compatibility only:

- `ROTO (RPM) Amp @ 1x RPM`
- `ROTO (RPM) Amp @ 2x RPM`
- `ROTO (RPM) Amp @ 3x RPM`

Each is **not recommended for modelling**, **not recommended for physical
interpretation**, and **retained for compatibility only**.
