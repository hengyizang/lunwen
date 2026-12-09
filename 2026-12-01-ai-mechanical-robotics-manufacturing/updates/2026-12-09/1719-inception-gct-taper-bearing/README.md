# 2026-12-09 — Inception+GCT tapered-roller-bearing benchmark

## New linked research/data record

- Paper first published online: 2026-12-06, *Scientific Reports* Article in Press.
- DOI: https://doi.org/10.1038/s41598-026-83056-7
- Paper title: Comparative evaluation of convolutional neural network architectures with inception-GCT for bearing fault diagnosis.
- Official full text: https://www.nature.com/articles/s41598-026-83056-7
- Dataset record: https://zenodo.org/records/22109737 (DOI 10.5281/zenodo.22109737).
- Code record: https://zenodo.org/records/22845474 (DOI 10.5281/zenodo.22845474).
- Dataset record created 2026-08-26; this predates the paper and is recorded separately. The Zenodo page does not declare a dataset license. Treat the data as all-rights-reserved for redistribution until the authors clarify; keep the official download link only. Paper license is CC BY-NC-ND 4.0 and does not automatically license the dataset or code.

## Raw data scope and provenance

The Zenodo record lists 40 XLSX files, approximately 297.8 MB total: five bearing conditions (healthy plus four EDM-created faults) × four speeds (900, 1100, 1300, 1500 RPM) × two trials. Vibration was acquired at 12.8 kHz for approximately 10 seconds per condition/speed/trial. The test rig used a tapered roller bearing (25 mm bore, 52 mm outside diameter) and a Kistler 8763A50 accelerometer (100 mV/g). The data record is public and directly linked by the paper, but its license field is blank; no data files were mirrored or redistributed.

## Verified AI experiments

The paper proposes Inception + Gated Channel Transform (GCT), compared with LeNet, VGG, ResNet and DenseNet. It reports:
- Main temporally blocked split: 500-sample non-overlapping windows, 70:30 split before segmentation, 1,500 raw-sample purge gap, seed 42; 99.21% accuracy, 99.21% F1, MCC 0.9902.
- Five-fold stratified window-level CV: mean accuracy 99.11%.
- Leave-one-speed-out: mean accuracy 89.05%, mean F1 88.22%, MCC 0.8654; per held-out speed: 900 RPM 81.84%, 1100 RPM 91.24%, 1300 RPM 95.31%, 1500 RPM 87.81%.
- Two-trial direction swap: Trial 1→2 100.00%, Trial 2→1 98.403%, mean 99.2015% (only two directional runs).
- CWRU external test: 99.91%, but the paper states the split uses temporally separated portions of the same source recordings, not independent bearings.
- Severe synthetic noise remains a limitation: the clean-trained Inception+GCT falls to about 64.14% at 5 dB and 43.72% at 0 dB.
- Leave-one-class-out unknown detection is weak/uneven: mean unknown recall 45.32%, mean balanced accuracy 70.51%, mean AUROC 0.8259; one excluded class has 0% unknown recall.

## Leakage and data-integrity audit

1. The authors explicitly state that the primary train/test partitions come from the same five physical bearings (one physical bearing per class). Thus 99.21% is within-bearing/within-recording classification, not unseen-bearing generalization.
2. Five-fold CV is performed after window extraction at the window level; windows from the same physical bearing/recording can occur in different folds. Do not interpret 99.11% as independent-bearing CV.
3. LOSO is a speed holdout, not bearing/rig holdout. The Zenodo file listing exposes an exact duplicate publisher MD5 for `H_Trail_2_at_1300_rpm.xlsx` and `H_Trail_2_at_1500_rpm.xlsx` (9ed68998d8a65bebfdc71b0f6163fa0d). This is a potential cross-speed duplicate: if both files are consumed as listed, the 1300-RPM held-out fold may have exact duplicate healthy data in its 1500-RPM training pool. Confirm with the authors / inspect file bytes before relying on the 1300-RPM LOSO score. This is a source-published MD5 observation, not a locally recomputed SHA-256.
4. The source says two trials were conducted, but it identifies five physical bearings, one per class. Trial replication must not be confused with independent bearing specimens.
5. The paper's code is publicly linked on Zenodo, but its own code license was not visible in the retrieved record; do not mirror the code until checked.

## Delivery decision

- Added dataset D250 and paper P239 to the core CSV indexes.
- No raw files or code were copied. Dataset license is not stated, so redistribution is withheld.
- No local SHA-256 was generated; the duplicate check above is based solely on the Zenodo file-list MD5 metadata.
- This is a new same-day update folder; earlier 2026-12-09 batches were left untouched.

## Primary evidence

- Publisher paper and dates/results: https://www.nature.com/articles/s41598-026-83056-7
- Official Zenodo raw data record: https://zenodo.org/records/22109737
- Official Zenodo code record: https://zenodo.org/records/22845474
- CWRU official external dataset entry used by the paper: https://engineering.case.edu/bearingdatacenter/download-data-file
