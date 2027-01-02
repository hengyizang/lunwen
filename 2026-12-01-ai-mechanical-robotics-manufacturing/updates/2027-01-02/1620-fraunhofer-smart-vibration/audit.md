# Fraunhofer Smart Vibration Sensor Dataset — primary-source audit

Audit timestamp: 2027-01-02 16:20 Asia/Shanghai  
Status: qualified research/data candidate; binary download and file-level checksum not independently verified in this run.

## Identity and dates

- Title: *Smart Vibration Sensor Dataset for On-Device Tool Condition Classification in Milling Machines*.
- Repository: Fraunhofer Fordatis, handle 517.
- Dataset DOI shown in the record: http://dx.doi.org/10.24406/fordatis/480.
- Repository metadata: issued 2026-09; available/accessioned 2026-09-30 07:36:07 UTC.
- Authors: Akshaya Bindu Gowri, Joris Liebermann, André Schneider, Richard Meyer.
- This is a September 2026 data release. The associated AI experiment is documented separately in the Fraunhofer presentation *Smart Sensor for continuous condition monitoring and predictive maintenance of a milling machine*; do not conflate the data-release date with the presentation date or imply a journal DOI.

## Data access, scope, licence

Official record: https://fordatis.fraunhofer.de/handle/fordatis/517  
Files listed by the repository:
- mems_sensor_data.parquet — 59.16 MB.
- dataset_start_script.py — 5.85 kB.

The record describes vibration measurements for TinyML tool-condition classification. Experiments use a BMI270 MEMS accelerometer on an Arduino Nano 33 BLE Sense Rev2 / nRF52840 (Cortex-M4F), attached magnetically to a milling-machine spindle housing. The data description reports a sharp and a visibly worn end mill across nine process configurations.

The full metadata record explicitly states CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Attribution to Fraunhofer IIS and the named authors is required. The record's `fordatis.rawdata=false` field is important: do not label the Parquet file as an untouched raw acquisition archive without inspecting its schema and contents.

No immutable semantic version or release tag was visible in the record. Use the persistent repository handle/DOI and access date above; do not invent a v1.x label. The repository lists the two files and their sizes, but this audit did not successfully retrieve their bytes, so no SHA-256 is claimed.

## Actual AI experiment (separate associated research report)

Primary source: Fraunhofer presentation/report *Smart Sensor for continuous condition monitoring and predictive maintenance of a milling machine* by Joris Liebermann, Martin Lehmann, Dirk Mayer, André Schneider and Akshaya Bindu Gowri.

- Three-axis MEMS vibration sampling at 1,600 samples/s; the model pipeline uses the z-axis.
- Feature construction: 512-sample frames, 50% overlap, Hanning window, 64 magnitude-spectrum bins.
- Model: fully connected neural network, 64 inputs, two hidden layers, one output; TensorFlow/Keras; Adam; binary cross-entropy; 40 epochs.
- Split: 75:25 train/test.
- Reported data: 663 training samples per class and 166 test samples per class.
- Reported test accuracy: 97%; confusion matrix: true sharp predicted sharp 156, sharp predicted blunt 10, blunt predicted sharp 0, blunt predicted blunt 166.
- Deployment: 8-bit TensorFlow Lite quantization on Arduino; report says quantization preserved the test accuracy and describes shaker replay plus on-machine validation.

The presentation is a primary-source technical report, not a peer-reviewed journal article; no DOI for it was established here. Do not attach the data DOI to the presentation as if it were the report's DOI.

## Critical evaluation and leakage risks

1. The 75:25 split is described at the derived-window/sample level. Because windows are generated with 50% overlap from continuous recordings, a random window split can place highly correlated neighbouring windows from the same milling pass in train and test. The reported 97% therefore does not establish generalization to an unseen pass, tool, machine, material, or process configuration.
2. The confusion matrix shows 10 false positives (sharp predicted blunt) and no false negatives in the reported test set. The authors attribute false positives to low-energy toolpath transitions. Report precision/recall/F1 and class balance alongside accuracy.
3. The authors explicitly state that only a few experiments were conducted and that generalization to other materials, cutting parameters, or machines is not established.
4. The dataset landing page says nine process configurations, while the associated report's described acquisition run includes one sharp and one blunt tool pass (about 1 min 46 s active milling per condition). Verify which configurations/recordings are represented in the Parquet file before making a row-count or independent-run claim.
5. The dataset repository marks `fordatis.rawdata=false`. Inspect Parquet schema, timestamps, labels, and preprocessing before treating it as raw sensor samples or computing a sample count.

## Reproducibility

The repository provides a start script and a 59.16 MB Parquet file. The report specifies the feature extraction and model architecture, but the audit did not verify a complete training repository, exact random seed, split manifest, model weights, or per-configuration holdout. Reproduction should use grouped splits by complete milling pass/acquisition session and report cross-configuration results.

## Decision

Include as a qualified candidate for AI × mechanical machining / tool-condition monitoring because an actual embedded neural-network experiment and an accessible CC BY 4.0 data record are documented by Fraunhofer primary sources. Keep the leakage and generalization caveats prominent. Do not redistribute the Parquet or script until their bytes and attribution/metadata are checked; no local extraction or checksum was completed in this run. No permanent P/D number assigned pending reconciliation of open PR numbering.
