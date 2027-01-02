# P262 / D475 — Multimodal IMU–RTLS Manufacturing Motion Dataset

**Audit date (Asia/Shanghai): 2027-01-02**  
**Disposition:** qualified new paper + dataset entry; raw archive download attempted but not completed in this runtime. No local extraction, cleaning, or SHA-256 is claimed.

## Paper and dataset identity

- Paper: Andrea Sbaragli and Matteo Nardello, “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition,” *Sensors* 2026, 26(20), 6665.
- DOI: https://doi.org/10.3390/s26206665
- First online publication: 2026-10-21 (received 2026-09-21; revised 2026-10-04; accepted 2026-10-19).
- Dataset: “Multimodal Worker Activity Recognition Datasets for Manufacturing: RTLS and IMU,” Zenodo v1, DOI https://doi.org/10.5281/zenodo.23266446.
- Dataset release date: 2026-10-09; modified 2026-10-20. Dataset release predates the paper and is recorded separately.
- Official archive listing: WAR_Dataset.zip, 82.9 MB, MD5 displayed by Zenodo: 583700a349432d6e9a311bdac5c72ac4. Zenodo metadata separately reports data volume 3.8 GB; this discrepancy is unresolved and must not be silently reconciled.
- Dataset license: CC BY 4.0 on the Zenodo record. Paper is also CC BY.

## Data contents and units

Two datasets from separate acquisition campaigns:

1. **RMS Gross WAR**: 814,065 RTLS positioning samples; eight production layouts/setups, each repeated twice; more than 40 workers. Labels represent workstation proximity and logistic movement/events (e.g., workstations, robot, storage, travel). RTLS sampling is at least 10 Hz.
2. **Assembly Fine WAR**: approximately seven hours and more than one million sensor samples from 50 complete centrifugal-pump assembly repetitions by three workers. Two IMUs capture motion; an RFID smart glove captures component/tool interactions. Five operation classes are evaluated. IMU sampling is at least 52 Hz.

Do not conflate a sample, sliding window, complete assembly repetition, worker, or production setup.

## Verified AI experiments

### Gross WAR
- LSTM: one recurrent layer, hidden size 256, 278,536 parameters; 128-sample windows, one-sample stride; min-max scaling; Adam 1e-4; batch 64; 300 epochs; seed 1.
- Baselines: Industrial DBSCAN and Random Forest.
- Split target: 70/15/15. Whole recording-day/setup combinations are assigned to subsets, with two exceptions split by operator; all recordings from an individual operator within those combinations remain in one subset.
- Results: Industrial DBSCAN F1 87%; LSTM F1 86%; RF F1 82%. LSTM is selected as the operational baseline because its Storage-class F1 is 92%, versus 64% for DBSCAN.

### Fine WAR
- Models: Transformer, ResNet, SqueezeNet.
- Transformer uses feature-extracted IMU windows; CNNs use raw IMU signals.
- 128-sample windows; Transformer feature table has 19,278 labelled windows × 30 features. Raw CNN input has almost one million sample points.
- Same source-recording allocation across models; train/validation/test split is made before feature extraction. Complete recording days 1–3 train, day 4 validation, day 5 test. Participant 3 basic-operation repetitions are randomly allocated as complete repetition windows.
- Training uses seed 42, Adam 1e-3, maximum 300 epochs, early stopping after 30 epochs without validation macro-F1 improvement; training-only mean/std used for standardization.
- Results: SqueezeNet macro-F1 85.2%; ResNet 84.3%; Transformer 82.0%. SqueezeNet is the reported baseline.

## Leakage, generalization, and interpretation

- The authors provide GrossSplit.xlsx, range.xlsx, and DataSplit.txt in the repository to reconstruct the allocation.
- Gross data are grouped by recording day/setup and operator, but two day/setup combinations are split between subsets by operator. Operator-level separation is preserved within those combinations.
- Fine data keep complete recording days together for most participants; Participant 3 basic-operation repetitions are randomly allocated as complete repetition windows. This is safer than random overlapping-window splitting, but it does not establish unseen-worker generalization: only three workers participated.
- Fine benchmark compares full pipelines, because Transformer uses engineered features and CNNs use raw IMU. ResNet vs SqueezeNet is the cleaner architecture comparison.
- Authors explicitly identify transition-rich activities as the main recognition bottleneck and propose future tests with more subjects, layouts, recording/operator-preserving splits and repeated seeds.
- The 85.2% score is an activity-classification F1, not a robot success rate or product-quality rate.

## Reproducibility and access

- Zenodo provides one archive and a fixed v1 record; Python is listed as the software language.
- The article documents split reconstruction files, model configurations, seeds and training protocols.
- The Zenodo record shows CC BY 4.0, supporting redistribution subject to attribution and license terms.
- A download was attempted from the Zenodo file URL in this session, but the runtime could not resolve the host (DNS failure). Therefore no claim is made that the archive was downloaded, inspected, cleaned, subsetted or hashed locally.
- Zenodo's listed archive size (82.9 MB) conflicts with its separately reported 3.8 GB data volume. Resolve by inspecting the actual archive and record metadata before mirroring.

## Decision

Assign **P262 / D475** because this is a newly registered paper-dataset pair in the existing index, with actual ML benchmarks, public fixed-version raw data, explicit license and documented split protocol. Do not upload the raw archive until its actual content, size and checksum are verified.