# Audit notes — ME-AD

## Decision
Candidate only. It has a compelling real hardware run-to-failure dataset and a documented GPR anomaly-detection experiment, but the primary publisher's full numerical evaluation and the dataset DOI lineage are not yet reconciled.

## Verified facts
- Robot: Mitsubishi Electric RV-7FM-D1-S15, six degrees of freedom.
- Fault: lubricant removed from joint-3 gearbox, producing progressive wear.
- Approximately 17,000 pick-and-place cycles, seven operation groups, three motion families.
- Joint position, velocity, acceleration and torque channels at approximately 280 Hz.
- Zenodo v1 archive listed as 10.8 GB; CC BY-SA 4.0.
- Dataset deposit date: 2026-06-23.
- Paper DOI: 10.1016/j.rcim.2026.103453; reported first online 2026-10-30. Its 2027 issue assignment must not be mistaken for the first-public date.
- Method: semi-supervised GPR dynamics model and uncertainty-aware anomaly score.

## Evaluation caveats
The available abstract says extensive evaluations show cross-trajectory transfer to out-of-distribution motion profiles and execution speeds, but does not expose numeric AUROC/AUPRC, false-alarm rates, warning lead times, exact train/test groups or uncertainty calibration. Do not invent these metrics.

A full-cycle or chronological split is essential. A sample-level random split would leak adjacent time points from the same wear progression. Generalization claims must identify held-out motion profiles and speeds explicitly.

## Identifier discrepancy
MERL's official download page links DOI 10.5281/zenodo.20817530. The visible Zenodo record at record 20817531 declares DOI 10.5281/zenodo.20817531. These may represent related records or a stale link; do not silently normalize them.

## Redistribution
CC BY-SA 4.0 applies to the Zenodo dataset record inspected. No data payload or transformed derivative is included in this repository update. No SHA-256 was calculated.
