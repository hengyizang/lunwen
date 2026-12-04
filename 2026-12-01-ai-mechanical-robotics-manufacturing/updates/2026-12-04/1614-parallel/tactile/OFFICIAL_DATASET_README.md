# Piezo Decoupling Dataset

## Overview

This dataset supports the article **“Hardware-encoded modality separation for multimodal sensing and artificial perception.”** It contains the raw time-series measurements for the main object-classification and motorized experiments, processed continuous wavelet transform (CWT) tensors for the motorized and contact-position tests, and a versioned snapshot of the analysis code. The provided preprocessing scripts generate the one-, two-, and three-channel CWT tensors used for the main classification and channel-ablation analyses.

- Related article DOI: **[add DOI when assigned]**
- Dataset DOI: **[10.5281/zenodo.22972999](https://doi.org/10.5281/zenodo.22972999)**
- Code repository: `https://github.com/FabioCannavaro/Piezo_Decoupling`
- Data license: **Creative Commons Attribution 4.0 International (CC BY 4.0)**

## Dataset contents

The Zenodo record should contain the following archives:

| Archive | Contents |
|---|---|
| `raw.zip` | Raw classification CSV files and raw motorized-test CSV files |
| `processed_MOT.zip` | Processed motorized-test tensors |
| `position_test_processed.zip` | Processed center/left/right contact-position tensors |
| `Piezo_Decoupling_code_v1.0.zip` | Versioned snapshot of the preprocessing, training, evaluation, benchmarking, and real-time inference code |

The main one-, two-, and three-channel CWT tensors are derived data and are not distributed as separate archives. They can be generated from the raw classification CSV files using the preprocessing commands provided below. The processed motorized and contact-position tensors used for the reported external evaluations are included directly.

## Folder structure

After extracting the archives, place the folders under `data/` in the code repository:

```text
data/
  raw/
    clipper/
    earbud/
    eraser/
    finger/
    hotpeltier/
    peltier/
    pen/
    sponge/
  MOTORIZED/
    hotpeltier/
    peltier/
    sponge/
  odd/
    eraser/
      center/
      left/
      right/
    finger/
      center/
      left/
      right/
    sponge/
      center/
      left/
      right/
  processed_MOT/
  processed_centered_3ch/ # generated from raw CSV files
  processed_center_2ch/   # generated from raw CSV files
  processed_1ch/          # generated from raw CSV files
```

The historical folder name `odd/` refers to the independent **contact-position variation test**. It is not an outlier-removal folder. The position-test data were not used for training, validation, hyperparameter tuning, or model selection.

## Main classification dataset

The main dataset contains 2,400 measurements:

- 8 object classes
- 3 independently fabricated sensor devices
- 10 measurement days
- 10 trials per object, device, and day

Therefore, each object class contains 300 raw CSV files.

### File naming

Example:

```text
Day01_D1_T01.csv
```

| Component | Meaning |
|---|---|
| `Day01` | Measurement day 1 |
| `D1` | Sensor device 1 |
| `T01` | Trial 1 |

The measurement-day prefix is used as the grouping variable for date-separated cross-validation.

### Raw CSV columns

The main raw CSV files contain:

| Column | Description | Unit |
|---|---|---|
| `Time` | Elapsed acquisition time | seconds |
| `25W` | Temperature-sensitive sensor channel | digitized sensor output (arbitrary units) |
| `25X` | First strain-sensitive sensor channel | digitized sensor output (arbitrary units) |
| `25Y` | Second strain-sensitive sensor channel | digitized sensor output (arbitrary units) |

The sampling interval is approximately 0.02 s (approximately 50 Hz). Raw recording lengths vary; the preprocessing pipeline resamples the signals and converts them into fixed-size CWT tensors.

## Motorized external test

The `MOTORIZED/` folder contains 150 raw CSV files:

- hot Peltier: 50
- Peltier: 50
- sponge: 50

The motorized CSV files contain `Time`, `25W`, `25X`, `25Y`, `25Z`, `25P`, and `25Q`. Only `25W`, `25X`, and `25Y` were used in the reported analysis. The additional acquisition channels `25Z`, `25P`, and `25Q` were recorded but were not used for preprocessing, model training, validation, or evaluation.

## Contact-position variation test

The `odd/` folder contains 90 processed NPY tensors:

- 3 classes: eraser, finger, and sponge
- 3 contact positions: center, left, and right
- 10 trials for each class-position combination

Each file is a `float32` NumPy array with shape `(3, 96, 256)`.

## Generated and archived NPY format

Generated and archived processed files use NumPy arrays with shape:

```text
(channels, frequency_bins, time_bins)
```

with:

- frequency bins: 96
- time bins: 256
- data type: `float32`
- values: `log1p`-scaled CWT magnitudes

Channel order:

| Dataset | Availability | Shape | Channel order |
|---|---|---:|---|
| `processed_centered_3ch` | Generated from `raw.zip` | `(3, 96, 256)` | strain X, strain Y, temperature |
| `processed_center_2ch` | Generated from `raw.zip` | `(2, 96, 256)` | strain X, strain Y |
| `processed_1ch` | Generated from `raw.zip` | `(1, 96, 256)` | strain X |
| `processed_MOT` | Included in `processed_MOT.zip` | `(3, 96, 256)` | strain X, strain Y, temperature |
| Contact-position tensors | Included in `position_test_processed.zip` | `(3, 96, 256)` | strain X, strain Y, temperature |

An `index.json` file may accompany each processed dataset. Each entry records the relative file path, class label, and measurement-day group.

## Preprocessing

The paper preprocessing code is provided in the Zenodo code snapshot and GitHub repository:

```text
scripts/preprocess_raw.py
scripts/preprocess_raw_1ch.py
```

Main processing steps:

1. Read the raw CSV and detect the time, strain, and temperature columns.
2. Resample each signal to a target sampling rate of 50 Hz.
3. Subtract the median baseline from the strain channels.
4. Apply a 0.1–15 Hz fourth-order Butterworth band-pass filter to strain.
5. Apply a 1 Hz fourth-order Butterworth low-pass filter to temperature.
6. Calculate a generalized Morse CWT.
7. Interpolate the result to 96 frequency bins and 256 time bins.
8. Apply `log1p` magnitude scaling and save as `float32` NPY.

Generate three-channel data:

```bash
python -m scripts.preprocess_raw \
  --input_dir data/raw \
  --output_dir data/processed_centered_3ch \
  --include_temp
```

Generate two-channel data:

```bash
python -m scripts.preprocess_raw \
  --input_dir data/raw \
  --output_dir data/processed_center_2ch
```

Generate one-channel data:

```bash
python -m scripts.preprocess_raw_1ch \
  --input_dir data/raw \
  --output_dir data/processed_1ch
```

## Cross-validation protocol

The main classification results use date-separated 10-fold evaluation. For each fold:

- all measurements from one day are held out as the test set;
- all measurements from another day are used as the validation set;
- the remaining days are used for training.

Samples from a held-out day must not be included in training. The contact-position variation data are evaluated only after model development and are not included in training or validation.

## Software environment

The analysis code requires Python 3.10 or later. Direct Python dependencies are listed in `requirements.txt` in the code repository. A CUDA-capable system is required for the supplied training workflow.

## Data integrity

Before uploading or after downloading, users may verify archive integrity with SHA-256 checksums. A `SHA256SUMS.txt` file should be generated after all archives are finalized and uploaded with the dataset.

On macOS or Linux:

```bash
shasum -a 256 *.zip > SHA256SUMS.txt
```

## Privacy and ethical considerations

This object-classification dataset does not contain names, contact information, or other directly identifying personal information. Verify all filenames and metadata once more before public release.

## Citation

When using this dataset, cite the associated article and the Zenodo dataset record:

```text
[Add final article citation]
[Add final Zenodo dataset citation and DOI]
```

## Contact

For questions about the dataset, contact the corresponding author listed in the associated article.
