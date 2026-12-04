# BLDC-LSEC | Low-Speed Sensorless Estimation and Control Dataset for Trapezoidal BLDC Motors

This version contains 192 selected runs recorded November 26–28, 2026, on one BL17E19-02-RO motor, all in the declared CCW direction. Use run_index.csv to select a run. The three campaigns are 41 uncoupled fixed-duty runs, 91 generator-coupled fixed-duty runs and 60 generator-coupled PI runs. The uncoupled subset includes 34 runs at 17 V and seven at 48 V across GUI18–GUI23. All coupled runs use a nominal 48 V bus. Some shaft speeds exceed 600 rpm.

- Version: 1.0
- DOI: 10.17632/gphc6wy6p5.1
- Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The companion code is licensed separately.
- Author and contact: Gedeon W. Dianda, Department of Electrical Engineering, Penn State Harrisburg (gwd5208@psu.edu).
- Cite as: Dianda, Gedeon (2026), "BLDC_LSEC_Dataset_v1", Mendeley Data, V1, doi: 10.17632/gphc6wy6p5.1

## Directory layout

    BLDC_LSEC_Dataset_v1/
      README.md, catalog_sha256.txt
      run_index.csv, selection.csv, data_dictionary.csv, file_manifest.csv
      run_metrics.csv, pi_conditions.csv, reference_windows.csv
      runs/
        <campaign>/            No_Load, At_Load or PI_Controller
          <condition>/
            RunNN/             run.json, msp.csv, f280.csv, digital.csv.gz (pi.csv in PI runs)
## Find a recording

For a paired comparison at 500 rpm, select PI_Controller and condition 20261127_PI500RPM_CC0p275A. Run01 had uninterrupted rotation and Run03 experienced a stall and restart. Follow relative_directory to run.json, msp.csv, f280.csv, pi.csv and digital.csv.gz. Fixed-duty runs have the same layout without the PI extension. The spelling of source identifiers and numerical zero values are preserved.

Each digital file is an individually gzip-compressed Saleae CSV. Read with a streaming CSV reader. A general spreadsheet application's row limit can silently discard most edges. Whole recordings have millions of rows. Decompression restores the input CSV byte for byte. Personal photos, operator videos, and redundant console logs are outside the measurement release. The loader requires no external media.

## Inputs, loads and clocks

The GUI percentage selects a firmware duty target; msp.csv contains the applied counts and period. The PI command is in mechanical rpm. The DL24 draw is commanded on the generator electrical output and is not a measurement of shaft torque. OFF in a coupled run means the generator is still attached. No_Load denotes an uncoupled shaft.

For current-step captures the operator used a stopwatch and separate load button at nominal 40 s ON and 100 s OFF within a nominal 120 s capture. OFF controls have no load step. The exact button instants are unobserved. Use controller state and encoder motion for motor startup and recovery. The analysis windows are half-open intervals [25,38), [55,95), and [105,119) s of the relevant stream's host elapsed time. They are analysis conventions, not measured switching timestamps.

MSP and PI rows join exactly on run_id and sample_index. Each encoder packet has its own index, direct device time and host time. For digital-to-host comparison use the exported UTC timestamp and capture_start_utc. Inspect alignment and timestamp ties before event-level comparisons. The firmware-reported short-window rpm differs in bandwidth from speed calculated by differencing encoder counts across packets. Use 4000 counts per shaft turn and signed 32-bit wrap correction. The motor has three pole pairs. The observed supply voltage is an MSP estimate. No run supplies calibrated shaft torque, high-bandwidth analog phase BEMF, or synchronous generator current.

## Catalog files

| File | Contents |
| --- | --- |
| run_index.csv | One row per released run. Includes command and bus settings, relative path, outcome, digital row count and bounds relative to scheduled UTC start (seconds), active-low markers in telemetry overlap, cumulative MSP sequence loss and suspect relay sample indices. Empty relay index lists mean none flagged. |
| selection.csv | One row per in-scope acquisition attempt. The inclusion flag is 1 or 0, and source_directory is relative to the original acquisition root. An excluded row's original signals remain outside this release. |
| data_dictionary.csv | One row per field in the measurement streams or run manifest. Names are case-sensitive. |
| file_manifest.csv | One row per distributed measurement file. bytes and sha256 describe its archived representation. source_bytes and source_sha256 describe the original bytes, including the expanded digital CSV. |
| run_metrics.csv | One row per run. Sample counts, encoder mean by time window (rpm), middle-window median controller feedback (rpm) and applied duty (counts), encoder-to-target mean absolute error for PI runs (rpm), presence of code 4, and cumulative missed MSP frames. |
| pi_conditions.csv | One row per tested PI speed and load setting. Counts of uninterrupted and restarted runs, mean of the uninterrupted runs' middle-window encoder means, and median of their middle-window controller feedback medians. Empty aggregate means no uninterrupted run. |
| reference_windows.csv | Encoder travel and Hall B speed over three steady windows of the seven uncoupled 48 V captures and one uncoupled 17 V GUI19 capture. Each row gives the run, interval bounds in seconds, numbers of packets and qualified Hall periods, signed encoder rpm, and Hall speed magnitude in rpm. |

## Quality and scope

Six PI runs experienced a software stall and restart. Keeping these trials is necessary to describe repeatability. A valid packet or a high nFAULT pin does not establish accurate rotation. Some released runs have tied host arrival times, sequence gaps or isolated suspect relayed readings. Inspect quality_note, msp_sequence_drops and relay_suspect_sample_indices before using a reference. f280.csv contains the independent direct encoder stream. At 48 V, GUI19 has two uncoupled repeats and each other uncoupled command has one. Use the measured encoder speed when limiting an analysis to 200–600 rpm. Empty values in derived tables denote inapplicability or an empty subgroup. Retain measured zeros.

Companion scripts reproduce the summary tables and figures and verify the checksums. For learning tasks, split by entire run or condition before creating time windows. A replicate is a distinct capture on the same bench. This dataset has no population-level motor or torque calibration claim.

## Verify a download

catalog_sha256.txt covers the documentation, indexes, derived tables and file_manifest.csv. From the dataset root, compare each line of catalog_sha256.txt with the SHA-256 of the named file, for example with `Get-FileHash -Algorithm SHA256` in PowerShell or `sha256sum` on Linux or macOS. The catalog uses Windows line endings, so `sha256sum -c` needs the carriage returns stripped first. file_manifest.csv then covers every file under runs/ (bytes and sha256 of the archived file, source_bytes and source_sha256 of the original). The companion code's verify_release.py automates both checks and is distributed separately from this dataset.

The source_directory column in selection.csv names the folders of the original acquisition tree. That tree is not part of this release; the column documents provenance only. Use relative_directory in run_index.csv to locate released files.
