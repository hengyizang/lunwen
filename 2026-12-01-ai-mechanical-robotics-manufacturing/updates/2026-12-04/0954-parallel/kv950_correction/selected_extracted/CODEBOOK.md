# Source data dictionary and analysis units

The nine CSV files in `data/raw` come from the **single-motor / nine-propeller KV950 experiment**. Each file has the following structure:

```
Motor,"SunnySky X2216 V3 KV950"
Propeller,"11 X 4.5"

Run_ID,Step,Elapsed_ms,Step_Elapsed_ms,PWM_us,Duration_s,RPM,LC1_g,LC2_g,Thrust_g,Voltage_V,Current_A,Power_W,Torque_Nm
...
```

| RAW column | Meaning | Units | How used |
|---|---|---|---|
| `Run_ID` | Acquisition run number | integer | grouping / provenance |
| `Step` | Consecutive PWM stage index | integer (1–5) | grouping |
| `Elapsed_ms` | Time since acquisition start | ms | trace plots |
| `Step_Elapsed_ms` | Time within PWM stage | ms | steady-window extraction |
| `PWM_us` | ESC PWM pulse width command | µs | predictor / plotting |
| `Duration_s` | Planned stage duration | s | quality audit |
| `RPM` | Shaft speed | min⁻¹ | descriptive median |
| `LC1_g`, `LC2_g` | Torque-related load cells | g-equivalent | **not used** |
| `Thrust_g` | Measured static thrust | gf (gram-force) | prediction target |
| `Voltage_V` | Measured supply voltage | V | predictor / audit |
| `Current_A` | Measured current | A | descriptive median |
| `Power_W` | Electrical input power | W | prediction target |
| `Torque_Nm` | Original sensor-derived torque field | N·m | **not used** |

All RAW rows remain stored exactly as supplied. The code does not overwrite or modify RAW files. Input hashes are in `data/RAW_MANIFEST_SHA256.csv`.

## Data hierarchy

`9 CSV files` → `9 runs (one for each propeller)` → `45 PWM stages` → `40,309 time-series measurements`.

The **model fitting / validation unit** is the *steady-state summary of a PWM stage*, not an individual row.

## Derived table fields

`outputs/tables/01_steady_state_45_conditions.csv` contains motor, propeller geometry (`diameter_in`, `pitch_in`), PWM (`pwm_us`), sample counts, planned/observed durations, median thrust (`thrust_gf`), input electrical power (`power_w`), supply voltage (`voltage_v`), electrical current (`current_a`), RPM, quality flags, and static thrust-to-power ratio (`thrust_per_w_gfW`).

Two steps are shorter than planned: 12×4.5 at 2000 µs, and 12×6 at 1800 µs. RAW thrust includes 17 negative readings; these are retained for traceability. Replicate experiments do not yet exist for uncertainty intervals.

## Interpretation warning

The static indicator `gf/W` measures force produced in grams-force per watt of electrical input power during the **static test**. It is not mechanical efficiency or airborne propulsive efficiency. Convert gram-force to newtons using 1 gf = 0.00980665 N.
