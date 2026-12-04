# BLDC-LSEC acquisition and analysis

Use Python 3.11 or later. Acquisition was recorded with Python 3.11.9 and pySerial 3.5. Source files under acquisition/main and acquisition/early are exact byte matches to the two sets of digests in run.json. Preserve their line endings when archiving or cloning. The historical filenames mention other modes; this dataset used the BEMF-ZCD serial paths.

## Reproduce the paper

From this directory, replace DATASET with the unpacked BLDC_LSEC_Dataset_v1 folder and RESULTS with a separate output directory.

    python -m pip install -r requirements.txt
    python analyze_release.py DATASET RESULTS --figures
    python verify_release.py DATASET --decoded

The analyzer writes run_metrics.csv, pi_conditions.csv, coverage.pdf and pi_traces.pdf. Omit --figures for a standard-library-only calculation. The condition table averages run means over uninterrupted runs. PI restart labels are cross-checked against transmitted fault code 4. The integrity checker verifies SHA-256 and file sizes; --decoded additionally verifies decompressed CSV bytes. Add --run-id and a full ID to check one recording. Verification can take several minutes. Tables supplied with the dataset were calculated from the same measurement files.

## Check digital evidence for one run

Build the scanner with a C++17 GNU-compatible compiler, such as MinGW-w64 on Windows. Pass the run folder containing msp.csv and digital.csv.gz. The wrapper needs temporary disk space for one uncompressed export.

    g++ -O2 -std=c++17 logic_audit.cpp -o logic_audit.exe
    python check_digital.py RUN_DIRECTORY ./logic_audit.exe

On Linux or macOS the executable may instead be named logic_audit. The JSON report includes malformed rows, time reversals, changes by channel group and PWM-sync period statistics. Gate input edges describe commands at the driver. The nFAULT low-marker count detects assertion; it is not a count of distinct faults. Time overlap uses the first through last MSP packet. The archive retains digital margins outside this window.

## Acquisition and curation

Select the acquisition subdirectory by comparing recorder_sha256 in run.json with recorder_versions.csv. All five acquisition modules from one revision must remain together. The paired launcher documents its serial and bench arguments through --help. Use a fresh output directory. Its schedule coordinates the serial readers. Saleae recording and DL24 switching are separate operator actions. The analysis scripts never require a serial port.

    python acquisition/main/capture_telemetry_pair_F2800_MSP430.py --help

If the original Local Captures directory is available, the release selection can be replayed into a new directory without editing a raw capture.

    python verify_release.py DATASET --recreate LOCAL_CAPTURES --output NEW_DIRECTORY

This command recreates measurement files using the published selection and manifest. It checks decoded bytes and preserves the source hierarchy mapping in selection.csv. A different zlib implementation can yield a different compressed digest for identical decoded data. The source distribution records acquisition and analysis code. Firmware images are identified in each run manifest. The code is released under the MIT License (see LICENSE); the dataset is licensed separately under CC BY 4.0.

## Compare encoder travel with Hall timing

From the code directory, run the following command with one or more released run directories. It reads the compressed waveform directly and writes a CSV to standard output.

    python compare_reference.py RUN_DIRECTORY [RUN_DIRECTORY ...]

To reproduce reference_windows.csv, select the uncoupled 48 V runs and the uncoupled 17 V GUI19 run, in run_index.csv order. Use this comparison on steady, continuously rotating windows. Encoder speed uses signed 32-bit count travel, 4000 counts per revolution, and the device milliseconds between the first and last encoder packets in each host-time window. Hall B uses UTC relative to the scheduled start. A rising edge must be bounded by low and high levels each lasting over 400 microseconds. Periods between successive qualified rises in the window must be strictly between 4 and 150 milliseconds. Divide 60 by three pole pairs and by the median accepted period in seconds to obtain shaft-speed magnitude. All thresholds apply only to the derived Hall comparison. The compressed CSV preserves all recorded transitions.
