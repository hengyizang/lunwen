# PMSM current-sampling fault windows: independent audit

## Scope and source

This package audits version 1 of *Dataset for integer-cycle aligned windowing and int8 fault diagnosis of a PMSM current-sampling channel*, published by Meng Luo, Di Zhao and Xiangyun Jiang on 4 November 2026. The Mendeley record is <https://doi.org/10.17632/5m88w2447t.1>. The official release is CC BY 4.0.

The official ZIP is 100,341 bytes. Its SHA-256 is `73e68cc119109a68557b969a6ded390ba01eb15f0519c876c1ffa691d4b688f6`, exactly matching the Mendeley public API. The four member hashes supplied by the authors also match. The archive contains 13,500 aligned-window feature rows, 10,800 fixed-256-window feature rows, a 54-condition manifest, README and checksum list.

## Reproduction and stricter splits

The original code is absent from the ZIP, so `audit.py` independently implements the stated two-hidden-layer MLP with training-only standardisation, 32 and 16 hidden units, 400 maximum epochs, no early stopping and seed 42. Condition IDs are reconstructed from the 54 manifest rows and the documented contiguous block sizes.

| Data | Evaluation unit | Pooled macro-F1 |
|---|---|---:|
| 2-cycle aligned, 13,500 rows | Leave one of 54 acquisition conditions out | 0.999111 |
| 2-cycle aligned | Leave one of six speed–current operating points out | 0.999111 |
| 2-cycle aligned | Leave one target speed out | 0.999037 |
| 2-cycle aligned | Leave one current command out | 0.409142 |
| Fixed 256 samples, 10,800 rows | Leave one of 54 acquisition conditions out | 0.980252 |
| Fixed 256 samples | Leave one current command out | 0.335910 |

The independent aligned-window leave-one-condition result reproduces the Mendeley page's 0.9991. That protocol holds out one class–speed–current acquisition at a time while retaining the same class under the other five operating points. Generalisation across current command is substantially weaker. This is a meaningful limitation of the headline result.

## Identity and leakage audit

The aligned table has 13,500 rows but only 4,994 unique ten-feature vectors. There are 8,506 repeated feature rows after the first occurrence, 4,979 fully repeated rows and 1,318 adjacent identical-feature pairs. All exact feature repeats are confined to the same acquisition condition. No test vector in a leave-one-condition fold occurs exactly in another condition's training data, so the headline result is not explained by literal cross-fold duplication. The effective experimental units remain only 54 sequential acquisitions from one unloaded motor, and adjacent windows are correlated.

Faults were injected only into diagnostic copies of the currents. The controller and observer used unmodified currents. Each condition was restarted once and contributed consecutive post-settling windows, so window rows are not independent motor trials.

## Int8 and raw-data coverage

The archive contains integer-valued feature CSVs but contains no raw current samples, training script, trained MLP, quantised model, int8 tensor, firmware, inference trace, latency result, flash-size report or quantisation comparison. The title's `int8 fault diagnosis` claim therefore cannot be verified from the deposited files. The Mendeley description explicitly says raw samples were never stored. The release is valuable as a feature-window benchmark, but it does not satisfy a requirement for accessible raw waveforms or independently verifiable int8 deployment.

## Files

- `raw/PMSM_current_sampling_fault_dataset_v1.zip`: byte-identical official release.
- `audit.py`: hash, schema, manifest, duplicate and grouped-evaluation audit.
- `audit_summary.csv`: structural and identity summary.
- `model_results.csv`: per-fold and pooled results.
- `predictions.csv.gz`: all out-of-fold predictions for the eight protocol/data combinations.
- `sources.csv`: primary source and API provenance.

The independent experiment used Python 3.12, pandas 2.2.3 and scikit-learn 1.8.0.

