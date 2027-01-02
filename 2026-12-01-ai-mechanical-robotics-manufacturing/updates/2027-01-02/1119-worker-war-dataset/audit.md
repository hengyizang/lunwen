# Supplemental re-audit — existing P103 / D116

**Audit date (Asia/Shanghai): 2027-01-02**  
**Disposition:** this is an existing indexed paper–dataset pair. No new P/D identifier is assigned. This batch records a fresh primary-source verification and explicitly preserves the existing record identity.

## Paper and dataset identity

- Paper: Andrea Sbaragli and Matteo Nardello, “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition,” *Sensors* 2026, 26(20), 6665.
- DOI: https://doi.org/10.3390/s26206665
- First online publication: 2026-10-21 (received 2026-09-21; revised 2026-10-04; accepted 2026-10-19).
- Dataset: “Multimodal Worker Activity Recognition Datasets for Manufacturing: RTLS and IMU,” Zenodo record 23266446, DOI https://doi.org/10.5281/zenodo.23266446.
- Dataset release date: 2026-10-09; modified 2026-10-20. The dataset predates the paper; these dates must remain separate.
- Zenodo page displays a single archive WAR_Dataset.zip, 82.9 MB, MD5 583700a349432d6e9a311bdac5c72ac4.
- Zenodo separately reports “Data volume” 3.8 GB. This conflicts with the listed archive size and remains unresolved.
- Zenodo rights field: CC BY 4.0. The article is also CC BY.

## Verified dataset scope and AI experiments

### RMS Gross WAR
- 814,065 RTLS positioning samples; eight production setups, each repeated twice; more than 40 workers.
- Labels cover workstation proximity and logistics activity, including workstation, robot, storage and travel.
- LSTM: one recurrent layer, hidden size 256, 278,536 parameters; 128-sample windows, one-sample stride; min-max scaling; Adam 1e-4; batch 64; 300 epochs; seed 1.
- Baselines: Industrial DBSCAN and Random Forest.
- Target split 70/15/15. Whole recording-day/setup combinations are assigned to subsets, with two exceptions split by operator; all recordings from an individual operator within those combinations remain in one subset.
- Results: Industrial DBSCAN F1 87%; LSTM F1 86%; RF F1 82%. LSTM is selected as the operational baseline because its Storage-class F1 is 92%, versus 64% for DBSCAN.

### Assembly Fine WAR
- Approximately seven hours and more than one million samples from 50 complete centrifugal-pump assembly repetitions by three workers.
- Two IMUs capture worker motion; an RFID smart glove captures component/tool interactions.
- Models: Transformer, ResNet and SqueezeNet. Transformer uses feature-extracted IMU windows; CNNs use raw IMU streams.
- 128-sample windows; Transformer feature table has 19,278 labelled windows × 30 features.
- The split is made before feature extraction. Complete recording days 1–3 train, day 4 validation, day 5 test. Participant 3 basic-operation repetitions are allocated as complete non-overlapping repetition windows.
- Training uses seed 42, Adam 1e-3, maximum 300 epochs, early stopping after 30 epochs without validation macro-F1 improvement; standardization statistics are calculated on training data only.
- Results: SqueezeNet macro-F1 85.2%; ResNet 84.3%; Transformer 82.0%.

## Leakage and generalization caveats

- The paper identifies split-reconstruction files GrossSplit.xlsx, range.xlsx and DataSplit.txt.
- Gross split is based on recording-day/setup and operator, but two day/setup combinations are split between subsets by operator. Operator-level separation is preserved within those combinations.
- Fine split keeps complete recording days together for most participants; Participant 3 basic-operation repetitions are randomly allocated as complete repetition windows. This is safer than randomly splitting overlapping windows, but only three workers were recorded and unseen-worker generalization is not established.
- Fine WAR compares complete processing pipelines: the Transformer uses engineered features, while CNNs use raw IMU signals. ResNet vs SqueezeNet is the cleaner architecture comparison.
- Transition-rich activities are identified as the main recognition bottleneck.
- The 85.2% result is activity-classification macro-F1, not robot task success or product-quality pass rate.

## Reproducibility, access and actions

- Zenodo provides a fixed record and labels it v1; Python is listed as the software language.
- The article documents model configurations, seeds, split rules and reconstruction files.
- A direct download was attempted from the Zenodo archive URL in this session but failed because the execution runtime could not resolve the host. No new local extraction, cleaning, subset or SHA-256 is claimed.
- Do not mirror the archive until the 82.9 MB vs 3.8 GB metadata discrepancy is resolved by inspecting the downloaded archive and Zenodo API/file metadata.
- This resource is already present in the repository's existing index as P103 / D116. This batch is a supplemental audit only; do not allocate P262/D475 or duplicate the dataset entry.