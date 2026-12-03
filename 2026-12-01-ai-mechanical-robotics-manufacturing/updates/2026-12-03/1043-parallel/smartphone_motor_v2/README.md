# Smartphone induction-motor vibration dataset v2 — independent leakage audit

## Inclusion decision

**Strong AI × mechatronics candidate.** The official Mendeley v2 release contains raw smartphone accelerometer recordings for six health classes, three motor-drive frequencies and two load states. The paired Data in Brief article performs actual RF, KNN and SVM classification, reporting RF accuracy/F1 of 98.08% on a stratified 60/20/20 window split. This package independently downloads and verifies all 36 CSV recordings, rebuilds the paper's 32,328 overlapping windows, and compares the random split with operating-condition and speed holdouts.

## Identity, dates, scale and licence

- Dataset: *A smartphone-based vibration dataset for induction motor fault diagnosis under different speed and load conditions*.
- Mendeley DOI/version: `10.17632/rs4vz8n3t5.2`, v2, published 2026-06-30. v1 was published 2026-01-02. The article used/referenced v1; the current data record is v2, so those dates must not be merged.
- Paper: Data in Brief, DOI `10.1016/j.dib.2026.112916`, online 2026-06-01; volume 67 is a later issue assignment.
- Official release: 72 files, 319,189,044 bytes, comprising 36 paired CSV/MAT recordings. This audit downloaded all 36 CSV files (186,480,510 bytes), and every local SHA-256 matched the official API value.
- Raw observations: every CSV has 89,999 rows × 6 acceleration channels, totaling 3,239,964 rows. At 100 Hz this is approximately 15 minutes per recording.
- Conditions: six labels (`H`, `B1`, `B2`, `B3`, `R`, `V`) × three drive frequencies (30/40/50 Hz) × loaded/unloaded. There is only one continuous recording per class × speed × load cell.
- Data licence: CC BY 4.0. The representative raw subset retains attribution and is redistributed under that licence.

## Author experiment and split risk

The paper segments each recording into 2-second windows with 50% overlap, obtaining exactly 32,328 windows, then makes a stratified 60/20/20 split at window level. It reports RF/KNN/SVM accuracy of 98.08/97.49/93.70%. Because adjacent windows share 100 of 200 raw samples and windows from every source recording occur in every split, this is not an independent-recording or unseen-condition test.

Our fixed implementation uses the six stated time-domain statistics (RMS, standard deviation, peak-to-peak, kurtosis, skewness and crest factor) on each of the six channels and a 100-tree RF (`random_state=42`). It is an independent baseline, not a claim of exact reproduction of unspecified author preprocessing/hyperparameters.

| Protocol | Test unit | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| Random stratified 60/20/20 | 6,466 overlapping windows | 1.0000 | 1.0000 |
| Leave unloaded 30/40/50-Hz condition out | 3 × 5,388 windows | 0.582–0.691 | 0.502–0.642 |
| Leave loaded 30/40/50-Hz condition out | 3 × 5,388 windows | 0.413–0.649 | 0.376–0.619 |
| Leave entire speed out | 3 × 10,776 windows | 0.277–0.503 | **0.209–0.402** |
| Within-recording time order, middle 20% gap | 6,444 windows | 0.9718 | 0.9716 |

In the random test set, 5,476/6,466 windows (84.69%) have an immediately adjacent, 50%-overlapping window in training. The high within-recording temporal result still uses the same 36 recording sessions and therefore does not establish generalization to a new motor, remounting, phone, fault instance, or recording day. The leave-speed collapse is the more important result for operating-condition transfer.

## Files

- `official_api_snapshot.json`: official metadata, version dates, licence and 72-file inventory.
- `downloaded_csv_manifest.csv`: all 36 CSV names, sizes, source URLs, row counts and verified SHA-256.
- `audit_full.py`: complete fixed download, feature extraction, split and RF audit.
- `audit.json`: scale and overlap-leakage summary.
- `rf_protocol_results.csv`, `rf_predictions.csv.gz`: all independent evaluation results and predictions.
- `window_manifest.csv.gz`: source file, label, speed, load and raw start row for every window.
- `representative_raw_6classes_30Hz_unloaded.csv.gz`: first 1,000 unmodified rows from each class at 30 Hz/unloaded (6,000 rows), with source filename and source row added.
- `sources.csv`, `ATTRIBUTION.md`, `SHA256SUMS`: provenance, reuse terms and hashes.

## Primary sources

- [Official Mendeley v2 dataset](https://data.mendeley.com/datasets/rs4vz8n3t5/2)
- [Publisher full text / DOI](https://doi.org/10.1016/j.dib.2026.112916)
- [PubMed Central full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13265655/)

