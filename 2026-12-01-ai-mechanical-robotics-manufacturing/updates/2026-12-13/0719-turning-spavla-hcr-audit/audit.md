# 2026-12-13 07:19 Shanghai — Turning wear, SpaVLA and HRC data audit

## Decision
No new formal P/D entry this round. Two substantial research candidates were audited, but neither currently satisfies the primary-list gate of reproducible AI experiment + directly accessible source data + verified data licence/version.

## A. Turning tool-wear prediction (new paper; data confidential)
- Schwarz et al., “Machine learning-based tool wear prediction in turning using decorrelated wavelet features”.
- DOI: https://doi.org/10.1007/s00170-026-19660-8
- Version of record first published online: 2026-12-11.
- Publisher full text: https://link.springer.com/article/10.1007/s00170-026-19660-8
- DMG Mori NZX 1500; dry turning 42CrMo4+QT; 36 cutting edges; 480 physical experiments, 8 excluded, 472 analyzed.
- Four PZT channels S0–S3 sampled synchronously at 10 kHz plus three force components; 6-level db4 wavelet descriptors (energy/RMS/kurtosis/entropy), PCA, Coupled Process Analysis (CPA) regression.
- Four-sensor subset: 79 runs / 8 tools / 112 features, reduced to 9 PCs; best reported linear MLS R²=77.76%, RMSE=4,955 pixels. Three-sensor full set: 472 runs / 36 tools / 84 features; quadratic MLS R²=81.75%, RMSE=11,005 pixels.
- Validation: repeated tool-wise group holdout; four-sensor 10 random splits, one tool held out each iteration. Partner cutting edge for the same condition may remain in training. This tests unseen cutting edges, NOT unseen process conditions. CPA model selection occurred on the same splits, so optimistic selection bias is possible. Authors explicitly defer LOCO and SVR/RF benchmarks.
- Target is projected flank-wear pixel area from segmented microscope images, not calibrated physical wear length. Image target uncertainty is not fully quantified.
- Critical access limitation: publisher states generated/analysed data are confidential and not publicly available. Paper CC BY 4.0 does not license confidential raw data. No D number; exclude from primary open-data list.

## B. SpaVLA / ManiSpatial-565K (new robot paper; derived annotations)
- Wang et al., “SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation”.
- arXiv:2612.11628 v1, submitted 2026-12-07; DOI 10.48550/arXiv.2612.11628.
- Full text: https://arxiv.org/abs/2612.11628
- ManiSpatial-565K: 565,305 trajectory-aligned spatial QA pairs derived from 54,000 Bridge, Fractal and DROID demonstrations: 251,057 Spatial Manipulation QA and 314,248 Spatial Scene QA. These are older source datasets; 2026 is the derived annotation/model paper, not the original acquisition date.
- Human audit accepts 93.5% of 1,406 QA pairs; directional relations agree with DROID depth-derived references in 97.3% of judgments.
- Model: Qwen3-VL-4B + frozen VGGT geometry features, DINOv2 appearance features, three-stage progressive spatial-to-action training, flow-based action expert.
- Benchmarks: SimplerEnv-Spatial 20 tasks, 1,440 trials/model across three seeds; 65.6% success vs 37.3% strongest adapted baseline. LIBERO 500 episodes per suite, 98.6% mean. Real Franka Research 3: 83.3% occluded ordinal rearrangement; 68.8% with >20 cm destination shifts. Google Robot standard SimplerEnv VM 83.1%; distinguish this from SimplerEnv-Spatial 65.6%.
- QA annotations are trajectory-derived; split must be at demonstration/episode level, not frame/QA-pair level. SimplerEnv-Spatial is separately defined, 20 tasks; authors say no model trained on those tasks. The 54k source demonstrations are not 54k new robot episodes collected in 2026.
- Access/licence: arXiv full text is accessible, but no direct downloadable immutable ManiSpatial-565K data release or its data licence was verified. Do not infer data licence from arXiv or from Bridge/DROID/Fractal licences. No D number pending official artifact + licence verification.

## C. HRC operator synthetic dataset (candidate only)
- Zenodo: https://zenodo.org/records/24684164
- DOI 10.5281/zenodo.24684164, v2 published 2026-11-30, CC BY 4.0.
- Download listed: HRCFormer_synthetic_dataset.zip, 42.8 MB, MD5 cf137d4d13c01840879f35e40ce68bb3.
- Contains synthetic PGM occupancy maps and CSV 2D human-operator trajectories with station locations. Zenodo page does not state sample/trajectory counts or an associated verified AI model result; therefore not eligible for primary list yet. Metadata indicates aggregate versions data volume 1.5 GB while current v2 is 985.5 MB; clarify exact version/file scope before extraction.

## D. UMFDD V2 (candidate only)
- Mendeley Data V2 published 2026-11-23, DOI 10.17632/3bz24t6tf4.2, CC BY 4.0; 8.06 GB ZIP.
- Integrates six prior sources (CWRU, Ottawa electric motor and rolling-element bearing, HUST bearing, IM-VACD, variable-condition gearbox data) after unit normalization. It is a curated aggregation, not six new experiments. Need audit conversion factors, per-source licence compatibility, source-specific split grouping and linked article's actual model results before admission.
- Official record: https://data.mendeley.com/datasets/3bz24t6tf4/2
- Related article: https://www.sciencedirect.com/science/article/pii/S0888327026014263 (full text not retrievable in this run).

## E. Adjacent vibration benchmark
Nature Scientific Data, “Benchmark Dataset of Vibrational Signals for Artificial Intelligence Applications in Mechanical Systems”, published 2026-09-14, reports 7,000 vibration signals from modular mechanical transmission system and tests classic unsupervised methods/statistical features and deep autoencoders. Publisher record: https://www.nature.com/articles/s41597-026-07435-5. Kept as candidate pending direct archive version/licence/download and full protocol review.

## Extraction and integrity
No raw dataset was downloaded, extracted, cleaned or re-distributed in this run. Consequently no local SHA-256 is claimed. Zenodo MD5 above is the repository-published checksum only.

## Source policy
Candidates were discovered and assessed using publisher, arXiv, Zenodo and Mendeley primary records. GitHub was used only as the delivery target, not as a scientific evidence source.
