# 2026-12-10 20:19 — Cross-domain research audit

## Decision
No new formal paper/dataset IDs and no core-index edits this run. The strongest new leads fail at least one explicit admission condition (public raw-data access, license, or a documented AI experiment tied to the released data). Existing P245/D459 were verified in the current index and not duplicated.

## AI × mechatronics: BLDC_LSEC_Dataset_v1 — high-priority raw-data lead, not yet a main-list entry
- Official record: https://data.mendeley.com/datasets/gphc6wy6p5/1
- DOI/version/date: 10.17632/gphc6wy6p5.1, v1, published 2026-12-01.
- 192 experimental runs across uncoupled duty-command, generator-coupled duty-command, and PI speed-control campaigns; 7.61 GB ZIP.
- Measurements: controller time series, independent quadrature encoder, gate/Hall/fault digital transitions and quality/validation metadata.
- License: CC BY 4.0.
- Reproducibility: README/run_index/data_dictionary; join msp.csv and pi.csv on run_id + sample_index; encoder speed from signed 32-bit count travel at 4,000 counts/rev; digital Saleae CSV is gzip-compressed and should be streamed; per-file SHA-256 manifest and catalog checksum. Companion scripts at https://doi.org/10.5281/zenodo.24649878 regenerate summary metrics/figures and verify checksums.
- Admission failure: the data release provides reproducible signal-analysis scripts, but the official record does not document an AI model experiment, supervised target, benchmark split, or ML evaluation tied to v1. Do not infer an AI experiment merely from the signal-processing category. Candidate for a new, explicitly self-authored benchmark after data retrieval and a run-grouped baseline study.
- Leakage plan if benchmarked: split by physical run/campaign, not rows or overlapping windows; report campaign-held-out and bus-voltage/command/load-held-out tests separately.

## AI × robotics / precision assembly: FINEST
- Paper: arXiv:2612.04960 v1, first submitted 2026-12-03. https://arxiv.org/abs/2612.04960
- Project page: https://awilekong.github.io/FINEST-Paper/
- Actual AI experiments: ACT, Diffusion Policy, π0.5, ViTacFormer and RDP; simulation across task geometries and 0.01–2.0 mm clearances. Exploratory demonstrations raise ten-task average success from 10.3–15.5% to 68.1–77.7%. Wrist force/torque feedback adds 5–11 percentage points with exploratory demonstrations and reduces tail contact force/torque by 25.5%/48.4%.
- Real validation: Flexiv Rizon 4s + six-axis wrist F/T sensor; Triangle, Type-C, Peg-Gear; 20 trials/task/configuration. Exploratory demonstrations + F/T achieve 70%, 80%, 50%, unweighted mean 66.7%, versus direct demonstrations without F/T 16.7%.
- Dataset admission failure: official project page explicitly says “Dataset Coming soon”; no public raw demonstration package or dataset license currently verifiable. Code/docs are linked, but they are not a substitute for the demonstration corpus. Therefore no D ID and no claim of raw-data availability.
- Protocol caveat: insertion-only evaluation starts with part already grasped and end-effector initialized above target; results do not cover grasp/transport. Real-world validation is three tasks on one robot platform, 20 trials each.

## AI × robotics / humanoids: Humanoid World
- Paper: arXiv:2612.11498 v1, submitted 2026-12-07. https://arxiv.org/abs/2612.11498
- Official project page: https://humanoidworld.github.io/
- Scale: 50 reconstructed real scenes, 1,000 physically validated assets, 100 tasks, Unitree G1 and H2; real-to-sim reconstruction metrics PSNR 25.74, SSIM 0.92, LPIPS 0.18.
- Actual experiments: representative imitation policies, VLA and world-action models; within-scene/cross-scene/sim-to-real evaluation. Paper reports zero-shot transfer to foundational interaction on real Unitree G1, while long-horizon tasks require few-shot real-demo fine-tuning.
- Admission failure: project page currently says code “Soon”; no accessible dataset archive or license identified. The 50-scene/1K-asset counts describe benchmark scope, not a downloadable dataset. No D ID.

## AI × smart manufacturing: CrossSysMfg
- DataCite/Zenodo DOI: 10.5281/zenodo.24634443, published 2026-11-28. Official record discovery: https://doi.org/10.5281/zenodo.24634443
- Synthetic ERP/MES/QMS/machine-controller records for a simulated two-stage plant; 10.8 million records, 67,500 jobs, 45 seeds, 27 injected fault scenarios; record-level labels, full ground truth, fixed train/dev/test splits, generator and validation code.
- All data synthetic; no plant records used.
- Admission failure: the current authoritative record establishes dataset structure and deterministic splits, but the evidence retrieved this run did not establish a paper with actual AI model results on the dataset, nor a verified license field. Not admitted to the main list. It is a strong candidate for an independently implemented baseline suite once the Zenodo files and license are checked.
- Generalization caveat: fully synthetic records cannot establish deployment validity on real ERP/MES/QMS/controller integrations.

## AI × mechanical
- Rechecked the 7,000-signal mechanical transmission dataset paper (Scientific Data, published 2026-09-14; DOI 10.1038/s41597-026-07435-5). It explicitly reports statistical-feature and deep-autoencoder unsupervised baselines, but no newly discovered version/update this run; the dataset’s release/license provenance still requires a separate first-party audit before mirroring. https://www.nature.com/articles/s41597-026-07435-5
- Rechecked the recent few-shot rotating-machinery paper (Scientific Reports, published 2026-11-25; DOI 10.1038/s41598-026-82087-4). Its article license is CC BY-NC-ND 4.0, not a license for redistribution of the underlying CWRU/SEU or private wind-farm source data. No new data release verified. https://www.nature.com/articles/s41598-026-82087-4

## Current index reconciliation
The repository's current papers.csv and datasets.csv already contain P245 and D459 (ABC-130K). No duplicate record was added. Existing BLDC candidate appears in the README as a prior lead; this run adds no contrary facts, only confirms the official record and exact reproduction details. FINEST, Humanoid World and CrossSysMfg were not found in the existing core index during this check, but remain candidates, not formal records.

## Data handling
No data package was downloaded, extracted, cleaned, mirrored, or hashed in this run. BLDC is 7.61 GB; no partial sample was created. No checksum is claimed.
