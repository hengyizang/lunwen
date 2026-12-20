# P267 — FusADFaultClassifier: noise-robust bearing diagnosis and edge inference

**Review date:** 2026-12-21 (Asia/Shanghai)  
**Paper first publication:** 2026-12-04 (IOP Version of Record)  
**DOI:** https://doi.org/10.1088/2631-8695/aec7a2  
**Dataset relation:** reuses the public CWRU Bearing Data Center source already represented in the repository's prior CWRU-related artifact D126; no new dataset ID is assigned.

## Eligibility and scope

This is a new, peer-reviewed mechanical fault-diagnosis paper with a checkable AI experiment and an accessible public source dataset. It is eligible as a paper increment (P267), not as a new raw-data release. The paper also uses a ten-class in-house vibration dataset, but the authors explicitly state that it is owned by a third party and cannot be publicly distributed. Only the CWRU portion is publicly accessible.

## Method and reported evidence

Zhang, Zhao, Yuan and Dai propose **FusADFaultClassifier**, combining an Adaptive Spectral Module (ASM) and an Information Fusion Module (IFM) to fuse spectral and local temporal vibration features.

The IOP abstract reports:
- Ten-class in-house vibration experiment (normal + fault conditions): at −5 dB AWGN, mean accuracy **93.31% ± 0.28%**.
- Public CWRU experiment: at −5 dB AWGN, mean accuracy **91.06% ± 0.86%**.
- On the in-house dataset under −5 dB AWGN, the model reportedly exceeds CNN1D, ResNet1D, DRSN, FCTransformer1D and LiConvFormer1D in mean accuracy and macro-F1.
- TensorRT FP16 deployment on NVIDIA Jetson Orin NX: **2.206 ± 0.021 ms** clean and **2.566 ± 0.025 ms** at −5 dB AWGN.

The CWRU result is the publicly grounded part of the paper. Do not attribute the 93.31% in-house result to a publicly downloadable dataset.

## Data provenance, scale and licence

**CWRU Bearing Data Center:** https://engineering.case.edu/bearingdatacenter/download-data-file  
The institution's source page makes the bearing recordings publicly accessible. The paper does not publish a new CWRU dataset version or a complete manifest of the exact files used. The CWRU source is historical and must not be dated 2026-12-04 merely because this new paper appeared then. A clear, dataset-specific redistribution licence was not established from the source page in this audit; public download access is not permission to mirror the raw files. Keep the official link and do not redistribute.

**In-house data:** unavailable for public distribution under third-party terms; author request may be possible but does not create a redistribution right.

**Paper rights:** IOP page states that all rights, including text/data mining and AI training rights, are reserved. This audit summarizes factual experimental information and does not copy the paper.

## Reproducibility and leakage audit

The accessible IOP landing page/abstract provides the architecture family, datasets, noise condition, summary metrics and deployment platform. The full experimental details are not publicly readable without subscription in this session. In particular, the landing page does not expose:
- exact CWRU file IDs, operating loads, class counts or per-class support;
- train/validation/test split unit and manifest;
- window length, stride, overlap and boundary purge;
- seed count behind the reported CWRU mean ± SD;
- complete hyperparameters, preprocessing code, trained weights or inference scripts.

Consequently, the reported CWRU accuracy cannot yet be independently reproduced from the available public evidence. Randomly splitting overlapping windows from the same continuous recording could inflate results; a faithful re-evaluation should split by original recording/time blocks before windowing, purge shared raw samples at boundaries, and report load-held-out or recording-held-out results separately. The paper's abstract does not establish that these safeguards were used.

## Decision

- Add P267 as a new paper record.
- Reuse existing CWRU provenance rather than creating a duplicate D record.
- Do not mirror CWRU or third-party in-house signals.
- No data files were downloaded, cleaned or redistributed in this batch; no local SHA-256 is claimed.
- No quantitative claims beyond the publisher's abstract are inferred.
