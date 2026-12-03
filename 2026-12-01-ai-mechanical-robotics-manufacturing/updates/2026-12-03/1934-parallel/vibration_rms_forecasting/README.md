# Candidate: rotating-machinery RMS forecasting benchmark

## Decision

Recommend as a missed AI × mechanical increment, with the old source datasets and the 2026 paper dated separately. The qualifying AI evidence is the peer-reviewed *Sensors* benchmark, not the older data descriptor alone.

## Identities and dates

- Paper: *Forecasting Univariate Root-Mean-Square Vibration Sequences: A Benchmark of Statistical, Deep Learning, and Foundation Models on Two Rotating-Machinery Datasets*.
- Paper DOI: `10.3390/s26165118`; publisher online date: **2026-08-12**. Volume/issue `26(16)` is not used as a surrogate publication date.
- DB1: Mendeley Data DOI `10.17632/ztmf3m7h5x.6`, version 6, published **2023-02-08**, CC BY 4.0. The complete release consists of `vibration.zip` (2.48 GB), `current,temp.zip` (1.44 GB), and `acoustic.zip` (45 MB).
- DB2: NASA Open Data `IMS Bearings`, identifier `https://data.nasa.gov/api/views/brfb-gzcv`; metadata issued/modified **2023-11-02**, portal record created 2025-03-31 and last updated 2025-05-29. The portal labels the resource `other-license-specified` while its catalog metadata points to the US government-works licence. Preserve this wording rather than silently converting it to CC0.

## Verifiable AI experiment

The paper compares 12 methods: mean, persistence, drift, Theta, ARIMA, NLinear, a two-layer LSTM, compact PatchTST, compact iTransformer, compact TimeMixer, `amazon/chronos-bolt-small`, and `google/timesfm-2.5-200m-transformers`.

- All methods receive 128 RMS steps and predict horizons 1, 8 and 32.
- Supervised models use seeds 7/42/123, validation-MSE checkpoint selection and training-only z-score scaling.
- Point estimates use identical forecast origins. Confidence intervals use 1,000 circular moving-block bootstrap resamples over ordered origins.
- DB1 primary source is one `0Nm_Normal` vibration recording: 23,999 RMS steps at 0.05 s spacing. Train/validation/test point boundaries are 16,799/3,600/3,600; common test origins are 3,569.
- DB1 also tests Normal-fitted methods on 14 separately recorded 0 Nm fault conditions. This is conditioned forecasting across already observed fault regimes, **not** fault-onset prediction.
- DB2 uses `2nd_test`, Bearing 1: 984 one-second snapshots spaced 600 s apart. The 688/148/148 chronological point split yields 117 common test origins.

Selected published results are in `paper_results.csv`. DB1's observed leaders are LSTM (H=1, MAE 0.0202 g), TimeMixer (H=8, 0.0283 g), and iTransformer (H=32, 0.0290 g), but their temporal intervals overlap. On DB2, persistence wins H=1/H=8 (0.00788/0.01491 dataset acceleration units) and drift wins H=32 (0.02948); several statistical and zero-shot intervals overlap those leaders.

## Split and leakage audit

The workflow is substantially stronger than random overlapping-window splitting: target intervals are chronologically disjoint, scaling is fitted on training points only, and windows are created after point boundaries. Validation/test contexts may use observed pre-boundary history, which is valid for rolling forecasting; targets never cross a boundary.

Important residual dependence and scope limits:

1. Multi-step rolling forecasts reuse target timestamps across different origins. Block bootstrap addresses interval estimation but does not make origins independent.
2. DB1 primary evidence is one healthy recording from one rig. The 14 fault files are separately recorded regimes and do not form a normal-to-failure trajectory.
3. DB2 is one run and one bearing channel. The source has an end-state outer-race failure label but no independently published onset timestamp.
4. The task forecasts a derived RMS signal. It does not evaluate classification, alarm thresholds, warning lead time, RUL, maintenance action or safety benefit.
5. Foundation models have external pretraining unavailable to target-trained models; this is not a controlled architecture-only comparison.
6. DB2's physical acceleration unit is unspecified by the authoritative source, so its MAE must remain in “dataset acceleration unit”.

## Raw-data coverage and redistribution

No multi-gigabyte raw archive is mirrored in this compact candidate. Official entrances, exact evaluated subsets, archive-level sizes, dates and licence wording are retained in `SOURCES.md` and `dataset_records.csv`. This avoids presenting a compressed fragment as a usable raw sample. `audit_splits.py` independently checks all published point/window counts and physical horizons; `derived/audit_summary.json` is its deterministic output.

## Reproduce the local audit

```bash
python audit_splits.py
sha256sum -c SHA256SUMS
```
