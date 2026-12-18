# P297 addendum — reproducibility-artifact DOI reconciliation

Audit date: 2026-12-17 (Asia/Shanghai)

## New finding

The publisher article's Data Availability Statement names Zenodo DOI **10.5281/zenodo.25087267** for software, trained models, derived data and supplementary numerical outputs. A targeted search of the exact DOI and the Zenodo landing route did not return a verifiable public record in this audit. This is **unresolved**, not proof that the DOI is invalid or that the record does not exist.

A separate, directly indexed Zenodo record is verifiable:

- **10.5281/zenodo.24396872**, version **v2**, published **2026-11-20**.
- Title: *Reproducible Python Code and Experimental Results for AI-Based Bearing Fault Classification Using Vibration Sensor Data: Effects of Signal Representations and Decision Thresholds*.
- The record describes complete Python source and dependencies, figures, tables, source-fold results, record-level predictions, Ottawa scores, calibration/threshold outputs, group-bootstrap results, raw-data checksums, environment information and independent metric verification.
- It explicitly says the original vibration recordings are **not** redistributed; they remain at the original Mendeley sources.
- Record licence: **CC BY 4.0**.
- The page identifies MCC5–THU DOI 10.17632/6s3dggj9mw.1 and UOEMD-VAFCVS DOI 10.17632/msxs4vj48g.2 as underlying data.

This is a software/results reproduction archive, not a new physical raw-data dataset. Do not create a new D-number or mirror the upstream recordings.

## Relation to existing D189

D189 points to Zenodo **10.5281/zenodo.24503848** (v3 chain). The newly verified 24396872 record is a distinct DOI. No byte-level or file-manifest comparison between 24396872, 24503848 and the publisher-cited 25087267 was possible in this run. They must not be described as aliases, mirrors, or successive versions without comparing metadata and files.

## Required correction to interpretation

P297's publisher Data Availability DOI remains 25087267 as printed by the article. Add 24396872 as an independently discoverable related reproducibility record, not as a silent replacement. Before claiming full reproducibility, download and inspect the public v2 archive, verify its files against the paper's Methods S1–S4 and Tables S1–S17, and compare it with D189. No file was downloaded in this audit; no local SHA-256 is claimed.

## Sources

- Publisher article and Data Availability Statement: https://www.mdpi.com/1424-8220/26/24/7947
- Publisher supplement: https://www.mdpi.com/article/10.3390/s26247947/s1
- Verifiable Zenodo v2 reproduction archive: https://zenodo.org/records/24396872
- Earlier related D189 artifact: https://zenodo.org/records/24503848
- MCC5–THU V1: https://data.mendeley.com/datasets/6s3dggj9mw/1
- UOEMD-VAFCVS V2: https://data.mendeley.com/datasets/msxs4vj48g/2

GitHub was used only for deduplication and delivery. No repository content was used as scientific evidence.
