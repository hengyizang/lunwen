# Audit: Multimodal Worker Activity Recognition Datasets for Manufacturing (2026-12-26)

## Admission decision
**Qualifies as a new AI-evaluated manufacturing dataset candidate / main-list addition**, subject to index-owner review. It is not merely a data paper: the companion study reports trained and tested ML baselines on both datasets, with reproducible split manifests in the released archive.

## Bibliography and dates
- Andrea Sbaragli; Matteo Nardello.
- “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition.”
- Sensors 2026, 26(20), 6665.
- DOI: https://doi.org/10.3390/s26206665
- Version of Record published 2026-10-21 (received 2026-09-21; revised 2026-10-04; accepted 2026-10-19).
- Dataset record: https://doi.org/10.5281/zenodo.23266446, v1, published 2026-10-09, modified 2026-10-20.
- Zenodo archive: WAR_Dataset.zip, 82.9 MB; MD5 shown by Zenodo: 583700a349432d6e9a311bdac5c72ac4. No local SHA-256 was computed in this audit.

## Data contents and units
1. **RMS Gross WAR**: 814,065 UWB/RTLS positioning samples; eight reconfigurable production setups, each repeated twice on different days; more than 40 workers. Six anchors; worker tags sampled at 10 Hz, workstation tags at 1 Hz. Labels cover workstation proximity, robot workstation, storage and travel/logistics.
2. **Assembly Fine WAR**: >1,000,000 raw multimodal samples over approximately 7 hours; 50 complete multistage centrifugal-pump assembly cycles; three workers; two IMUs (hand and upper back, 52 Hz) plus RFID smart glove (10 Hz). Five classes: pick/deposit, hex, jack, Phillips and Manual/transitions.
3. Fine-WAR Transformer feature representation: 19,278 labelled windows × 30 features; CNNs use nearly one million raw IMU samples.

## Actual AI experiments
- Gross: one-layer LSTM (278,536 parameters), Random Forest (70 trees), and Industrial DBSCAN. Test micro-F1: DBSCAN 87%, LSTM 86%, RF 82%. LSTM is selected as the operational baseline because Storage F1 is 92% vs 64% for DBSCAN.
- Fine: encoder-only Transformer (76,233 parameters), 1D ResNet (1,106,181), 1D SqueezeNet (360,325). Test macro-F1: 82.0%, 84.3%, 85.2%, respectively. SqueezeNet Manual-class F1 is 73.5%.
- Training details: gross LSTM 128-sample windows, one-sample stride, Adam 1e-4, 300 epochs, seed 1. Fine models use Adam 1e-3, seed 42, max 300 epochs and early stopping after 30 epochs without validation macro-F1 improvement.

## Split / leakage audit
- Gross: 70/15/15 train/validation/test. Recordings grouped by recording-day × setup, with two explicitly documented exceptions where a setup/day is split by operator. Each individual operator's recordings within that combination remain in one subset. Feature extraction occurs after partitioning. GrossSplit.xlsx records day/setup/operator/split.
- Fine: 70/15/15. Complete assembly recordings from Days 1–3 train, Day 4 validation, Day 5 test. Participant 3's basic-operation continuous recording is segmented into non-overlapping repetition windows, then repetitions are randomly allocated stratified to target split ratio/class distribution. DataSplit.txt and range.xlsx support reconstruction.
- Important caveats: only three workers in fine assembly; participant 3's basic-operation repetition-level random split can still place same-person motion characteristics across subsets. The five days are a useful temporal grouping for full assemblies but do not establish generalisation to unseen workers. Gross exceptions are documented but merit scrutiny for cross-setup generalisation. Class imbalance and the composite Manual class are material; report macro/class F1, not only micro-F1. Paper itself identifies Travel and Manual/transitions as hardest classes.
- Authors state future work will add subjects/classes and test repeated seeds and boundary-preserving splits; current results are a baseline, not evidence of broad cross-worker generalisation.

## License, privacy and reproducibility
- Zenodo data license: CC BY 4.0.
- Paper: CC BY.
- Participant data are anonymised; identity linkage is not included. Video recordings used for annotation were deleted after one week according to the data-handling statement.
- Python 3.11 is cited for preprocessing. Exact split files and model/training details are described in the paper and archive. The archive is 82.9 MB and directly downloadable.
- No data copied or redistributed in this update; official Zenodo entry retained as source of truth.

## Classification
**AI × smart manufacturing / mechatronics / human–robot collaborative assembly.** Strong main-list candidate because it combines actual industrial worker-motion sensing, collaborative-robot workstation context, complete pump-assembly sequences, downloadable CC-BY data and trained AI baselines.
