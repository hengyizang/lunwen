# Fault dataset of a four-bus networked microgrid

Millisecond-resolution simulation dataset of faults in a four-bus networked
microgrid with converter-interfaced generation. It contains voltages,
currents, feeder-relay quantities and converter states at fixed measurement
locations, together with fault labels and operating-condition metadata.

- **Version:** 1.0. Simulated on 11 November 2026; 15 columns that were empty
  in every row were removed before publication (see §6).
- **Size:** 15 Parquet files, 5,020,264,655 bytes in total (≈ 5.02 GB).
- **Content:** 965,202 simulated fault events × 100 ms = 96,520,200 rows,
  217 columns.
- **Generated with:** the code at [doi:10.5281/zenodo.24785618](https://doi.org/10.5281/zenodo.24785618)
  (`simulation/generate_ai_dataset.py`).
- **Used in:** U. Garciandia-Irisarri, E. Bullich-Massagué and A. Sumper,
  *Data-Driven Fault Diagnosis For Reliable Protection of Networked
  Microgrids with Converter-Interfaced Resources*, `<journal, year, DOI>`.
- **License:** CC BY 4.0.

## 1. Files

One file per operating condition, i.e. per set of available microgrids:

| File | Condition | Simulations | Rows | Size (bytes) |
|---|---|---:|---:|---:|
| `fault_dataset_4bus_ring_MG1_ONLY_full.parquet` | MG1_ONLY | 7,203 | 720,300 | 7,527,386 |
| `fault_dataset_4bus_ring_MG2_ONLY_full.parquet` | MG2_ONLY | 14,406 | 1,440,600 | 32,737,926 |
| `fault_dataset_4bus_ring_MG3_ONLY_full.parquet` | MG3_ONLY | 14,406 | 1,440,600 | 33,960,788 |
| `fault_dataset_4bus_ring_MG4_ONLY_full.parquet` | MG4_ONLY | 14,406 | 1,440,600 | 33,798,779 |
| `fault_dataset_4bus_ring_MG1_MG2_full.parquet` | MG1_MG2 | 50,421 | 5,042,100 | 135,537,621 |
| `fault_dataset_4bus_ring_MG1_MG3_full.parquet` | MG1_MG3 | 14,406 | 1,440,600 | 36,991,695 |
| `fault_dataset_4bus_ring_MG1_MG4_full.parquet` | MG1_MG4 | 50,421 | 5,042,100 | 133,434,907 |
| `fault_dataset_4bus_ring_MG2_MG3_full.parquet` | MG2_MG3 | 57,624 | 5,762,400 | 330,819,594 |
| `fault_dataset_4bus_ring_MG2_MG4_full.parquet` | MG2_MG4 | 57,624 | 5,762,400 | 339,550,409 |
| `fault_dataset_4bus_ring_MG3_MG4_full.parquet` | MG3_MG4 | 57,624 | 5,762,400 | 339,471,948 |
| `fault_dataset_4bus_ring_MG1_MG2_MG3_full.parquet` | MG1_MG2_MG3 | 93,639 | 9,363,900 | 362,066,077 |
| `fault_dataset_4bus_ring_MG1_MG2_MG4_full.parquet` | MG1_MG2_MG4 | 129,654 | 12,965,400 | 551,443,069 |
| `fault_dataset_4bus_ring_MG1_MG3_MG4_full.parquet` | MG1_MG3_MG4 | 93,639 | 9,363,900 | 375,249,316 |
| `fault_dataset_4bus_ring_MG2_MG3_MG4_full.parquet` | MG2_MG3_MG4 | 136,857 | 13,685,700 | 1,339,282,825 |
| `fault_dataset_4bus_ring_ALL_ON_full.parquet` | ALL_ON | 172,872 | 17,287,200 | 968,392,315 |
| **Total** | | **965,202** | **96,520,200** | **5,020,264,655** |

Supporting files:

- `data_dictionary.csv`: one row per column, giving name, stored type, unit,
  group, description, whether the column may be used as a model input, and
  notes on sentinels and known issues.
- `dataset_files.csv`: the table above plus row groups and the SHA-256
  checksum of each file.

The conditions differ in size because only energised buses and in-service
feeders can be fault locations. Every condition has 7,203 simulations per
fault location. ALL_ON is 18 % of the dataset and MG1_ONLY 0.7 %.

## 2. Network

Four microgrids (MG1–MG4) connected at 11 kV buses Bus1–Bus4, in a ring of
four feeders with a cross-connection:

```
Bus1   ──   Feeder1  ──   Bus2
 │                   /      │  
Feeder4     Feeder5     Feeder2    
 │       /                  │  
Bus4   ──   Feeder3   ──   Bus3
```

| MG (bus) | PV via VSC (kVA) | Wind (kW) | Synchronous generator (kVA) |
|---|---:|---:|---:|
| MG1 (Bus1) | 6,400 | – | 15,000 |
| MG2 (Bus2) | 5,600 | 1,300 | 6,000 |
| MG3 (Bus3) | 5,600 | 1,700 | 6,000 |
| MG4 (Bus4) | 5,600 | – | 4,000 |

The converters connect at 0.415 kV through 11/0.415 kV transformers. The
network is four-wire: every feeder has an explicit neutral conductor, the MG
buses are earthed through 5 Ω and the substation through 0.5 Ω. All
parameters are in `config/network_settings.py` and
`config/network_topology.py` of the code repository.

Bus1 is always energised by the main grid, even when MG1 is unavailable (MG1
converter, generator and load off). A feeder is in service only when the MGs
at both of its ends are available. Conditions without MG1 are therefore
islanded from the grid. In each island the first available MG in the order
Bus1, Bus2, Bus3, Bus4 provides a grid-forming source (synchronous-generator
equivalent with a pre-fault voltage set-point ≤ 1.10 pu).

## 3. Simulation design

- **Event:** 100 ms, one OpenDSS power-flow solution per millisecond
  (quasi-static, not EMT). The fault starts at 50 ms and stays applied up to
  the end of the window, as no protection acts inside the dataset.
  Pre-fault: ms 0–49, fault: ms 50–99.
- **Converters:** each MG converter follows its own terminal
  positive-sequence voltage. Low-voltage ride-through (LVRT) is entered below
  0.85 pu and left above 0.90 pu. During LVRT the converter injects reactive
  power, with a 1 ms controller delay. Converter states are reset at the start of each
  simulation.
- **Battery storage:** each MG converter stands for a shared PV/battery
  converter, but in this dataset its active power follows the PV dispatch
  only (PV multiplier × rated Pmpp); the battery is not dispatched. In the
  code this is `BESS_DISPATCH_MODE = "none"` in `simulation/core_sim.py`, the
  default. The code repository also contains a sensitivity check with a
  load-following battery (`simulation/battery_sensitivity_check.py`); its
  simulations are not part of this dataset.
- **Operating points (147 per condition and location):** PV multiplier ×
  WT multiplier ∈ {0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0}², load multiplier ∈
  {0.38, 0.68, 0.98}.
- **Fault types (7):** SLG (A–earth), LN (A–neutral), LL (A–B), LLG
  (A–B–earth), LLN (A–B–neutral), 3-PH (three phases to a floating star point),
  3-PHG (three phases to earth). "Earth" faults go to earth and "neutral"
  faults to the neutral conductor.
- **Fault resistance (7):** 0.0001, 0.01, 0.1, 0.5, 1, 5, 10 Ω.
- **Fault locations:** every energised MG bus, and every in-service feeder at
  0.1, 0.3, 0.5, 0.7 and 0.9 of its length (each feeder has 10 segments, so
  these are real nodes). Faults on de-energised buses are not simulated.
- **Noise:** none. The values are noiseless simulation outputs.

## 4. Structure

Each row is one millisecond of one simulated event.

| Key | Meaning |
|---|---|
| `simulation_id` | Event identifier, unique across all files: `k × 10,000,000 + n`, with `k` the condition index (0 = MG1_ONLY … 14 = ALL_ON) |
| `ms` | Time step 0–99 within the event |
| `sample_id` | `"<simulation_id>_<ms>"` |

Rows of one event are contiguous and ordered by `ms`. Each file is stored in
Parquet row groups of up to 200,000 rows (2,000 events), compressed with zstd.
Measurement channels are float32. Labels and settings (`target_r_f`,
`target_distance_pu`, multipliers, converter margins) are float64.

### Column groups

The full description is in `data_dictionary.csv`.

| Group | Columns | Description |
|---|---:|---|
| `mg_measurement` | 52 | Per MG (`mg1_…mg4_`): bus voltages (phase, sequence), currents of the MG's PV/VSC transformer branch at 11 kV (phase and sequence), availability and bus labels |
| `feeder_relay` | 55 | Per feeder (`feeder1_…feeder5_`), at both ends: sequence currents, phasor 87L differential current, neutral currents, breaker status |
| `converter_state` | 28 | Per MG converter: modulation index and margin, DC-link voltage, apparent impedance, voltage error, reactive power, LVRT, grid-forming, SG and energisation flags |
| `grounding` | 5 | Earthing currents at the MG buses and the substation |
| `fault_current` | 7 | Current through the fault element (diagnostic, see §6) |
| `fault_location_relative_diagnostic` | 21 | Quantities measured at the true fault location (see §5) |
| `label` | 10 | Fault state, type, element, location, distance, resistance |
| `operating_condition` | 26 | Condition name, multipliers, MG availability, grid-forming buses |
| `simulation_metadata` | 13 | Identifiers, time step, topology, simulation state |

### Labels

- `in_fault`: `True` for ms 50–99.
- `fault_category`: `Normal` before inception, then SLG, LN, LL, LLG, LLN,
  3-PH or 3-PHG.
- `target_location`: Bus1–Bus4 or Feeder1–Feeder5. `target_element_type`:
  `bus` or `line`.
- `target_distance_pu`: position along the feeder (0.1–0.9), −1 for bus
  faults.
- `target_r_f`: fault resistance in Ω.

The location, distance and resistance labels describe the **event** and have
the same value in all 100 rows, including the 50 pre-fault rows. Use
`in_fault` (or `ms`) to separate pre-fault and fault samples.

## 5. Usage notes

- **Split by event.** Rows of the same `simulation_id` are strongly
  correlated, and so are events that differ only in fault resistance or
  operating point. Any train/test split must be grouped at least by
  `simulation_id`.
- **Do not use location-relative columns as model inputs.** `v_pu`, `v1_pu`,
  `i1_11kv`, the unprefixed converter columns (`m`, `margin_m`, `vdc`,
  `converter_z_pct`, `v_id_control_error`), `fault_feeder_*` and
  `fault_location_*` are measured at the true fault location or at the
  faulted feeder. They reveal the label. They are kept for diagnostics and
  are marked `ml_input_allowed = no`, together with labels, metadata and
  `i_fault_*`.
- **3-PH and 3-PHG are electrically identical** in this balanced network.
  Expect confusion between them, and report seven-class and merged-pair
  metrics.
- **Memory.** The full dataset is about 96.5 million rows. Read only the
  columns you need and iterate over row groups, for example:

  ```python
  import pyarrow.parquet as pq
  pf = pq.ParquetFile("fault_dataset_4bus_ring_MG1_ONLY_full.parquet")
  cols = ["simulation_id", "ms", "in_fault", "fault_category", "target_location",
          "mg1_v1_pu", "feeder1_diff_i1_11kv"]
  for i in range(pf.num_row_groups):
      df = pf.read_row_group(i, columns=cols).to_pandas()
      ...
  ```

  `pyarrow.dataset.dataset("<folder>")` reads the 15 files as one dataset.

## 6. Known issues

These were found while documenting the dataset. They do not affect the model
inputs used in the article (none of the columns below is a model input), but
anyone using these columns should know about them.

The files used in the article had 232 columns. Fifteen of them, bus currents
reconstructed by Kirchhoff's current law (`mg{1..4}_kcl_i{0,1,2}_11kv` and
`fault_location_kcl_i{0,1,2}_11kv`), were null in every row because of a
bus-name mismatch in the generator. They were removed from the published files
and from the code. All other columns and values are unchanged.

1. **`i_fault_b_amp`, `i_fault_c_amp` and `i_fault_{0,1,2}_amp` are only
   phase/sequence currents for faults with three conductors in the fault
   element.** They are computed from the first three conductor currents of the
   OpenDSS fault element whatever its phase count. For single-phase and
   two-phase fault elements the "phase B/C" values are terminal currents of
   the same branch, so the sequence values are not meaningful.
   `i_fault_a_amp` and `i_fault_max_amp` are valid for all fault types.
2. **`mg{K}_pv_hv_i{0,1,2}_11kv` duplicate `mg{K}_i{0,1,2}_11kv`.** Both read the
   same terminal of the PV step-up transformer. The MG currents
   therefore cover the PV/VSC branch only, not the wind, generator or load
   branches.
3. **`mg{K}_i0_11kv` is about zero** (below 10⁻³ A) because the 11 kV winding
   of the PV transformer is delta-connected.
4. **`converter_z_pct`** is the apparent impedance at the converter's own LV
   terminal: mean phase voltage at the 0.415 kV converter bus divided by mean
   converter current, in % of the converter base impedance. It is not a
   sequence or line impedance. It is −1 when the MG is offline and NaN when
   the converter current is ≈ 0, and it becomes very large at very small
   currents.
5. **Duplicate label columns:** `fault_flavor` = `fault_category`;
   `target_fault_location` = `target_element_name` = `target_location`;
   `target_location_type` = `target_element_type`.
6. **`fault_location_bus`** is the parent bus of the fault target. For feeder
   faults this is the feeder start bus, not the fault node.

## 7. Sentinel values

- MG offline: converter channels 0, `converter_z_pct` −1.
- `target_distance_pu` = −1 for bus faults. `fault_feeder_*` are null for bus
  faults.
- De-energised buses read 0 pu (not null). Open feeders read 0 A phase
  current. Their neutral currents can be non-zero because neutrals are not
  switched.
- `i_fault_*` = 0 before inception.

## 8. Reproduction

Regenerate with the code repository (see its `docs/PIPELINE.md`):
`sbatch slurm/generate_ai_dataset.sh` (15 array tasks), then
`slurm/compact_dataset.sh` and `slurm/verify_dataset.sh data/conditions`.
Each file passed the structural verification (all simulations complete with
100 samples).

## 9. Citation and license

Please cite this dataset (doi:10.5281/zenodo.24785173, https://doi.org/10.5281/zenodo.24785173) and the article above.
License: Creative Commons Attribution 4.0 International (CC BY 4.0).

Funding: this project has received funding from the European Union's Horizon
Europe research and innovation programme under the Marie Skłodowska-Curie
Actions (MSCA) Doctoral Networks 2023, Grant Agreement No. 101169015
(IDEAL4GREEN).
