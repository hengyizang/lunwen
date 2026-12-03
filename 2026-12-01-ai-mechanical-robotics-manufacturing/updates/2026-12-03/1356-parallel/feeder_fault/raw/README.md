# Simulated feeder-head fault dataset and code: sixteen 11 kV feeders, Rangpur region, Bangladesh

Dataset and code for the paper "Leakage-controlled, simulation-based comparison of machine learning models for fault detection, classification and localization on 11 kV distribution feeders" (Sheikh and Badhan, Begum Rokeya University, Rangpur).

All events are SIMULATED with a sequence-network solver parameterised from an ETAP one-line model and grid, feeder and load data of the Power Grid Company of Bangladesh (PGCB). The data are not field records and were not validated against ETAP short-circuit results or an electromagnetic-transient program.

## Content
| Folder | Content |
|---|---|
| `data/` | event labels, input tables, split and Takagi output (CSV) |
| `waveforms/` | three-phase voltage and current at the feeder head, HDF5 (about 550 MB) |
| `code/` | simulator, feature extraction, experiments and analysis |
| `notebooks/` | the four model notebooks (ANN, XGBoost, CNN-LSTM, GRU) |
| `results/` | result files (JSON) used in the paper, and `etap_check_cases.csv` (fault currents for 48 fixed cases for a later ETAP comparison) |
| `figures/` | Figures 1-6 of the paper |

## Event sets
| Set | Events | Notes |
|---|---|---|
| main (`M...`) | 11,904 | 744 per feeder; training, validation and test split by feeder x 10%-position-block group (112/24/24 groups of 160) |
| fresh (`F...`) | 4,000 | new draws (different seed) at all 160 groups |
| fresh set 2 (`G...`) | 4,000 | seed 777123; fault positions only in the 24 held-out test groups |

Classes: NoFault, 3PH, L-G, L-L, L-L-G (resistance 0.01-100 ohm) and HRGF (linear high-resistance ground fault, 51-1,999 ohm). 60% of events are faults; the rest are healthy, including load steps and motor starts.

## Files
- `data/metadata.csv`: main and fresh events (15,904 rows). Columns: `event_id`, `set`, `substation`, `feeder`, `feeder_length_km`, `feeder_load_MVA` (actual pre-fault load of the event), `fault_flag`, `fault_type`, `fault_distance_pct`, `fault_distance_km`, `fault_resistance_ohm`, `snr_db`, `source_scale`, `inception_angle_deg`, `fault_phase`, `disturbance`, `tau_ms`, `I_fault_peak_rms`, `V_min_pu`, `Z1_total_real_ohm`, `Z1_total_imag_ohm`, `Z0_total_real_ohm`, `Z0_total_imag_ohm`, `group`, `split` (0 train, 1 validation, 2 test, 3 fresh). Columns after `fault_resistance_ohm` up to `Z0_total_imag_ohm` (noise level, source scale, inception angle, fault phase, disturbance, time constant, fault current, minimum voltage and source-to-fault impedances) are simulator internals that a relay cannot measure; they are not model inputs, and the paper shows what happens if they are used.
- `data/meta_fresh2.csv`: labels of fresh set 2 (same columns, no `group`/`split`; group = feeder + "|" + floor(position %/10)).
- `data/features_base.csv` (+ `_fresh2`, `_w1`, `_w2`, `_late`): 26 columns per event for the main + fresh sets (rows follow `metadata.csv`): 24 feeder-head measurements and pre-fault-referenced quantities (`dI_*`, `Takagi_km`), `feeder_length_km`, `feeder_load_MVA`. The 47 model inputs are these plus 21 derived ratios added by `derive()` in `code/util2.py`. `_w1`, `_w2`: one- and two-cycle windows; `_late`: window starting at 0.12 s.
- `data/features22.csv`: the 40-input set without pre-fault reference (contrast case), same row order.
- `data/split.csv`: event, group, split. `data/takagi.csv`: Takagi locator output.
- `data/meta_main.csv`, `data/meta_fresh.csv`: labels as written by the simulator, before group and split columns were added.
- `waveforms/wf_main.h5`, `wf_fresh.h5`, `wf_fresh2.h5`: dataset `waveforms`, shape (events, 1280, 6): channels Va, Vb, Vc (V), Ia, Ib, Ic (A); 0.2 s at 6.4 kHz (128 samples per cycle at 50 Hz); fault inception at 0.04 s. Row order follows the corresponding metadata. Feature windows start at inception (0.04 s) and last four cycles; the two-cycle pre-fault reference precedes inception.

## Reproducing the results
1. Python 3.10+ and `requirements.txt`.
2. `bash setup.sh` creates `outputs/` (links to `data/` and `waveforms/`) and `../nb3` (link to `notebooks/`) as the scripts expect.
3. Regenerate data: `python code/mk_data.py` (main and fresh sets) and `python code/mk_fresh2.py` (fresh set 2; deterministic, reproduces `features_base_fresh2.csv`). Features: `code/features2.py`.
4. Models: `FEATFILE=features_base.csv CONV=1 NT=1 NNFIX=1 python code/run_nb.py <ANN|XGBoost|CNN_LSTM|GRU> <tag>` (see `code/chain3.sh`); analysis: `code/analyze_pf.py`; baselines and ablations: `code/pf_ex.py`, `pf_extra.py`, `pf_rob.py`, `pf_r2.py`, `pf_r3.py`, `pf_rf_cls.py`; positive control for the leakage checks: `code/leak_ablation.py` (switch `sim2.DROP_DOWNSTREAM`); figures: `code/figs_final.py`. Training the neural networks takes hours on a CPU.

## Licence and citation
Data and results: CC BY 4.0. Code: MIT. Please cite the paper and this record (see `CITATION.cff`). The network parameters are derived from publicly available PGCB data.

## Source of the network data
The feeder topology, feeder lengths and loads come from the grid information of the Power Grid Company of Bangladesh (PGCB), https://pgcb.gov.bd/pages/downloads/6922dacfdbfbab28ce056ae5 (grid map and data), and from the authors' ETAP model of the Rangpur 11 kV network. Only the numerical parameters derived from the PGCB material are included here.

## Trained models (models/)
State dictionaries (`*.pt`, PyTorch) of every trained neural network: ANN (classifier and distance networks, three seeds), ANN scored on fresh set 2, CNN-LSTM and GRU (three seeds each; the multi-task networks scored on the main test, fresh set and location-disjoint fresh set 2). Per-event predictions are in `results/` (`preds.npz` per model where included). `code/pf_seq_f2.py` scores the sequence models against Takagi and XGBoost on fresh set 2; `code/chain_f2.sh` retrains them. The inputs are the 47 features and, for CNN-LSTM/GRU, the 128x6 waveform windows built with `features2.seqwin`.

## Files as uploaded to the data repository
The repository holds the same material as separate archives (each under 30 MB):
- `01_code_docs_results.zip`: README, licence, citation file, code, notebooks, results, figures.
- `02_trained_models.zip`: weights of the trained neural networks.
- `03_data_tables_*.zip`: metadata, feature tables, split and Takagi estimates (CSV).
- `wf_main.h5.part*`, `wf_fresh.h5.part*`, `wf_fresh2.h5.part*`: the three waveform files, cut into parts of 25 MB. Join them with `cat wf_main.h5.part* > wf_main.h5` (and likewise for the other two) and check them with `md5sum -c MD5SUMS.txt`.
