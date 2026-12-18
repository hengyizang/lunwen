# P288 / D498 — Piezoelectric tactile contact and slip-event recognition

## Decision
Include as a new robotics/mechatronics paper + dataset pair. The data release is new to this repository (DOI 10.5281/zenodo.23949914 was not found in the current dataset index); the associated IEEE paper predates the data deposit. Do not conflate the two dates.

## Paper and dataset chronology
- Paper: Razan Khalifeh, Mohamad Yaacoub, Christian Gianoglio, Maurizio Valle, Yahya Abbass, “Contact Events and Slip Onset Detection Based on a Piezoelectric Sensing System and Embedded Machine Learning,” IEEE Sensors Letters, 10(8), Art. 5504804, DOI [10.1109/LSENS.2026.3714000](https://doi.org/10.1109/LSENS.2026.3714000). Public bibliographic record reports 2026-08-01.
- Dataset: Zenodo record [10.5281/zenodo.23949914](https://doi.org/10.5281/zenodo.23949914), version v1, published/created 2026-11-04. This is the dataset release date, not the paper date.
- File: Dataset.zip, 307.6 MB (Zenodo file-list display); MD5 10ca4478a542c3f254add97385bada41. Zenodo page separately reports 8.0 GB as data volume; that conflicts with the single listed file size and is not treated as the downloadable archive size.
- Dataset licence: CC BY 4.0. Paper licence is separate: CC BY-NC-ND 4.0. Do not apply the paper licence to the dataset or vice versa.

## Experimental data
- Eight flexible P(VDF-TrFE) piezoelectric sensing units integrated into a biomimetic fingertip with compliant silicone.
- Sampling: 2 kHz across eight tactile channels.
- Three event classes: contact onset, slip onset, contact release.
- Main experiment: 300 trials per event class, 900 labelled event recordings total.
- Surface robustness supplement: woven fabric, leather, white paper; 50 trials per texture, reported as 150 trials per tactile event.
- Three-axis Cartesian robot interacts with a 3D-printed rigid object; suspended weight induces slip; six-axis force/torque sensor supplies reference signals for event labels.

## Actual AI experiments
- 1D-CNN trained directly on raw tactile windows.
- MLP trained on frequency-domain features (three selected features per sensor; 24-dimensional feature vector).
- The paper reports a selected 1D-CNN configuration at a 48-sample window (~24 ms at 2 kHz): 95.5% recognition accuracy, 41 ms end-to-end latency, 14 kB RAM and 15 kB flash on an Arm Cortex-M4F / STM32 deployment.
- Texture-set evaluation reports 97.52% accuracy and 41.29 ms end-to-end latency for the 1D-CNN. This is not a clean unseen-texture generalization claim: the paper trains/evaluates on the texture-specific dataset as a separate set.
- The MLP is a lower-accuracy, lower-latency comparator. The paper reports the best practical trade-off for 1D-CNN rather than a single accuracy-only result.

## Split and leakage audit
- The paper states a 70% train / 15% validation / 15% test split.
- The paper describes window segmentation and then states the split; it does not provide a trial-ID or session-ID manifest establishing that all windows from one physical trial remain in one partition.
- Consequently, overlapping or adjacent windows from a single recording may be distributed across partitions. Treat reported accuracy as the authors' within-dataset benchmark, not proven trial-independent generalization.
- The three texture experiments are a separate dataset; the reported texture result does not establish held-out-surface transfer unless a texture is fully withheld during training, which is not documented.
- The robot is a Cartesian test rig, not a deployed dexterous hand or production gripper. Generalization across objects, sensor builds, geometries, slip directions and robot embodiments remains untested.

## Reproducibility and access
- Raw dataset is publicly listed at Zenodo under CC BY 4.0.
- The paper describes Keras implementations, Adam (learning rate 1e-2), batch size 32, 1,000 epochs, early stopping (patience 5), and grid search over CNN filters/kernel sizes and MLP depth/width; embedded deployment uses STM32CubeIDE.
- No independently verified public training-code repository or immutable source-code release was located in this audit.
- Download attempt for the 307.6 MB ZIP failed in the current runtime. No extraction, cleaning, redistribution, or SHA-256 calculation is claimed. The Zenodo MD5 above is copied from the official record and is not a locally verified checksum.

## Sources
See [sources.md](sources.md).
