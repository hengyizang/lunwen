# Multimodal Worker Activity Recognition Datasets for Manufacturing — audit

Audit date: 2026-12-25 06:19 Asia/Shanghai

## Identity and dates
- Paper: Andrea Sbaragli & Matteo Nardello, “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition”, Sensors 2026, 26(20), 6665.
- DOI: https://doi.org/10.3390/s26206665
- Publisher publication date: 2026-10-21 (received 2026-09-21; revised 2026-10-04; accepted 2026-10-19).
- Dataset record: Zenodo DOI 10.5281/zenodo.23266446, version v1, published 2026-10-09, modified 2026-10-20. Dataset predates the paper by 12 days.
- Dataset license: CC BY 4.0 (Zenodo record); article also CC BY. The paper's licence is not being used as a substitute for the dataset record.

## Public data and units
One Zenodo archive, WAR_Dataset.zip, listed at 82.9 MB; Zenodo record reports aggregate data volume 2.3 GB (archive-vs-expanded/record-statistics distinction not explained by the landing page; verify after extraction).
Two distinct campaigns:
1. RMS Gross WAR: 814,065 positioning samples, eight production layouts/setups each repeated twice, >40 workers; UWB/RTLS worker tags 10 Hz, workstation tags 1 Hz; six anchors; labels include workstation proximity, robot, storage and travel.
2. Assembly Fine WAR: about 7 hours, >1,000,000 samples, 50 complete pump-assembly cycles, three workers; two IMUs at 52 Hz (dominant hand and upper back) plus RFID smart glove at 10 Hz. Five activity classes: pick/deposit, hex screwing, jack screwing, Phillips screwing and heterogeneous manual/transitional activity.
Raw dataset and exact split artefacts are stated to be public via Zenodo. The paper also describes split workbooks/text files within the repository.

## Actual AI experiments
Gross WAR:
- One-layer LSTM, hidden size 256, 278,536 parameters; overlapping windows of 128 samples, stride 1; Adam 1e-4, 300 epochs, seed 1; min-max scaling.
- Random Forest comparator (70 trees) and Industrial DBSCAN.
- 70/15/15 train/validation/test. Recording-day × setup grouped; two combinations split between operators while each operator remains wholly within one subset. Feature extraction follows partitioning.
- Aggregate micro-F1: DBSCAN 87%, LSTM 86%, RF 82%. LSTM is selected as operational baseline because Storage F1 is 92% versus DBSCAN 64%; Travel remains difficult (LSTM 48%, DBSCAN 52%).

Fine WAR:
- Transformer (76,233 parameters), 1D ResNet (1,106,181), SqueezeNet (360,325).
- Transformer uses 19,278 labelled feature samples × 30 features; CNNs use nearly one million raw IMU samples.
- 128-sample windows with 50% overlap for Transformer feature pipeline; day-group split: Days 1–3 train, Day 4 validation, Day 5 test. Participant 3 basic-operation continuous session is split into non-overlapping repetition windows then randomly assigned; exact split files named range.xlsx and DataSplit.txt.
- 70/15/15 target ratio; train-only mean/std normalization; seed 42; Adam 1e-3; max 300 epochs, early stopping after 30 epochs without validation macro-F1 improvement.
- Test macro-F1: SqueezeNet 85.2%, ResNet 84.3%, Transformer 82.0%. SqueezeNet Manual class F1 73.5%; transitions/manual activity are the hardest.

## Reproducibility and leakage risks
- Positive: explicit split artifacts are said to be included; gross partition is recording-day/setup and operator aware; fine partition keeps full recording days intact for Days 1–5; normalization is fit on training only.
- Limitation: gross dataset uses eight layouts repeated twice; it is not a large independent-factory benchmark. Fine dataset has only three workers and one pump assembly station.
- Participant 3's basic-operation continuous recording is split into non-overlapping repetition windows, not held out as a complete person; subject-independent generalization is not established.
- Fine Transformer vs CNN comparison changes both architecture and input representation, so it is a pipeline comparison; ResNet vs SqueezeNet is the cleaner raw-signal architecture comparison.
- Single annotator creates labels from video; boundary uncertainty and label subjectivity are not independently adjudicated.
- Overlapping 128-sample windows must never be randomly split across partitions. Preserve recording-day/setup/operator/repetition grouping in any new evaluation.
- Gross LSTM includes operator ID and timestamp-derived local/global clocks; these may encode campaign structure and should be ablated before claiming layout-independent generalization.
- The authors explicitly leave multi-layout generalization and repeated-seed sensitivity analysis for future work.

## Acquisition / extraction status
- Zenodo source page and file metadata verified. Attempted binary download from the exact official file URL in this run; transfer failed. No archive extraction, cleaning, redistribution, or local SHA-256 was performed. Do not claim a checksum or extracted subset.
- No raw data mirrored to this repository. The original CC BY 4.0 source is linked in sources.md; retain attribution and licence on any later permitted derivative.
