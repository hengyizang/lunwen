# DUDU-BLDC 1.5 dataset

*A complementary dataset for fault diagnosis of brushless direct-current
motors*

DUDU-BLDC 1.5 is a reproducible dataset for studying condition monitoring and
fault diagnosis in brushless direct-current (BLDC) motors. It contains raw
measurements and an analysis-ready feature table from a controlled experiment
with healthy motors, motors with an electrically damaged state, and motors
operated with an added mechanical imbalance.

This dataset continues the DUDU-BLDC research and complements the original
[DUDU-BLDC dataset](https://doi.org/10.5281/zenodo.15522163). It adds a new
measurement campaign conducted under a different acquisition configuration;
it does not replace or duplicate the original dataset.

The measurement campaign was conducted on 9 March 2026 at the Laboratory of
Digital Control, AGH University of Krakow. The repository follows the TIER
Protocol and preserves the original recordings together with the metadata,
processing code, validation checks, and documentation needed to reproduce the
derived dataset.

## Experiment

The experiment used five Fein EC48 BLDC motors. Two motors (`NOWY` and `NOWY2`)
formed the healthy reference population, while three motors (`F1`, `F3`, and
`F8`) formed the electrical-fault population. Each motor was measured both
without and with a cable-tie mechanical imbalance. Five repeated recordings
were collected for every motor and mechanical condition, giving 50 recordings
in total.

The experimental design produces four diagnostic labels:

| Label | Motor population | Mechanical imbalance | Raw recordings |
| --- | --- | --- | ---: |
| `Healthy` | healthy reference | absent | 10 |
| `Mech_Damage` | healthy reference | present | 10 |
| `Elec_Damage` | electrical fault | absent | 15 |
| `Mech_Elec_Damage` | electrical fault | present | 15 |

The test stand comprised the BLDC motor and its original Fein ASCM 18 QM drive
unit, powered by an 18 V, 6 Ah Li-ion battery. Total current was measured with
an Allegro ACS712-20 Hall-effect sensor, and shaft speed with a Lasergage
A2108/LSR non-contact laser tachometer. An MCC USB-1608FS-Plus data-acquisition
unit recorded nine channels at 20 kHz. The processing pipeline uses measurement
time, the current-sensor voltage, and the digital speed-pulse channel.

## Dataset contents and processing

The repository preserves all 50 original DASYLab CSV recordings. Its
deterministic preprocessing pipeline converts the measured current voltage to
amperes, reconstructs rotational speed from pulse edges, removes the first two
seconds of each recording, rejects residual low-speed windows, and retains the
first eight eligible 0.8-second windows per recording.

The resulting analysis table contains 400 rows. Each row represents one
retained window and contains 26 engineered current and rotational-speed
features, a four-state diagnostic label, and provenance fields identifying the
source recording, motor, mechanical condition, and window.

## Intended use and important limitations

The dataset supports reproducible studies of BLDC condition monitoring,
feature behaviour, and diagnostic methods. Electrical fault state is confounded
with motor identity: the healthy and electrically damaged observations come
from different physical motors. The dataset therefore does not provide an
unconfounded test of generalisation to electrical damage. Windows derived from
the same recording are correlated and must be kept together when constructing
training and test splits; use `recording_id` as the grouping variable.

The exact demagnetisation severity of motors `F1`, `F3`, and `F8` is not
documented. Additional measurement and feature-specific cautions are listed in
`docs/dataset-limitations.md`.

## Environment and versions

The exact production environment is declared in `environment.yml`. Its name is
`dudu-bldc-1-5-dataset` and its Python version is 3.11.15.

## Project structure

<!-- BEGIN TIER PROJECT TREE -->
```text
data/input/                 preserved raw DASYLab recordings
data/metadata/              generated recording, motor, and checksum metadata
data/intermediate/          reserved for generated intermediate data
data/analysis/              processed 400-row feature table
docs/                       data sources, limitations, and Data Appendix
scripts/processing/         deterministic preprocessing implementation
scripts/reproduce.py        dataset-only reproduction entry point
outputs/data_appendix/      generated appendix statistics and figures
outputs/results/            generated validation report
```
<!-- END TIER PROJECT TREE -->

## Reproduction instructions

<!-- BEGIN TIER REPRODUCTION STEPS -->
1. Create the environment: `conda env create -f environment.yml`
2. Activate the environment: `conda activate dudu-bldc-1-5-dataset`
3. Run the entry point: `python scripts/reproduce.py`
<!-- END TIER REPRODUCTION STEPS -->

The entry point executes only the dataset workflow:

```text
raw recordings -> preprocessing -> metadata generation -> data validation
-> processed feature table -> Data Appendix
```

It performs no analysis beyond dataset production, validation, and
documentation generation.

## Inputs and outputs

- Input: `data/input/*.CSV` (50 preserved recordings).
- Analysis data: `data/analysis/motors_dudu_bldc_1_5.csv` (400 rows).
- Metadata: `data/metadata/`.
- Validation result: `outputs/results/dataset-validation.json`.
- Data Appendix: `docs/data-appendix.md` and `outputs/data_appendix/`.

## Script order

1. `scripts/processing/preprocess_recordings.py`
2. `scripts/generate_metadata.py`
3. `scripts/validate_variable_coverage.py`
4. `scripts/validate_data.py`
5. `scripts/validate_dataset.py`
6. `scripts/generate_descriptive_outputs.py`
7. `scripts/render_data_appendix.py`

## Data restrictions and licence

All raw recordings, processed data, metadata, documentation, and preprocessing
code in this dataset package are approved for unrestricted public release under
the Creative Commons Attribution 4.0 International licence (CC BY 4.0). See
`LICENSE` for the licence notice and `CITATION.cff` for citation metadata.

## Contributors and provenance

The campaign was conducted at the Laboratory of Digital Control, AGH
University of Krakow, by Marek Karbowniczyn under the supervision of Paweł
Piątek, with assistance from Paweł Kocwa. Agnieszka Piątek preprocessed the
data under the supervision of Jerzy Baranowski. The ordered dataset authors
and contact details are recorded in `CITATION.cff`.

## Documentation

- Data provenance: `docs/data-sources.md`
- Dataset limitations: `docs/dataset-limitations.md`
- Data Appendix: `docs/data-appendix.md`
