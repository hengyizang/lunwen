# ME-AD — progressive industrial robot joint degradation

Status: candidate audit; no P/D identifier assigned.

## Primary sources
- Giacomuzzo et al., *Anomaly detection in industrial robotics: A novel dataset and benchmark method*, Robotics and Computer-Integrated Manufacturing. First-online date reported as 2026-10-30; DOI: https://doi.org/10.1016/j.rcim.2026.103453. The 2027 issue date is not the first-publication date.
- Official MERL dataset page: https://shadow.merl.com/research/downloads/ME-AD
- Zenodo record shown by search: https://zenodo.org/records/20817531 (v1; DOI 10.5281/zenodo.20817531)
- MERL page links a different record: https://doi.org/10.5281/zenodo.20817530. Resolve this DOI discrepancy before treating either identifier as canonical.

## Dataset
A Mitsubishi Electric RV-7FM-D1-S15 6-DoF manipulator performs cyclic pick-and-place while joint 3 progressively degrades after gearbox lubricant removal. Zenodo v1 lists about 17,000 cycles, seven operation groups, three motion families, approximately 280 Hz joint telemetry, six positions, six velocities, six accelerations and six torques per sample. Raw CSV, cleaned Pandas dataframes and preconfigured anomaly-detection splits are provided. Archive: approximately 10.8 GB.

Dataset licence stated on Zenodo: CC BY-SA 4.0. This is a dataset licence, not the paper licence. No files were downloaded or mirrored in this batch.

## AI experiment
The associated benchmark paper proposes semi-supervised Gaussian Process Regression (GPR) modelling of robot dynamics with an uncertainty-aware anomaly score. The publisher-independent abstract record reports transfer to unseen motion conditions and execution speeds. The exact numerical tables, threshold protocol, split definitions and code commit were not independently accessible in this run; consequently this remains a candidate rather than a fully qualified main-list entry.

## Reproducibility and leakage audit
- The meaningful independent unit is a complete cycle/trajectory or time-ordered degradation segment, not individual high-rate samples.
- Randomly splitting adjacent samples/cycles can leak the same degradation progression and motion profile across train/test.
- Preserve the chronological run-to-failure order for early-warning and RUL experiments.
- Evaluate leave-one-motion-family/task-out and speed-held-out transfer separately.
- The preconfigured task splits should be compared against the paper's exact protocol; do not assume they are identical.
- Report alarm lead time, false alarms per healthy cycle/hour, event-level recall and calibration, not only AUROC.
- Joint 3 is the intentionally degraded actuator; other joints are not independent fault replicates.

## Open issues
1. MERL page points to Zenodo DOI 10.5281/zenodo.20817530 while the inspected Zenodo v1 record is 10.5281/zenodo.20817531.
2. Exact GPR metrics and complete benchmark tables need publisher/full-text verification.
3. Confirm whether the benchmark paper's final online record has a supplementary code archive and whether it matches Zenodo v1.
4. No local checksum is claimed because no archive was downloaded.
