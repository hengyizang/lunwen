# WAAM additive manufacturing research audit — 2026-12-24

## 1. LAVA-WAAM — dataset + 2026 peer-reviewed evaluation
- Dataset DOI: https://doi.org/10.5281/zenodo.15699620
- Dataset release: 2025-06-19, v1; Zenodo; 93.0 GB ZIP; Zenodo MD5: c00b9002267ded1f0b4a183ff3754f57.
- Authors: Przemysław Bartosik, Pablo Eugui, Thomas Kopf, Tomasz Michno, Nicholas Baraghini, Pauline Meyer-Heye; Austrian Institute of Technology.
- Data: 7.8 hours densely annotated video; 15 deposition sessions; image/mask subsets organized by experiment, session and build geometry (wall, flat, cylinder, trophy-shaped).
- Dataset license: CC BY-NC-SA 4.0 per official project repository. Non-commercial and ShareAlike conditions apply; do not mirror the 93 GB archive here.
- 2026 evaluation paper: “Visual Monitoring and Validation of Wire Arc Additive Manufacturing Deposition Using Deep Learning Under Low-Contrast Conditions”, IEEE Transactions on Automation Science and Engineering 23 (2026), 16206–16222, DOI https://doi.org/10.1109/TASE.2026.3729851.
- Method: temporal layer-mask propagation plus adaptive local geometric analysis; separates the uppermost deposited layer from underlying weld seam. Bead-width estimates compared with post-build 3D scans; reported RMSE approximately 0.12 mm.
- Reproducibility: official Zenodo dataset and project code public. Repository provides inference/VOS benchmark instructions. No local copy or checksum generated.
- Leakage caution: 15 deposition sessions are natural grouping units. Frame-random splits can leak adjacent frames and nearly identical build conditions. Prefer leave-one-session/build-out validation; verify exact paper split before reproducing headline metrics.
- Status: high-quality dataset-paper pair. Dataset predates 2026 paper; keep dates distinct. Candidate entry pending detailed split audit.

## 2. SS410 CMT-WAAM — 50-run experimental table extracted
- Paper DOI: https://doi.org/10.1007/s00170-026-18086-6; first online 2026-04-18.
- Article: “Machine learning informed additive manufacturing of stainless steel 410 using cold metal transfer-based metal inert gas welding”, International Journal of Advanced Manufacturing Technology 144 (2026), 3875–3892.
- Authors: Swati Singh, Amritbir Singh, Shiva Sekar, Rajab Alsayegh, Shrikrishna Nandkishor Joshi, Saurav Goel.
- Unit: 50 experimentally deposited single beads, not 50 independent production batches or finished parts.
- Predictors: wire feed rate (mm/min), deposition rate/travel speed (mm/min), current (A), voltage (V). Target: bead aspect ratio; average width/height also transcribed.
- Models: multiple regression, Random Forest, XGBoost, Extra Trees, CatBoost Regressor. Paper reports CatBoost best; standard deviation 0.042.
- Split: random 80:20 train/test plus five-fold CV on full dataset; randomized search/Bayesian tuning. Exact seed and grouped/chronological holdout not established.
- Caveats: wire feed/current correlation 0.98; wire feed/voltage correlation 0.99 due to synergic CMT control. With 50 runs, random split and full-data CV may be optimistic; no independent machine/material-lot holdout reported.
- Extraction: Table 2 runs 1–50 transcribed into ss410_waam_50_bead_runs.csv. Column names normalized; numeric values retained as printed. No synthetic rows.
- License: article full text CC BY 4.0 per authors' institutional portal. CSV is a factual transcription with attribution; this does not imply access to unreported raw sensor traces.
- SHA-256: f5c7f059bd9d17b8b50bc33a62fc4ab1efd41d40335bb02a090da3659329db20; size 1,916 bytes; 50 data rows + header.

## 3. AI-Hub Welding Robot Action Generation Data — access-limited candidate
- Official entry: https://www.aihub.or.kr/aihubdata/data/view.do?aihubDataSe=data&dataSetSn=71939
- Built 2025; final release v1.1 dated 2026-06-30 (v1.0 beta 2026-06-10).
- Official page reports 44.59 GB; 1,501 RGB-D sets, 13,509 RGB and 13,509 depth images, 1,501 PCDs, 1,501 2D weld-region labels and 1,501 3D segmentation labels.
- Tasks/models: YOLOv12 for tack/main weld-region detection; PointNeXt for point-cloud segmentation. Page states 8:1:1 split and target thresholds AP >=65, IoU >=65, RMSE <=5 mm. These are target/acceptance thresholds, not confirmed achieved scores.
- Access: only Korean nationals may apply. No explicit data redistribution license was visible on the entry page. Do not mirror or redistribute without authorization.
- Status: valuable access- and license-blocked candidate; no formal downloadable-data status.

## Delivery policy
No 93 GB archive or AI-Hub data copied. Only the small CC BY 4.0 article-table transcription is included. Core index and formal P/D numbering remain unchanged pending split/licence/access verification.
