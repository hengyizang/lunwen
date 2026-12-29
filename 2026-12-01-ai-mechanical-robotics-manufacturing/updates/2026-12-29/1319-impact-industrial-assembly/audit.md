# IMPACT industrial assembly benchmark audit

**Audit batch:** 2026-12-29 13:19 Asia/Shanghai  
**Status:** candidate main-list entry; no permanent P/D identifier assigned pending parallel index reconciliation.  
**Scope:** AI × intelligent manufacturing / human-robot collaborative assembly.

## Scholarly record and dates
- Di Wen et al., *IMPACT: A Dataset for Multi-Granularity Human Procedural Action Understanding in Industrial Assembly*.
- arXiv:2604.10409 v1 first submitted 2026-04-12.
- ACM Multimedia 2026 Dataset Track, DOI **10.1145/3767308.3838649**; KIT institutional record says online since 2026-11-09, published 2026-11-10; KIT records the publisher version as published 2026-12-16. These are distinct metadata events, not new dataset collection dates.
- Author/institution landing page: https://diwen.ai/IMPACT/
- KIT institutional record: https://publikationen.bibliothek.kit.edu/en/1000200691
- arXiv full text: https://arxiv.org/abs/2604.10409

## Dataset release and scope
- Public release **IMPACT v1.1**, July 2026. This is the data version, separate from the paper dates above.
- 112 complete trials from 13 participants, 39.5 hours of total multi-view video footage; one egocentric + four exocentric views. The paper distinguishes unique duration (8.0h) from total footage (39.5h).
- Real assembly/disassembly of two physical commercial angle-grinder configurations, involving 12 components and four tool types; partial-order prerequisite graph permits multiple valid execution paths.
- Sensors: four Intel RealSense D455 exocentric RGB-D streams (RGB 1280×800, depth 1280×720, 30 fps); one Tobii Pro Glasses 3 egocentric stream (1920×1080, 25 fps), plus egocentric gaze/audio and trial-level NASA-TLX workload metadata.
- v1.1 changelog: all 560 TAS-B annotation files revalidated; 112 ego videos and five front-view videos updated (117/560 RGB videos, 20.9%); 30 TAS-S boundaries adjusted by 1–5 frames; dependent AF-S/PPR/ATR assets regenerated. The official release page summarizes 117/560 videos updated.
- Official Hugging Face data mirror: https://huggingface.co/datasets/KratosWen/IMPACT
- Dataset card reports 201 GB total; quick-start sample 2.8 GiB; annotations-only archive 8.49 MB. Full package has separate annotations, RGB videos, depth, ego audio, eye tracking, and I3D/MViTv2/VideoMAEv2 features.
- Dataset license: **CC BY-NC-SA 4.0** (non-commercial, share-alike, attribution). Benchmark code is separately Apache-2.0; third-party methods retain their own licenses. Do not treat code license as data license.

## Actual AI experiments
Four task families, with executable baselines:
1. Temporal understanding: TAS-S step segmentation and TAS-BL/BR bimanual atomic-action segmentation. Baselines LTContext, ASQuery, DiffAct, FACT, with I3D/VideoMAEv2 features. On S1, best TAS-S F1@50 is 71.52, while best TAS-BL F1@50 is 27.97 (FACT+I3D), exposing the fine-grained bimanual bottleneck.
2. Cross-view understanding: CV-TA temporal alignment and CV-SMR/SMC semantic retrieval/classification. Frozen I3D, VideoMAEv2, MViTv2 with cosine kNN/linear probes. MViTv2 CV-SM retrieval R@1=6.24 while global CV-TA R@1=1.40; exo→ego global R@1 falls to 1.40.
3. Action forecasting: AF-S and AF-L. AVT, ScalAnt, AntGPT, PALM, and zero-shot Qwen3VL-8B. Long-horizon AUED (lower better): ScalAnt+I3D 0.622, VideoMAEv2 0.644, AntGPT+I3D 0.667, PALM+I3D 0.801, Qwen3VL-8B 0.827. Short-horizon action anticipation is weak: best listed ScalAnt+I3D overall action score 18.41; Qwen3VL-8B 4.86.
4. State/reasoning: PSR, ASR, PPR-L/R, ATR-L/R. MS-TCN++, VideoMAEv2, STORM-PSR, Gemini 3.1 Pro, ASQuery, DiffAct, LTContext, FACT. MS-TCN++ ASR final accuracy 0.93 but transition F1 only 0.33. Gemini 3.1 Pro PSR ordering score POS 0.36 but detection delay 19.26s, versus MS-TCN++ POS 0.21 and delay 8.46s. Recovery recognition remains especially weak.

All experiments ran on 4×A100 40GB; frozen pretrained video backbones and released weights are used where specified. Supplementary material provides hyperparameters and training commands.

## Split integrity and leakage
- S1 IID label-balanced; S2 held-out participants; S3 held-out angle-grinder configuration; S4 exocentric-train → egocentric-test.
- All splits are trial-level and co-assign all synchronized views/modalities from the same execution, preventing cross-view leakage.
- Retrieval pools are restricted to the test partition; forecasting instances are generated post-split to prevent observation-target leakage.
- TAS-S/TAS-BL/BR and CV-SMR/SMC report S1–S4; CV-TA reports S1–S3 and S4 as exo→ego diagnostic; AF-S/AF-L and state/reasoning tasks use S1 only. Do not describe every task as cross-subject/cross-configuration tested.
- Residual risks: only 13 participants and two product configurations; one controlled workstation/lab; limited participant and product diversity. Trial-level splitting is correct, but does not establish broad factory/domain transfer.

## Reproducibility and data handling
- Task-specific baseline matrix, split semantics, features, and metrics are versioned; feature packs include I3D 1024-D, MViTv2-B 768-D, VideoMAEv2-G 1408-D.
- The official v1.1 manifest, SHA256SUMS, and verification table publish archive sizes and hashes. The annotation-only ZIP is 8.49 MB; its remote Xet SHA-256 shown by the file page is ded862b7599fa2bedbfa7699bf554add955a18d5c9ff641ef7826751fe791cfb. This is a publisher-hosted hash, **not** a locally recomputed checksum.
- A download attempt of the annotation archive failed in this run, so no files were extracted, cleaned, mirrored, or locally hashed. No claim of local extraction or successful verification is made.
- Because the data license is NC-SA, only non-commercial redistribution with attribution and share-alike compliance is allowed. The 8.49 MB annotations archive is a feasible small candidate for later licensed extraction, but is not included in this delivery. The 2.8 GiB sample and 201 GB full package were not downloaded.

## Decision
**Qualifies as a high-value candidate**: actual AI experiments, public versioned original multimodal data, explicit license, benchmark code, and strong split protocol are all documented. Keep as candidate pending permanent P/D allocation and index reconciliation. No raw data included in this PR.
