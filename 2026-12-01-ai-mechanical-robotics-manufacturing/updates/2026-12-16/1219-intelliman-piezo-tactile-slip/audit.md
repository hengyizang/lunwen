# P267 / D478 — IntelliMan piezoelectric tactile contact and slip events

**Batch:** 2026-12-16 12:19 Asia/Shanghai  
**Status:** Main-list entry with a material split/leakage caveat; no raw files mirrored.

## Identity and dates
- Paper: Razan Khalifeh, Mohamad Yaacoub, Christian Gianoglio, Maurizio Valle, Yahya Abbass, “Contact Events and Slip Onset Detection Based on a Piezoelectric Sensing System and Embedded Machine Learning,” *IEEE Sensors Letters*, vol. 10, no. 8, Art. 5504804 (2026).
- DOI: https://doi.org/10.1109/LSENS.2026.3714000
- Indexed publication date: 2026-08-01. Treat this as the online/article date reported by bibliographic indexing; final IEEE landing-page timestamp should be checked if exact day is operationally important.
- Dataset: Zenodo record 23949914, v1, published 2026-11-04; DOI https://doi.org/10.5281/zenodo.23949914.
- Paper and dataset dates are distinct.

## Experimental system and units
- Eight P(VDF-TrFE) piezoelectric sensing units on a flexible substrate, integrated into a compliant fingertip.
- Sampling: 2 kHz across eight channels.
- Three-axis Cartesian robot interacts with a 3D-printed rigid object; ATI six-axis force/torque sensor supplies event-label reference.
- Main experiment: 300 trials, producing 900 labeled event recordings: 300 contact-onset, 300 slip-onset, 300 contact-release.
- Additional texture study: woven fabric, leather, white paper; 50 trials per texture. The paper's wording around 150 observations per event and 300 total texture observations is internally unclear and should not be silently reconciled.

## Actual AI experiments
- MLP trained on frequency-domain features (three selected features per channel; 24-dimensional feature vector).
- 1D-CNN trained directly on multichannel raw tactile windows.
- Adam, learning rate 1e-2, batch 32, up to 1000 epochs, early stopping; grid search for CNN filters/kernel and MLP depth/width.
- Paper reports a practical CNN setting around 95.5% recognition accuracy with about 41 ms end-to-end latency on an Arm Cortex-M4F / STM32 target; memory about 14 kB RAM and 15 kB Flash. Texture test reports 97.52% and 41.29 ms.
- Window-size reporting is inconsistent between prose/table units and sample counts. At 2 kHz, 48 samples equal 24 ms; preserve both reported sample count and stated temporal duration in any reproduction.

## Split/leakage audit
- The paper describes windowing/segmentation and then a 70/15/15 train/validation/test split. It does not clearly document a group split by original physical trial before window extraction.
- If overlapping windows from one recording are randomly distributed across splits, adjacent windows can share highly correlated signal content and inflate test performance.
- The published accuracy is therefore a reported benchmark result, not a verified trial-independent generalization estimate.
- Recommended reproduction: split by original trial ID first; keep all windows from a trial in one partition. For stronger transfer, hold out surface texture, object, collection session, or sensor assembly.
- No evidence in the paper of a physical gripper closed-loop grasp-and-recovery trial; task is tactile event recognition and embedded latency.

## Dataset access, version, size and rights
- Official record: https://zenodo.org/records/23949914
- Version: v1, 2026-11-04.
- Listed downloadable file: Dataset.zip, 307.6 MB; Zenodo page separately reports 8.0 GB “Data volume”. These are different reported quantities and must not be conflated.
- License: Creative Commons Attribution 4.0 International (dataset record).
- Attribution: cite the dataset DOI and the associated IEEE Sensors Letters article.
- No redistribution performed in this batch. The CC BY 4.0 record permits reuse subject to attribution, but any third-party material embedded in the archive should still be checked.

## Reproducibility gaps
- No trial-level immutable train/validation/test manifest confirmed.
- No raw-trial group split verified.
- Window size and time-unit descriptions need reconciliation.
- Texture trial/event count wording needs clarification.
- This batch did not download the ZIP, inspect internal files, calculate SHA-256, or create a cleaned subset. The Zenodo MD5 is publisher-supplied metadata, not a locally verified checksum.

## Decision
Include P267/D478 as an accessible, licensed tactile-mechatronics dataset with a real embedded-ML experiment, but attach a prominent warning that the published random window split may leak trial-level information. Do not use the reported accuracy as evidence of cross-trial or cross-texture generalization without a grouped re-evaluation.
