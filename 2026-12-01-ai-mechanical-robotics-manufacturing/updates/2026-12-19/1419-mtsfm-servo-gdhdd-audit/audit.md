# 2026-12-19 14:19 — MTSFM / servo v14 / GD-HDD / noisy bearing audit

## Decision summary

No new core P/D identifier is assigned in this batch. MTSFM is a high-value new paper with a substantial manufacturing time-series corpus and carefully documented evaluation, but the paper does not provide a consolidated corpus download, a unified data licence, the MTSFM checkpoint, or an implementation repository in the primary paper record. Its 65 pretraining sources are individually public, with heterogeneous terms; they must not be repackaged as one freely redistributable dataset. Servo v14 is confirmed as the current Mendeley version (published 2026-12-14), but the v13→v14 file-level delta could not be verified from the public version page/API in this run, so D67 is not silently rewritten. GD-HDD has a real-world dataset and an explicit CC BY-NC 4.0 statement, but the associated article is a review/resource release rather than a paper reporting a reproducible AI benchmark experiment on that dataset. The new IOP bearing paper has actual AI experiments, but its in-house data are third-party restricted and its CWRU component is not a new dataset.

## Candidate A — MTSFM: Manufacturing Time-Series Foundation Model

- Paper: Jongwon Kim et al., *MTSFM: A Manufacturing Time-Series Foundation Model from Heterogeneous Industrial Data*, arXiv:2612.21660v1, first submitted 2026-12-14 07:29 UTC. DOI: https://doi.org/10.48550/arXiv.2612.21660 (arXiv-issued DOI; paper record says DataCite registration pending).
- Primary paper / full text: https://arxiv.org/abs/2612.21660 ; https://arxiv.org/html/2612.21660
- Model: continual pretraining of MOMENT-Large (~341M parameters) with its masked-reconstruction objective; frozen-backbone linear probes for downstream forecasting and fault classification; parameter-efficient fine-tuning for the private Liquid-Sugar case study.
- Corpus construction: 105 candidate public datasets screened; 34 excluded, 6 held out from pretraining, 65 retained across 11 ISIC Rev.4 manufacturing divisions. Approximately 12,063,332 training windows and 750,923 validation windows; 512-step non-overlapping univariate windows. Source table lists dataset provider pages/identifiers, including NASA PCoE, XJTU-SY, CNC Machining, KAMP, PHM 2018, ZeMA Hydraulic System and other public sources. This is a multi-source corpus inventory, not a single packaged downloadable dataset.
- Actual experiments: 3 public forecasting tasks and 4 fault-classification tasks. Against the general MOMENT-Large backbone, MTSFM reduces mean MSE by 3.6% across the 3 public forecasting tasks and raises mean macro-F1 from 74.1 to 77.8 (+3.7 points) across four classification tasks. Per-task macro-F1: TEP 99.9→99.9; Turning Chatter 59.8→64.9; Hydraulic System 97.8→98.8; Chemical Machinery 38.9→47.6. The real-plant Chemical Machinery AUC-PR rises 42.2→56.4. Liquid-Sugar plant case: MSE 48.88 (site Multistage Net)→46.97 (MTSFM with PEFT).
- Evaluation data and units: TEP simulation runs (500 independent runs per normal / fault class; 18 retained classes); Turning Chatter uses 101 cutting experiments, 10 kHz accelerometer, three classes; ZeMA Hydraulic System uses 2,205 repetitions of 60-second load cycles at 100 Hz, three degradation classes; Chemical Machinery is a real plant log of nine machines in four process units, 2021–2025, approximately one observation every three hours, 50 derived indicators and five classes. Forecasting holdouts: Appliances Energy, Tetouan Power and Coal-Fired Boiler. Classification holdouts: TEP, Turning Chatter, Hydraulic System; Chemical Machinery is a separate site case study. Do not merge the 6 held-out datasets with the 65 pretraining sources.
- Leakage / split audit: the six public evaluation datasets are excluded entirely from the pretraining corpus. For fault classification, records are split before window extraction so all windows from a record stay in one split. TEP is run-level; Turning Chatter is cutting-test segment-level; Hydraulic System is 60-second-cycle-level. Chemical Machinery normal episodes are assigned whole by machine episode (5 train / 2 validation / 2 test), but rare fault episodes are split chronologically 60/20/20 within each episode because there are only one or two episodes per fault type. This is a weaker independence guarantee: test fault windows are later portions of the same rare fault episode, not wholly unseen fault episodes. Do not describe this as fully independent cross-machine fault generalization.
- Reproducibility boundary: paper documents preprocessing (segment by physical unit/operation/test, remove IDs/labels/status fields, interpolate gaps <32 steps, discard longer gaps, 512-step windows/stride 512), model architecture and linear-probe hyperparameter grid, and five-seed classification means/SDs. However, the MTSFM fine-tuned checkpoint and a dedicated training/evaluation code repository were not identified in the primary record. The MOMENT-Large starting checkpoint is publicly available, but this alone does not reproduce the continual-pretrained MTSFM model.
- Licence: arXiv record carries its standard perpetual non-exclusive arXiv licence; this is not a licence for the underlying 65 source datasets. Each source retains its own terms. No consolidated redistribution licence was identified. Do not mirror or repackage the 65-source corpus.
- Admission: retain as a high-priority paper/corpus candidate in this audit only; no D-number because no consolidated raw corpus release / unified terms, and no P-number because the model implementation/checkpoint needed for independent reproduction was not verified.

## Candidate B — Brushed DC servo motor dataset v14 version status

- Dataset: Marin Zhilevski, Danail Slavov and Nikolay Yordanov, *Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor*, Mendeley DOI family 10.17632/g28trvywnx.
- Official dataset landing page: https://data.mendeley.com/datasets/g28trvywnx/14
- Current Mendeley search-index metadata reports latest version v14, dated 2026-12-14; previous v13 is dated 2026-10-12. Licence remains shown as CC BY 4.0 in the indexed dataset metadata.
- Existing repository D67 is v13, with the earlier audit documenting 98 condition×speed points, 385 measurement files, 8,254,802,598 bytes and a small verified subset. The v12 official description states eight conditions × 13 speed setpoints = 98 operating points, four modalities (current BIN, vibrometer WAV, smartphone M4A, vibrometer XLS), acquired 2026-06-15 to 2026-06-25; sensors were recorded sequentially, not synchronously, and were not independent repetitions.
- Version delta limitation: the v14 record's file inventory and checksums were not retrievable in this run. Therefore no claim is made that v14 adds new measurements, changes signal files, or merely edits documentation. Do not replace D67 v13 metadata with v14 until file-level manifest/size/hash comparison is completed. The version date itself is a confirmed version-status update, not proof of new scientific observations.
- No new data were downloaded, extracted, cleaned or mirrored; no new SHA-256 calculated.

## Candidate C — GD-HDD harmonic-drive dataset

- Paper: G. Yang, Z. Zhao, Y. Deng, R. Du and Y. Zhong, *Artificial Intelligence for Fault Diagnosis in Harmonic Drives of Industrial Robots: A Comprehensive Real-World Dataset and a Review*, IEEE/ASME Transactions on Mechatronics, Early Access, first publication 2026-06-25, DOI 10.1109/TMECH.2026.3699839.
- Publisher record: https://ieeexplore.ieee.org/abstract/document/11579435
- Author dataset release: https://github.com/GDUT-YANGGUO/Harmonic-Drive-Dataset
- Dataset claims: synchronized vibration, servo-motor and high-precision metrology data; 12 operating conditions; 7 common faults, 3 dual-compound faults and 1 triple-compound fault; manufacturer-collaborative real-world collection.
- Licence stated by author release: CC BY-NC 4.0. This is non-commercial and must not be treated as CC BY 4.0 or mirrored for unrestricted commercial reuse.
- Admission: the associated publication is a systematic review plus dataset announcement; the accessible abstract/release does not establish a new AI model experiment with a fixed train/test split and quantitative benchmark on GD-HDD itself. Therefore it fails the user's actual-AI-experiment requirement for a main dataset entry. Keep as a promising data-only candidate pending a benchmark paper or author baseline with documented splits.

## Candidate D — FusADFaultClassifier noisy bearing diagnosis

- Paper: Xin Zhang, Dan Zhao, Wei Yuan and Xin Dai, *An edge-deployable noise-robust bearing fault diagnosis framework for intelligent condition monitoring*, Engineering Research Express, published 2026-12-04, DOI 10.1088/2631-8695/aec7a2.
- Publisher full record: https://iopscience.iop.org/article/10.1088/2631-8695/aec7a2/meta
- Model: FusADFaultClassifier, combining adaptive spectral representation and local temporal-feature fusion; evaluated against CNN1D, ResNet1D, DRSN, FCTransformer1D and LiConvFormer1D.
- Actual results under -5 dB AWGN: 93.31±0.28% mean accuracy on the ten-class in-house vibration dataset and 91.06±0.86% on CWRU. TensorRT FP16 on Jetson Orin NX: 2.206±0.021 ms clean and 2.566±0.025 ms at -5 dB.
- Data boundary: CWRU is publicly available from the Case Western Reserve University Bearing Data Center. The ten-class in-house data are third-party owned and cannot be publicly distributed; available from authors on reasonable request. Thus no complete open dataset release and no new D-number. Publisher also reserves all rights for text/data mining and AI training; do not redistribute article content or in-house data.
- Split detail: the accessible publisher metadata does not disclose the complete record-level split protocol; do not assume the reported mean is cross-bearing or cross-machine generalization.

## Sources

1. MTSFM arXiv record and version/date: https://arxiv.org/abs/2612.21660
2. MTSFM full text, preprocessing, source inventory, split and experiment tables: https://arxiv.org/html/2612.21660
3. Mendeley official dataset/version landing page: https://data.mendeley.com/datasets/g28trvywnx/14
4. Mendeley v12 description and experimental acquisition detail: https://data.mendeley.com/datasets/g28trvywnx/12
5. IEEE publisher record for GD-HDD: https://ieeexplore.ieee.org/abstract/document/11579435
6. GD-HDD author dataset release and CC BY-NC 4.0 terms: https://github.com/GDUT-YANGGUO/Harmonic-Drive-Dataset
7. IOP publisher paper, publication date, data statement and experiment abstract: https://iopscience.iop.org/article/10.1088/2631-8695/aec7a2/meta
