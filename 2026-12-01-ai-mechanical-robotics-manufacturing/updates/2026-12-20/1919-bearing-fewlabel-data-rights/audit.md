# Candidate audit — few-label bearing diagnosis and mechatronics data rights

Audit date: 2026-12-20 (Asia/Shanghai)

## Candidate paper

Weiwei Zhang and Can Yang, “Effectiveness of Physics-Informed Representations and Sample Relation Modeling in Few-Label Machinery Fault Diagnosis,” *Sensors* 26(23), 7643 (published 2026-12-03; DOI: [10.3390/s26237643](https://doi.org/10.3390/s26237643)). Publisher version: https://www.mdpi.com/1424-8220/26/23/7643 . Article is CC BY (publisher page).

### Verified experiment

- Main classifier: 1-D residual network, global average pooling and linear softmax head.
- Physical representation: fourth-order zero-phase Butterworth band-pass, Hilbert envelope, log spectrum, rotational-speed order normalization and interpolation to 256 bins over orders 0–20.
- PU few-label protocol: Budget4 means four labeled bearings per class, not four windows; each split has 12 labeled and 7 unlabeled training bearings, plus 5 validation and 5 test bearings.
- Non-overlapping windows: 65,536 samples. The paper reports 110 main representation runs.
- CWRU and MFPT are fully labelled boundary experiments, not equivalent few-label tests.
- Reported envelope-order vs time-domain development Macro-F1 gains: +0.2453 on PU and +0.2990 on CWRU; no gain on MFPT. Retrospective fixed-checkpoint PU holdout: +0.2418 Macro-F1 (21 wins, 4 ties, 0 losses).
- Candidate relation learning added no gain; shuffled relations reduced PU Macro-F1 by 0.1086. Held-out-machine relation prediction ROC-AUC: 0.6577.

### Split and leakage audit

The authors split by bearing/original recording before windowing and aggregate predictions at record, condition and machine-instance levels. This avoids the most obvious overlapping-window leakage. PU test bearings are unseen identities, but operating conditions may be shared between partitions; it is not condition-held-out generalization. CWRU/MFPT use original-record separation because independent physical-bearing identities are unavailable. The PU retrospective holdout is described as a within-split check, not a separate study-wide independent confirmation.

### Data provenance and rights — not yet sufficient for main-list admission

The article states the datasets were publicly accessible as of 2026-11-26:
- PU official bearing data portal: https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download
- CWRU official Bearing Data Center: https://engineering.case.edu/bearingdatacenter/download-data-file
- MFPT original distribution URL now redirects to the MFPT Society information page: https://www.mfpt.org/fault-data-sets/
- JNU and SEU are linked by the article to public GitHub mirrors; these are deliberately not used here as primary evidence or a basis for dataset selection.

The article's CC BY status does not grant rights to underlying third-party bearing recordings. The official PU/CWRU/MFPT pages reviewed in this pass did not provide a sufficiently explicit, machine-readable redistribution licence for every source. Therefore no dataset ID is assigned and no source data are copied. The supplementary material contains numerical results, but is not a replacement for the raw vibration data.

## Other mechatronics findings

### FusADFaultClassifier — candidate only

Xin Zhang et al., “An edge-deployable noise-robust bearing fault diagnosis framework for intelligent condition monitoring,” *Engineering Research Express* 8 (published 2026-12-04), DOI [10.1088/2631-8695/aec7a2](https://doi.org/10.1088/2631-8695/aec7a2).

The model combines adaptive spectral and information-fusion modules. At -5 dB AWGN, mean accuracy was 93.31 ± 0.28% on a ten-class in-house dataset and 91.06 ± 0.86% on CWRU. TensorRT FP16 on Jetson Orin NX: 2.206 ± 0.021 ms clean and 2.566 ± 0.025 ms at -5 dB. The in-house data are third-party-owned and cannot be publicly distributed; article rights reserve text/data mining and ML uses. The public CWRU source is available, but this pass did not verify a complete public replication package or data licence. Candidate only; no P/D ID.

Publisher record: https://iopscience.iop.org/article/10.1088/2631-8695/aec7a2/meta

### OpenMCT DC motor workflow — data-only, not an AI benchmark

Von Chong and Cardenas, Mendeley Data v2, published 2026-09-06, DOI [10.17632/5xvg43r9r8.2](https://doi.org/10.17632/5xvg43r9r8.2), CC BY 4.0. It contains 14 raw logs and >60,000 sample rows, current calibration, APRBS system identification, PI validation and chirp excitation. MATLAB scripts and processed MAT files are supplied. The associated experiments are classical system identification/controller validation, not a demonstrated AI model benchmark; do not admit as a main AI paper/data pair solely because the data are public.

Official data page: https://data.mendeley.com/datasets/5xvg43r9r8/2

## Decision

No new P/D identifier and no core-index change. The few-label paper has meaningful leakage-aware experiments but the source-data redistribution rights are not fully established across the datasets. FusAD's in-house data are unavailable. OpenMCT v2 is openly licensed but does not, in the cited associated work, supply an AI experiment. No raw data were downloaded, subsetted, mirrored or hashed; no SHA-256 is claimed.
