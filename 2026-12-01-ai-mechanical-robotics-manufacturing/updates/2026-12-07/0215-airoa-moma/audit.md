# AIRoA MoMa 5k audit

## Independent source cross-check
1. **AIRoA association announcement**: public release dated 2026-07-31, announcement published 2026-08-03; dataset, checkpoint and code links.
2. **METI/GENIAC government outcome page**: confirms 1,184,259 successful episodes, approximately 5,025 hours, two cameras at 10 fps, wrench history and servo telemetry; access requires agreement to terms and questionnaire.
3. **arXiv:2611.40310v1**: first submission 2026-11-30; describes raw pool, internal CPT collection, public 5k artifact, converter, and physical fine-tuning experiment.
4. **Official Hugging Face card**: observed README commit 2681f22; LeRobot v3.0 card, 4.0 TiB, 13,318 files, terms and gated fields.

## Reconciliation
- Raw collection pool: 80,809 hours, 2,474,213 SHT executions, 18,580,436 PA segments; eight sites / 56 robots.
- Internal CPT collection: 15,952 hours, 4,046,550 PA episodes; five sites / 44 robots; this is the training data for the paper's continual pretraining.
- Public AIRoA MoMa 5k: 5,025 hours, 1,184,259 PA episodes, 425,518 SHT executions; same five sites / 44 robots, stricter success-only filtering and includes recordings after the training collection freeze.
- Do not conflate 80k raw pool, 15,952h internal training data and 5,025h public dataset.

## License gate
Official terms: research/development use only; no commercial sale; no redistribution of source dataset, derived dataset or copies; derivative model use restricted to own research and no redistribution. Dataset rights remain with AIRoA. No file extraction or redistribution was performed.

## Admission status
Admitted as a dataset record because the official original data is accessible through a formal application/gated release and the paper reports actual AI training plus real-robot evaluation. Marked as **research-only, gated, non-redistributable, success-only, train-only**. No fabricated DOI for the dataset; paper identifier is arXiv:2611.40310v1.
