# P267 / D478 — KUKA motor-current payload estimation

Audit date: 2026-12-24 (Asia/Shanghai)

## Qualification

**P267**: Bátrla et al., “Sensorless Payload Estimation in an Industrial Robot Using Internal Motor-Current Signals”, *Sensors* 26(15), 4867. First published 2026-08-02. DOI: [10.3390/s26154867](https://doi.org/10.3390/s26154867). The article is CC BY 4.0.

**D478**: “Motor-Current Dataset for Cycle-Level Payload Estimation on Two KUKA KR3 Robots”, Zenodo v1, published 2026-07-20, DOI [10.5281/zenodo.21456277](https://doi.org/10.5281/zenodo.21456277), CC BY 4.0. Official landing page lists one 25.9 MB ZIP, MD5 `efe9394bf2579f380832eed6d501c614`.

The paper's Data Availability section points to Zenodo DOI **10.5281/zenodo.21456276**, while the live official Zenodo dataset record and its DOI badge resolve to **10.5281/zenodo.21456277**. Use the live record 21456277 as the accessible dataset identifier; retain 21456276 as the paper's inconsistent citation, not as a verified alias.

## Physical experiment and data

Two nominally identical KUKA KR3 R540 six-axis robots, each with KRC4 Compact / KSS 8.5.8, were measured using controller-native KUKA Trace. Six actual motor-current channels were recorded synchronously. Payloads span approximately 0.43–2.61 kg, with 16 individually weighed payload configurations per robot. Each measurement dataset contains five repetitions of an A2 movement between -75° and -120° and back, at 15% maximum speed. The paper states a 12 ms sampling period (~83.3 Hz).

The paper's Table 2 reports eight measurement datasets: R1 D1–D4 total 342,721 samples; R2 D5–D8 total 342,679; combined total **685,400 samples**. Each dataset has approximately 85,000 samples and each payload measurement approximately 5,300 samples. An independent third-party structural audit reports 128 CSV files plus README and independently counted 685,400 rows; this file-count detail is secondary evidence, not a count reproduced in this audit. The official Zenodo ZIP's MD5 is the publisher-provided integrity value; it is not a SHA-256.

## AI experiment

The task is continuous cycle-level payload mass regression from six-axis motor currents. The pipeline extracts per-axis mean, minimum, maximum, median, standard deviation and signal energy, standardizes using training-set statistics, and trains a two-hidden-layer ReLU MLP. The paper initially compares MLP, SVM, Random Forest and LSTM; MLP is selected.

Key reported results:
- Same-robot held-out dataset: best MLP test MAE 6.75 g (MSE 68.28 g²).
- Mixed-robot training, held-out D4 and D8: MAE 5.37 g; 96.88% within ±15 g.
- Direct R1→R2 transfer, no fine-tuning: MAE 80.54 g; only 14.60% within ±15 g.

The authors use Leave-Dataset-Out rather than random sample-level splitting because each trace is temporally correlated. Scaling is fitted on training data. This is a useful leakage-aware protocol at recording/dataset level, but only two physical robot units and one repeatable single-axis motion pattern were tested. It is not evidence of broad cross-model, cross-trajectory or factory-to-factory generalization. Mixed-source performance is not a fully unseen-unit test because both robots are represented in training.

## Data integrity and unresolved timing

The official Zenodo page confirms v1, date, ZIP size, MD5 and CC BY 4.0. A separate independent audit reports that the archive MD5 matches the Zenodo value and that the eight row totals match Table 2. That audit also reports a timestamp-step conflict: its parsed timestamp differences are 4 units while the paper states 12 ms. The raw file has not been downloaded and re-parsed in this run; therefore this is recorded as an **unresolved third-party finding**, not as an independently reproduced defect. Do not infer a revised sample rate until the authors clarify the timestamp unit/encoding and the discrepancy.

The attempted archive download in this run failed. No files were extracted, cleaned, mirrored or hashed locally. No SHA-256 is claimed. The dataset is small enough for a future permitted reproducibility pass, but the current record already supplies a valid official MD5.

## Reproducibility checklist

- Download the exact Zenodo v1 archive and verify its published MD5.
- Preserve source files and record a locally computed SHA-256 before transformation.
- Reconcile all 128 CSV file names (as reported by the independent audit), dataset IDs D1–D8, payload labels and row totals against Table 2.
- Inspect raw timestamp values and resolve the 4-vs-12 ms issue with authors before frequency-domain use.
- Reimplement six per-axis statistics, train-only standardization, two-layer ReLU MLP and Leave-Dataset-Out splits.
- Report per-robot, per-dataset and cross-robot results separately; never randomly split correlated rows from the same recording.

## Decision

Qualifies for the main research/data inventory because it has a concrete two-robot physical experiment, actual ML model comparisons, a public versioned raw dataset, explicit CC BY 4.0 data rights and a documented dataset-level evaluation protocol. Main limitation: narrow motion coverage and only two robot units. No raw data are redistributed in this PR.
