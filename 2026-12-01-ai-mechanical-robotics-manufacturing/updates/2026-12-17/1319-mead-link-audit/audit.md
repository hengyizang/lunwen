# ME-AD official-link discrepancy audit — 2026-12-17

## Finding
The ME-AD dataset is already registered as D58 and its paper as P56. No duplicate P/D record is created.

The MERL project download page currently points to DOI `10.5281/zenodo.20817530`, while the canonical Zenodo record that resolves and displays the dataset is record **20817531**, DOI `10.5281/zenodo.20817531`. The Zenodo record identifies v1, published 2026-06-23, CC BY-SA 4.0, approximately 17,000 pick-and-place cycles, about 10 GB uncompressed / 10.8 GB ZIP, six joint positions, velocities, accelerations and torques at approximately 280 Hz, with raw CSV, cleaned PKL, filtered signals and seven benchmark task splits.

The mismatch is also repeated in the newly surfaced third-party Robot Joint Early-Warning Benchmark attribution, which cites 20817530 while describing ME-AD-derived features. Do not treat 20817530 as the canonical ME-AD record unless MERL corrects its page or confirms a separate intended record.

## Research evidence
The Elsevier article DOI is 10.1016/j.rcim.2026.103453. ScienceDirect gives the issue date as April 2027, but the ePub/online-first date is 2026-10-30; use the latter as first online publication. It proposes GPR-based manipulator inverse-dynamics modeling and uncertainty-aware UACE/aUACE anomaly scoring, evaluated against MVT-Flow and other baselines on ME-AD and Voraus-AD, including cross-trajectory and cross-speed tests.

ME-AD is one continuous run-to-failure from one Mitsubishi RV-7FM-D1-S15 6-DoF robot, with lubricant removed from joint 3 harmonic drive. Approximately 17,000 cycles are repeated observations, not independent failure runs. The benchmark's seven operation tasks and cross-motion tests do not establish cross-robot or independent-run generalization. Random cycle-level splitting would leak strong temporal dependence.

## Third-party derived benchmark surfaced
A separate Robot Joint Early-Warning Benchmark is discoverable at Zenodo DOI 10.5281/zenodo.25072537 and its Hugging Face card. It publishes 15,938 ME-AD-derived cycle feature rows and 1,924 Sheffield robot recordings, plus detector result tables. The HF card describes per-file licenses: ME-AD-derived features follow CC BY-SA 4.0; Sheffield-derived features follow CC BY 4.0; benchmark result tables CC BY 4.0. It reports six ME-AD detectors and alarm-time/false-alarm/AUROC metrics. This is a derived feature/benchmark release, not a new independent raw ME-AD acquisition; it should not replace D58 or be counted as 17,882 raw ME-AD cycles. The Zenodo release date and immutable version were not independently verified in this run, so it is not added as a new D entry.

## Scope and limitations
No raw files were downloaded, transformed, mirrored or hashed in this run. The dataset's own v1 release metadata and license were verified from Zenodo; no new dataset version was found. This update corrects provenance/link resolution only.
