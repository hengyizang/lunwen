# FactoryNet v4 / arXiv v5 release and coverage audit

Audit date: 2026-12-21 (Asia/Shanghai)
Existing dataset identifier: D143. This is a substantive version/coverage addendum, not a new dataset registration.

## Primary-source chronology
- Paper: Petersen et al., *FactoryNet: A Large-Scale Dataset toward Industrial Time-Series Foundation Models*, arXiv:2605.09081. v1 was first submitted 2026-05-09; v5 is dated 2026-10-08. The v5 HTML is the evidence for the current paper claims; the October date is a revision date, not the first-public date.
- Dataset: the official Hugging Face repository's commit history records the v4 data-card commit `3bea3cf` on 2026-10-08 21:23 (platform time), titled “Dataset card for FactoryNet v4: 56,591 episodes, 7 embodiments, per-subset licenses”. Data upload commits immediately precede it. This is a dataset release/update event, distinct from the paper's v1 first-public date.
- Current HF viewer shows 40.6M Parquet rows and the repository tree is approximately 25.6 GB. The paper v5 datasheet reports 56,591 episodes and 113M logged time steps. Do not conflate viewer rows with time steps or episodes; the public viewer snapshot does not demonstrate that all 113M paper time steps are present in its displayed Parquet view.

## Paper-level composition (v5)
- 56,591 episodes: 8,863 real laboratory UR3; 1,799 real laboratory KUKA KR10; 4,185 adapted open-source episodes (voraus-AD 2,122; AURSAD 2,045; UMich CNC 18); 41,744 Isaac Sim synthetic episodes.
- 113M logged time steps in the paper datasheet. A further 1,553 real counterfactual episodes are stated as additional, not silently added to the 56,591 total.
- 7 embodiments: UR3/UR3e, UR5, UR10, UR30, KUKA KR10, Yu-Cobot, and UMich CNC. The paper's five-arm synthetic campaign is 41,744 accepted episodes from 50,000 generated; accepted faults are biased toward cases with measurable physical traces.
- 27 laboratory anomaly types across Pick & Place, Screwdriving and Peg-in-Hole. The laboratory collection window is 2026-03-01 to 2026-04-20.

## Reproducible AI experiments
1. On voraus-AD's official protocol (948 healthy training episodes; 1,174 labelled test episodes), an MLP predicts six motor-effort channels from 18 setpoint channels. It reaches mean AUROC 83.2%; this is below the quoted strongest MVT-Flow baseline 93.6%, so the paper does not claim SOTA.
2. Five-seed role ablation under the same official split reports 94.8 ± 0.3 mean AUROC for 18 setpoint inputs predicting six torque-sensor feedback channels. This is a different target from the 18-to-6 Setpoint→Effort baseline (82.8 ± 0.6); preserve that distinction.
3. Transfer experiments use MiniRocket + ridge classifier for phase identification and binary fault detection. Simulation-trained phase models recover 76% of the UR3 and 67% of the KR10 real-data ceiling on the specified sessions. Uncalibrated sim-to-real fault detection is near chance; one calibrated UR3 payload-fault case reaches AUROC 0.91–0.98 in motor current, versus 0.61 uncalibrated. This is a single-fault/single-robot case study, not broad transfer.
4. Paper v5 reports single-session real test sets because recording program/day/speed are confounded with fault labels. Only two of four KR10 fault types are free of a speed confound; test sets are small. UR5/UR10/UR30 are simulation-only in this evidence.

## Data access and licence
- Official data: https://huggingface.co/datasets/Forgis/FactoryNet
- Exact HF data-card commit observed: `3bea3cf`; v4 file uploads are the immediately preceding commits in the same 2026-10-08 history. Current main is mutable; use a pinned commit for replication.
- Paper v5 says novel laboratory and synthetic data are MIT. Adapted subsets retain source licences: voraus-AD CC BY-NC-SA 4.0; AURSAD CC BY 4.0; UMich CNC follows source terms. The HF card also marks licensing per subset. No blanket MIT claim is valid for the complete corpus.
- The paper says raw recordings are available on request; distributed form is S-E-F-C Parquet plus metadata and loaders. The repository currently exposes a single train viewer split; a user must not infer a benchmark train/test split from that viewer.
- Official code/adapters and verification artifacts: https://github.com/Forgis-Labs/FactoryNet

## Leakage and reproducibility cautions
- For voraus-AD, follow the official healthy-only training / labelled test protocol; do not random-split adjacent time steps or windows.
- For real-to-real transfer, the paper uses complete recording sessions as test sets. Session, program, day and speed confounding remains and is explicitly acknowledged.
- For synthetic-to-real, the simulation's motor current/effort physics and timing are imperfect; the calibrated payload example is not a general sim-to-real guarantee.
- The paper's 113M time-step count, HF's 40.6M viewer rows, and 56,591 episode count are different units and currently not reconciled by a public manifest in the inspected pages.
- Reproducibility support includes public adapters, simulation configs and a verification script for stored results; exact end-to-end training environment and a complete immutable episode-level split manifest were not established in this audit.

## Disposition
Keep existing D143. Add this as a dated release/coverage correction only. No raw files were downloaded, extracted, cleaned, mirrored or hashed in this run; no SHA-256 is claimed.