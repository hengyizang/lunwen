# P266 / D250 — Swin-Fusion DB-DA for cross-dataset milling tool-life prediction

Audit date: 2026-12-19 (Asia/Shanghai)

## Primary study
Ruikun Zhou, Ruying Pang, Xilu Zhang, Zhiping Wang, “Tool Life Prediction Using Swin-Fusion with Domain-Adversarial Transfer Learning,” *Electronics* 15(23), 5733 (2026). DOI: https://doi.org/10.3390/electronics15235733. Publisher page gives the article date as 2026-12-05; this is the online publication date used here, not inferred from the issue number. Open access under CC BY 4.0.

## Actual AI experiment
The proposed Dual-Branch Domain-Adversarial (DB-DA) model combines:
- a time-domain Transformer (128 hidden dimensions, 4 attention heads, 3 encoder layers);
- a time-frequency Swin Transformer branch operating on STFT maps;
- a soft-gated dual-branch fusion/regression head;
- three domain discriminators with gradient-reversal alignment at the time branch, frequency branch and fused representation.

Training: source-domain supervised pretraining for 8 epochs (AdamW, lr 7e-4), then 10 epochs of adaptation (lr 5e-4; batch 16; adversarial weight lambda=0.95). The model uses six shared channels [Fx,Fy,Fz,Vx,Vy,Vz]; PHM2010 AE-RMS and HMoTP Mz are excluded. PHM2010 signals are polyphase-FIR downsampled 50 kHz→5 kHz. HMoTP is already 5 kHz.

The target HMoTP protocol is transductive/online-style adaptation within each of three target tool records: the first chronological 85% of each tool record is exposed unlabeled for domain alignment; the final 15% is held out for evaluation. The reported mean target results across T1–T3 are RMSE 6.7872, MAE 3.6113 and R² 0.9802. This is not a leave-one-target-tool-out test: each target tool contributes unlabeled adaptation data before its later segment is tested. It therefore supports future-segment prediction after target-specific unlabeled adaptation, not zero-shot generalization to a completely unseen target tool.

## Data resources (old datasets; paper is new)
### D250 — HMoTP
- Official Mendeley Data record: https://data.mendeley.com/datasets/6j9gdnfffj/1
- DOI/version: 10.17632/6j9gdnfffj.1, Version 1, published 2024-02-16.
- Institution/contributors: Shandong University; Runqiong Wang, Qinghua Song, Yezhen Peng, Jing Qin, Zhanqiang Liu, Zhaojun Liu.
- License: CC BY 4.0 (explicit on the Mendeley record).
- Physical scope: high-speed milling of Ti–6Al–4V thin-walled parts; three tools, 100 cutting records per tool (300 cuts/CSV records); seven synchronized channels per cut: Fx, Fy, Fz, Mz, Vx, Vy, Vz; 5 kHz sampling. Wear values are supplied separately by tool.
- Dataset first-release date is 2024-02-16; do not conflate with the 2026 paper date.
- Official record offers “Download All”; the public metadata page does not expose a reliable aggregate byte count/file manifest in the rendered view. No size is guessed.
- Paper preprocessing: record-level chronological split before sliding windows; first 85% per target tool used unlabeled for adaptation, last 15% test. No cutting-file/raw-sample overlap across the boundary.

### PHM Society 2010 CNC milling challenge (source domain; old data)
- Official challenge page: https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/
- Original challenge announcement: 2010-05-18; data challenge records c1–c6.
- Official split: c1, c4, c6 are labeled training records; c2, c3, c5 are test records. Each record was described as approximately 300 cuts and roughly 800 MB compressed. Seven channels per cut: three forces, three vibrations, AE-RMS; 50 kHz/channel.
- Official page says data files are copyright PHM Society; no explicit CC or open redistribution license is stated there. Public access is not treated as permission to mirror. Use the official source and retain its attribution/terms.
- This is a 2010 dataset used as the source domain in a 2026 paper; the dataset is not newly released.

## Reproducibility and leakage audit
- Strong point: preprocessing and chronological split are performed at machining-file level before sliding-window segmentation; no raw samples or files cross train/test.
- Strong point: target-domain labels from the final 15% are stated to be used only for evaluation; target adaptation uses unlabeled preceding 85%.
- Important scope limitation: target test is later data from the same three HMoTP tools that are already represented in the unlabeled adaptation portion. It does not establish unseen-tool generalization. Authors themselves identify further tool-level holdout as future work.
- No complete training-code repository, frozen weights, seed list, or file-level split manifest was located in the publisher's data/code statement during this audit. Architecture and major training hyperparameters are described, but exact rerun equivalence is not established.
- Metric scale: normalized remaining flank-wear margin; RMSE/MAE are not micrometres. Do not compare them directly with wear-area pixel RMSE from unrelated turning studies.
- Paper CC BY 4.0 does not automatically relicense the PHM Society source data. HMoTP's own CC BY 4.0 license is independently stated by Mendeley.

## Data handling
No raw archive was downloaded, extracted, cleaned, mirrored or uploaded. No local SHA-256 was calculated. The official source links and exact published version identifiers are retained instead. No claims of binary verification are made.

## Decision
P266 qualifies as an actual AI experiment with accessible primary-source data and a clearly stated chronological, file-level target split. D250 is the HMoTP v1 data resource. PHM2010 is cited as an older source-domain resource but is not copied or assigned a new data identifier in this batch because the challenge page does not state an explicit open redistribution license.
