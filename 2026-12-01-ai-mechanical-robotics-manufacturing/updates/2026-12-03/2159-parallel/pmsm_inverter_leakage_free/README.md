# Candidate: leakage-free PMSM drive fault diagnosis

## Why it qualifies

- New peer-reviewed AI experiment: *Leakage-Free Evaluation of Machine Learning and Deep Learning Models for Fault Diagnosis of Inverter-Driven PMSM Drives*, published 2026-11-23, DOI `10.3390/electronics15235458`.
- Older public experimental data: Zenodo record `10.5281/zenodo.14482932`, publication date 2024-10-22, fixed record created 2024-12-14 and metadata updated 2025-01-23.
- The paper evaluates 18 analytical classifiers, 19 deep architectures, and two ensembles under blocked nested 5-fold evaluation with guard bands and chronological inner validation.
- Reported main results: CatBoost accuracy `98.99 ± 2.01%`, MCC `0.9862`; five-Transformer ensemble accuracy `98.78 ± 2.13%`, MCC `0.9833`.

## Data audit

- Zenodo license: CC BY 4.0.
- Official archive: `PMSM-inverter-fault-diagnosis-3.0.zip`, 1,058,798 bytes.
- Official MD5: `828b25aa7fc9247614634d501956a16b`.
- Locally computed SHA-256: `88d8940ef9606fbb2aaec888e5b08596fe618600e83879fbaf7dfe8763cd6e83`.
- ZIP CRC test passes; 25 file members; 5,684,647 uncompressed bytes.
- Processed table: 10,892 rows, 26 columns, nine classes. Raw release has exactly one recording per class.
- Public metadata is internally inconsistent: metadata `version=2.0`, while both the record description and filename identify version 3.0. Preserve all three values rather than silently choosing one.

## Evaluation boundary / leakage risk

- Random splitting of overlapping windows raises the mean analytical-model accuracy from 94.95% to 99.49%.
- The blocked protocol removes overlap leakage but cannot remove the session confound: each label is one recording, so fault, wall-clock session, acquisition order and thermal history coincide.
- Temperature-only inputs reach 99.24%; electrical-only inputs reach at most 77.32%; a synthetic 1 °C thermistor offset lowers CatBoost to 47.41%.
- The experiment therefore demonstrates discrimination within nine recordings, not transfer to unseen sessions, devices, speeds or ambient temperatures.
- Deep-model reproducibility is partial: seed variability was measured for four architectures; the other fifteen use one seed. No analysis code for the 2026 paper is linked in the data-availability statement; the archive code covers acquisition/conversion.

## Primary evidence

- Publisher article: https://doi.org/10.3390/electronics15235458
- Official data release: https://doi.org/10.5281/zenodo.14482932
- Official raw/processed archive and metadata: `PMSM-inverter-fault-diagnosis-3.0.zip`, `zenodo_14482932.json`
- Independent repeatable audit: `audit_pmsm.py`
