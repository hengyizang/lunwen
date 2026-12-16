# 2026-12-17 03:19 Shanghai — AIRoA-0, MTSFM, OEE/TDA audit

## Executive decision

Formal paper additions: P269 (AIRoA-0), P270 (industrial OEE/TDA), P271 (MTSFM).
Formal dataset additions: D477 (YUBI AIRoA-0 16K) and D478 (three hourly OEE series).
No source data were mirrored. No local extraction, cleaning, or SHA-256 was performed.

## P269 / D477 — AIRoA-0 and YUBI A0 16K

### Bibliography and dates
- Technical report: *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*.
- arXiv:2611.03815 v1; first submitted 2026-11-02. arXiv DOI: 10.48550/arXiv.2611.03815.
- Dataset release announcement: 2026-12-14; five Hugging Face repositories in the YUBI A0 16k collection. This is a dataset release date, not the report's first-publication date.

### Data and access
- YUBI handheld bimanual gripper demonstrations; no robot teleoperation data.
- 16,151 collection hours; about 10.65 million subtask segments (mean 5.5 s); about 1.74 billion time steps at 30 Hz.
- Two wrist cameras; per-gripper pose and opening width; task- and subtask-level language instructions; LeRobot format.
- Five-part HF collection. The individual repos are gated by click-through terms and access approval. The HF terms schedule states about 59 TB for the complete dataset. Do not confuse this with per-repository storage summaries or the 7.74 TB figure shown on an individual dataset page.
- Dataset Terms of Use D-01 v1 effective 2026-10-07; individual Data Sharing Provisions (Philippines) v1 effective 2026-12-11. Commercial and non-commercial research/development use is allowed for the entity accepting the terms, but redistribution of the dataset or derived datasets requires AIRoA prior written approval. Some operator imagery may contain personal data; masking is applied where reasonably practicable. The Japanese terms are controlling; the English text is a translation.
- No mirror, excerpt, derived dataset, or model-input samples are redistributed in this repository.

### AI experiment
- A-0 is a bimanual vision-language-action policy pretrained on the YUBI corpus, then post-trained per task. It uses two wrist cameras, learns visual evidence gating without box/mask labels, predicts task stage and recent-motion memory, and streams actions through an inference harness.
- Ten Franka bimanual tasks at a site where none of the training data was recorded; 15 trials per task; partial credit is awarded for partially completed tasks. A-0 mean success score 78%; four VLA baselines post-trained on the same task demonstrations score 14–27%. Baseline numbers are best per task across multiple tried action horizons, action frequencies, and update counts, so this is not a single matched hyperparameter setting.
- Pretraining scaling uses 6.25%–100% corpus shares; checkpoints at 100,000 steps are post-trained on the same 16 task sets whose demonstrations were excluded from each pretraining share. Held-out demonstration action loss decreases with more pretraining data.
- Same weights are demonstrated on Franka, TX-G2, OpenArm and UR. Quantitative ten-task comparison is on Franka; cross-embodiment demos should not be misreported as equal-sized quantitative benchmarks on all four robots.

### Reproducibility and risks
- Technical report, project page, weights, post-training recipe and YUBI hardware/software are linked by the authors. Dataset is huge and gated; actual local download and file-level hashes were not performed.
- Need freeze all five HF repository commit hashes after access is approved. Split integrity should be checked at recording/session, task, operator and collection-site level; the paper reports the task post-training sets were excluded from pretraining runs, but a complete per-record manifest was not independently downloaded here.
- D477 is a gated, non-redistributable dataset record, not a claim of an OSI-style open data licence.

## P270 / D478 — real industrial OEE series with TDA-SARIMAX

### Bibliography and dates
- *Robust short-term OEE forecasting in Industry 4.0 via topological data analysis*.
- Springer, Data Mining and Knowledge Discovery; Version of Record published 2026-12-16; DOI 10.1007/s10618-026-01297-6. The 2027 volume/issue label is not the publication date.
- The three data files were released separately on Zenodo 2026-03-13, version v1.0, DOI 10.5281/zenodo.19001598. This is older data paired with a new paper.

### Data
- Three real equipment time series: GH2 and GM2 appliance inner-body production systems; H2 hydraulic press system (four presses).
- Each series has about 650–680 hourly OEE observations, on a 1–60 effective operating-minutes-per-hour scale.
- Zenodo lists three XLSX files (19.0, 13.8 and 18.6 kB; 51.4 kB combined). Its separate record-level data-volume field reports 420.4 kB; retain this metadata discrepancy rather than silently choosing one.
- Zenodo record does not expose a clear data licence in the captured metadata. Treat as publicly downloadable but licence-unspecified; do not redistribute until clarified. The article itself is CC BY 4.0, which does not automatically license the underlying dataset.
- Paper also reports deployment across 14 assets at a Global Lighthouse Network facility; the public Zenodo files are the three named study series, not necessarily the full 14-asset plant feed.

### AI experiment
- Persistent-homology/TDA descriptors from 24-hour sliding windows (Takens embedding tau=8, m=3; Vietoris–Rips persistence) are added as exogenous variables to dataset-specific SARIMAX. Comparators include SARIMA, ETS, TBATS, Chronos, Lag-Llama and TimesFM.
- Four-hour-ahead OEE forecasting. TDA-SARIMAX MAE: GH2 3.14, H2 3.59, GM2 4.74; relative MAE reduction 17.6–74.6% vs SARIMA and 32.9–44.9% vs SARIMAX with statistical exogenous features.
- Feature selection uses recursive SARIMAX significance filtering and PSO/BIC (40 particles, 300 iterations, 15 runs) where applied.
- In the real plant deployment, API forecasting ran across 14 assets. OEE increased 7.4% relative in the three months after deployment compared with the three months before.

### Evaluation caveats
- The three downloadable series are each only about one month / 650–680 hourly observations. The paper's figures show a four-point test interval after the training fit; this is a very small out-of-sample basis for broad generalization claims.
- The paper says every feature window uses only preceding observations, but the short series and high-dimensional feature selection create overfitting risk. Reproduce with rolling-origin and expanding-window evaluation, fit all feature selection within each training fold, and report errors over many forecast origins.
- The 7.4% before/after OEE change is observational, not a controlled causal estimate; concurrent process improvement activity may explain part of it.
- Code was not found as a public fixed release in the captured paper record; full exact reproduction needs implementation details and careful rolling-origin protocol.

## P271 — MTSFM manufacturing time-series foundation model

### Bibliography and corpus
- *MTSFM: A Manufacturing Time-Series Foundation Model from Heterogeneous Industrial Data*.
- arXiv:2612.21660 v1 first submitted 2026-12-14; DOI 10.48550/arXiv.2612.21660 (arXiv DOI; not a journal DOI).
- Screened 105 public candidate datasets; 34 excluded, 6 reserved for evaluation, 65 used for continual pretraining across 11 ISIC Rev.4 manufacturing divisions.
- Processed source corpus: 1,574,434,717 time observations, 30.05 GB source-file size; 12,063,332 training windows and 750,923 validation windows; each window is 512 time steps, stride 512. This is an author-assembled corpus, not a newly released standalone 30 GB download.
- Public upstream sources include KAMP, NASA Prognostics Data Repository, PHM challenge records, IMS, XJTU-SY, Bosch CNC Machining and other institutional repositories. Six evaluation datasets are held out from pretraining: Appliances Energy, Tetouan Power, Coal-Fired Boiler, Tennessee Eastman, Turning Chatter and Hydraulic System. Liquid-Sugar and Chemical Machinery are proprietary and used under agreement.
- No consolidated licence is stated for the 65-source corpus. Each upstream dataset's licence and access terms govern; no source data are redistributed here. Source catalog snapshot used for candidate discovery is dated 2026-10-13; exact per-source versions need to be frozen from Appendix A and upstream archives before a full replication.

### AI experiment
- Continual pretraining of MOMENT-Large (~341M parameters) on the manufacturing corpus; downstream comparison uses frozen backbones and linear probes.
- Three public forecasting tasks, four fault-classification tasks; identical downstream protocol, five random seeds. Forecasting split chronologically 8:1:1; classification windows grouped by record, not randomly by window, with Chemical Machinery fault episodes split chronologically because each rare fault type appears in only one or two episodes.
- Mean public forecasting MSE reduction 3.6%; mean classification macro-F1 rises 74.1 to 77.8. Liquid-Sugar proprietary site case: AdaPTS parameter-efficient adaptation MSE 48.88 (site Multistage Net) to 46.97 for MTSFM.
- Environment: PyTorch 2.13, momentfm 0.1.4, one NVIDIA H200 NVL; five seeds; only the task linear head trained in main public comparisons.

### Reproducibility and risks
- Pretraining data sources and detailed preprocessing are described in the paper appendix, but no complete consolidated 30.05 GB corpus or MTSFM checkpoint/code release was verified in this run.
- Validation uses the last 2% of windows within each uninterrupted source segment; this is time-ordered but may still place adjacent segments from the same physical unit in train/validation. Source segmentation is by machine, operation or test; no overlap between windows (stride=512).
- For Chemical Machinery, fault episodes are split chronologically into 60/20/20 because each fault type is represented by one or two episodes; this avoids missing fault classes but does not provide independent machine/episode holdout for rare faults. Normal episodes are split by whole machine.
- Do not overstate the MTSFM results as cross-plant generalization: the proprietary Chemical Machinery task is not fully public, and only three public forecasting plus three public classification tasks are in the fully public evaluation set.

## Other screened candidates (not main-list additions)
- PI-DSTFN (IOP, published 2026-12-10, DOI 10.1088/3050-2454/aec54c) reports 100% CWRU and 99.89% HIT accuracy using TCN + VSST/RepLKNet + cross-attention + physics-informed loss, but its data statement says “available on request”; split manifest and source-level licence were not sufficiently verified. Candidate only.
- Learning-augmented robotic automation for real-world manufacturing (Nature Communications, online 2026-12-12, DOI 10.1038/s41467-026-79488-4) is a strong real-factory study: ACT imitation learning, U-Net hole masks, DINOv2/SAM2 visual servoing, neural 3D safety monitor; 5 h 10 min, 108 motors, 99.4% product QC pass. Supplementary Data 1 provides source values for one figure, but the paper explicitly says model weights and training datasets are not public. Do not treat it as an openly reproducible dataset.
