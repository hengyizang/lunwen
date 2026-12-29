# IMPACT industrial assembly benchmark — 2026-12-29 13:19

This batch audits IMPACT v1.1, a five-view RGB-D real industrial assembly/disassembly dataset and benchmark. The paper first appeared on arXiv 2026-04-12 (arXiv:2604.10409); ACM DOI 10.1145/3767308.3838649, KIT says online 2026-11-09 / published 2026-11-10, with publisher version recorded 2026-12-16. Dataset v1.1 was released July 2026, so paper and data dates are distinct.

Dataset: 112 trials, 13 participants, 39.5 hours total multi-view footage, one ego + four exo RGB-D views; two angle-grinder configurations. Public data card reports 201 GB full release, 2.8 GiB sample, and 8.49 MB annotations archive. Data license CC BY-NC-SA 4.0; code Apache-2.0. Baselines span temporal segmentation, cross-view retrieval/alignment, action forecasting, assembly state and anomaly/recovery reasoning. Trial-level splits S1 IID, S2 cross-subject, S3 cross-configuration, S4 exo→ego co-assign all modalities to avoid cross-view leakage.

See [audit.md](audit.md) for exact experiments, split coverage, metrics, version changes, licensing and data-handling status; [sources.md](sources.md) for primary sources.
