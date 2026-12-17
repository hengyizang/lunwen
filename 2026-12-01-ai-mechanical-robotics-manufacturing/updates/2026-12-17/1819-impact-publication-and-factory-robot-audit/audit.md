# 2026-12-17 18:19 — IMPACT publication metadata and real-world manufacturing paper audit

## 1. Existing P216 / D230: IMPACT

This is a correction/addendum to the already indexed IMPACT entry, not a new paper or dataset identifier.

- Proceedings record: ACM Multimedia 2026, Dataset Track, pp. 17004–17011.
- DOI: 10.1145/3767308.3838649.
- Author/institution repository record: KITopen reports online since 2026-11-09, publication date 2026-11-10; the KIT repository's publisher-edition field reports 2026-12-16.
- Earlier preprint: arXiv:2604.10409 v1 first submitted 2026-04-12. Do not confuse this with proceedings publication.
- Dataset release: IMPACT v1.1, July 2026. This is older than the proceedings publication and must remain separately dated.
- Dataset: 112 trials, 13 participants, 39.5 video hours, five synchronized RGB-D views (one egocentric and four exocentric), four exocentric depth views, ego audio and eye tracking. The 39.5-hour quantity is video duration, not participant-hours multiplied by five views.
- v1.1 change: all 560 TAS-B annotation files revalidated; 117/560 RGB videos (20.9%) updated; dependent task assets regenerated.
- License: dataset assets/documentation CC BY-NC-SA 4.0; benchmark code Apache-2.0; third-party methods keep upstream licenses.
- Benchmark: temporal action segmentation, cross-view alignment/retrieval/classification, short/long-horizon forecasting, procedure-step and assembly-state recognition, procedural-phase and anomaly recognition. Baselines include LTContext, ASQuery, DiffAct, FACT, frozen I3D/VideoMAEv2/MViTv2, AVT, ScalAnt, Qwen3VL-8B, MS-TCN++, STORM-PSR, Gemini 3.1 Pro.
- Split protocol: S1 IID, S2 held-out subjects, S3 held-out grinder configuration, S4 exocentric-to-egocentric. All views/modalities from a trial remain in one partition; retrieval pools are test-only; forecasting examples are generated after trial split. This explicitly addresses cross-view and temporal leakage.
- Full data and versioned release assets are accessible via the author project/Hugging Face release. No raw data were downloaded in this run; no local hash or re-distributable mirror is claimed.

## 2. New candidate: learning-augmented robotic automation on an electric-motor production line

- Kim et al., “Learning-augmented robotic automation for real-world manufacturing,” Nature Communications.
- DOI: 10.1038/s41467-026-79488-4.
- First online publication: 2026-12-12 (received 2026-04-24, accepted 2026-10-21).
- Real factory deployment: deformable cable insertion and soldering; 5 h 10 min continuous operation; 108 motors; 99.4% product-level QC pass rate; under 20 minutes of real-world data per task.
- System: learned task controllers plus a neural 3D safety monitor integrated into conventional industrial automation. Apache-2.0 reusable software modules are reported by the paper; hardware-specific training data and model weights are not publicly released.
- Supplementary Data 1 is accessible and contains source data underlying Figure 5, including individual human/robot cycle-time measurements and participant-level blind preference-test results. This is a limited experimental-result table, not the training corpus or full production sensor stream.
- Article license: CC BY 4.0. The paper states training datasets and model weights are unavailable because they are specific to the dedicated hardware setup.
- Admission decision: retain as a high-priority candidate, but do not assign a main P/D identifier yet. The public supplementary table is not sufficient to reproduce the learned controller or independently validate product-level quality from raw process signals. No dataset mirror or hash was created.

## 3. New candidate: edge-deployable noise-robust bearing diagnosis

- Zhang et al., “An edge-deployable noise-robust bearing fault diagnosis framework for intelligent condition monitoring,” Engineering Research Express.
- DOI: 10.1088/2631-8695/aec7a2.
- Published 2026-12-04 (received 2026-09-13; revised 2026-11-16; accepted 2026-11-27).
- Model: FusADFaultClassifier, adaptive spectral module plus information-fusion module.
- Under -5 dB AWGN, reported mean accuracy 93.31% ± 0.28% on a ten-class in-house dataset and 91.06% ± 0.86% on CWRU. Compared on in-house data with CNN1D, ResNet1D, DRSN, FCTransformer1D and LiConvFormer1D.
- Jetson Orin NX TensorRT FP16 latency: 2.206 ± 0.021 ms clean; 2.566 ± 0.025 ms at -5 dB.
- CWRU raw data is publicly accessible from the official Case Western Reserve University Bearing Data Center. The in-house dataset is third-party-owned and cannot be publicly distributed; available only by reasonable request.
- Publisher states all rights reserved, including text/data mining and AI training/development. Article and data redistribution rights must not be conflated.
- Admission decision: candidate only. Public CWRU is a reproducible subset, but the private in-house dataset, absent public training code/split manifest, and reserved-rights status mean this run does not add a new main entry.

## 4. Work performed and limits

- No original raw data archive was downloaded, extracted, cleaned, mirrored, or hashed in this run.
- No new P/D number was allocated.
- No independent parallel subagents were actually launched.
- Sources were publisher, author project, institutional repository, and official dataset hosting pages; GitHub was not used as a research discovery source.
