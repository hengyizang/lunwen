# 2026-12-17 04:19 Shanghai — piezoelectric tactile slip dataset audit

## Decision
Add P272 and D479. This is a real embedded tactile-ML experiment with an accessible CC BY 4.0 Zenodo dataset. Do not mirror the raw archive in this run: the download endpoint could not be opened by the available retrieval environment, so no local extraction, cleaning, or SHA-256 has been performed.

## Bibliography and dates
- R. Khalifeh, M. Yaacoub, C. Gianoglio, M. Valle, Y. Abbass, “Contact Events and Slip Onset Detection Based on a Piezoelectric Sensing System and Embedded Machine Learning,” IEEE Sensors Letters, vol. 10, no. 8, Art. 5504804 (2026).
- DOI: 10.1109/LSENS.2026.3714000.
- Secondary publication metadata (Scilit) lists 2026-08-01. IEEE Xplore's DOI landing page redirected to document 11611704 but was blocked by its JavaScript/robot check in this run; treat the exact first-online date as requiring final publisher-metadata confirmation.
- The accepted author manuscript is available on ResearchGate and states CC BY-NC-ND 4.0; do not confuse this article licence with the Zenodo data licence.
- Dataset: Zenodo record 23949914, version v1, published 2026-11-04, DOI 10.5281/zenodo.23949914, CC BY 4.0.

## Data
- Eight P(VDF-TrFE) piezoelectric sensing elements integrated into a compliant biomimetic fingertip; 2 kHz acquisition.
- A 3-axis Cartesian robot interacts with a rigid 3D-printed PLA object. An ATI six-axis force/torque sensor supplies reference measurements.
- Main protocol repeats the physical sequence 300 times. Each trial yields contact onset, slip onset and contact release segments: 300 recordings per class, 900 event recordings total.
- Additional texture experiments use woven fabric, leather and white paper, 50 trials per texture. The Zenodo data card describes 300 observations per class in the main set; the paper's notation for the texture set and prose counts are not fully consistent (the prose implies 150 trials per event across three textures, while a displayed index bound suggests 300 total). Preserve this discrepancy pending archive inspection.
- Zenodo file listing reports Dataset.zip 307.6 MB; record-level data volume metadata says 8.0 GB. These may be compressed archive versus expanded volume but were not verified. Do not collapse the two measures.
- Zenodo CC BY 4.0 permits redistribution with attribution and change notice. The article author manuscript is CC BY-NC-ND 4.0; article text/figures must not be repackaged as though they inherit the dataset licence.
- Download attempt failed because the archive endpoint was not accessible through the current tool path. No archive was downloaded, inspected, extracted, cleaned, mirrored, or hashed.

## AI experiment
- 1D-CNN directly consumes raw eight-channel tactile windows. Architecture: convolution, ReLU, batch normalization, max-pooling, global average pooling and 3-class output; grid search over 8/16/32/64 filters and kernel sizes 2/3/4.
- MLP consumes 24 frequency features (mean frequency, median frequency, spectral entropy for each of eight sensors), with PCA-biplot feature ranking and grid search over depth 1–4 and hidden units 10/16/32.
- Window sizes 16, 32, 48, 64, 80 samples (8, 16, 24, 32, 40 ms at 2 kHz).
- Main set: at 48 samples/24 ms, 1D-CNN accuracy 95.43%, end-to-end latency 41.33 ms; at 64 samples accuracy 96.12%, latency 59.89 ms. MLP at 48 samples accuracy 85.55%, end-to-end latency 25.15 ms.
- Texture set: 1D-CNN at 48 samples accuracy 97.52%, latency 41.29 ms. It is a separate texture robustness experiment, not a same-trial holdout across arbitrary new objects.
- Embedded deployment: Arm Cortex-M4F/STM32, 14 kB RAM and 15 kB Flash.
- Paper reports 70/15/15 train/validation/test split, Adam 1e-2, batch 32, up to 1000 epochs, early stopping patience 5.

## Split and leakage audit
- The paper does not clearly state that the 70/15/15 partition is grouped by physical trial. Each physical trial yields three correlated event segments, then windows are extracted from those segments. If windows/segments from one physical trial are randomly assigned across train/validation/test, the test set is not independent at the trial level and reported accuracy may be optimistic.
- Recommended reproduction: assign complete physical trial IDs to train/validation/test before any segmentation; fit scalers and PCA feature ranking on training data only; keep all windows from an event/trial together; add leave-one-texture-out and, if possible, leave-one-object/collection-session-out evaluation.
- The dataset is a controlled rigid-object/weighted-slip setup. The paper itself states broader object geometries and slip directions remain future work. Do not claim general real-world grasping validation.
- Accuracy is window/event classification, not end-to-end successful grasp recovery or object-drop prevention.

## Source links
- IEEE DOI: https://doi.org/10.1109/LSENS.2026.3714000
- IEEE Xplore document: https://ieeexplore.ieee.org/document/11611704/
- Zenodo v1 dataset: https://zenodo.org/records/23949914
- Dataset DOI: https://doi.org/10.5281/zenodo.23949914
- Full accepted author manuscript (ResearchGate): https://www.researchgate.net/publication/410268275_Contact_Events_and_Slip_Onset_Detection_Based_on_a_Piezoelectric_Sensing_System_and_Embedded_Machine_Learning
- Publication metadata cross-check: https://www.scilit.com/publications/ef5e99f309eaf1253511f57b6dda1679
