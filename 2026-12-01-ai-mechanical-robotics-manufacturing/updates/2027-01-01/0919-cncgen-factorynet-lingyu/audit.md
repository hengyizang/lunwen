# 2027-01-01 09:19 — CNC/CAM planning, FactoryNet release-state, and LingYu v1.1 audit

## Executive decision
No new P/D identifier is assigned in this batch. The strongest CNC-generation candidate, CNCGEN, reports unusually strong results on 800 held-out real CNC records, but the public paper text located in this audit does not identify an official downloadable raw-data landing page or data license. It therefore fails the required accessible-data-and-license gate for the main list. MachinePlan-10K is openly downloadable under CC BY 4.0, but its paper reports a dataset and hackathon use rather than a reproducible model benchmark with quantified AI results. LingYu v1.1.0 is a substantial new real-robot dataset release, but its release announcement provides no actual trained-policy benchmark results. FactoryNet is already covered by D143; this batch records a material current-card discrepancy rather than creating a duplicate dataset entry.

## 1. CNCGEN — high-value candidate, not yet main-list eligible
Paper: *CNCGEN: A Dataset and Framework for Machining Process Planning and Toolpath Generation from B-rep Models*.
arXiv: 2609.39738 v1; first submitted 2026-09-30. No journal DOI was verified in this run.
Official paper: https://arxiv.org/abs/2609.39738

- Dataset reported: approximately 50,000 geometrically verified synthetic machining flows plus 800 independently collected, expert-verified real CNC records.
- Task: jointly predict manufacturing objects, operation sequence, tool selection/parameters, continuous toolpaths, evolving in-process stock state, and material-removal outcomes for three-axis machining.
- Synthetic split: deterministic 90/5/5, membership by hash of sample ID.
- Real evaluation: all 800 records held out exclusively from training, validation, model selection and fine-tuning.
- Physical data sources described: Haas Mini Mill, Haas VF-2 and Tormach 770M; more than 2,000 candidate records screened by 50 CNC-domain experts.
- Synthetic test: CNCGEN Removal F1 0.9016 vs adapted CNC-Net+Pred-MRP 0.2318; IoU 0.9525 vs 0.7144; residual 0.0431 vs 0.6032.
- Real held-out test: CNCGEN Removal F1 0.8126 vs 0.1170; IoU 0.9274 vs 0.6275; residual 0.1845 vs 0.7268. No fine-tuning on real records.
- Ablation: removing state-aware toolpaths leaves sequence exact match nearly unchanged (0.8290 to 0.8260) but reduces Removal F1 from 0.9016 to 0.3113, showing why geometry/stock-state evaluation matters.
- Limits: 4 mm occupancy grid and 8,192 sampled surface points; metrics do not establish machining tolerance or surface finish. No cutting-force, wear or chatter validation. Narrow features and overlapping pockets remain failure cases.

Eligibility blocker: the paper text and supplementary material retrieved here do not provide a verified official public dataset URL, immutable data release version, or data license for the 50k/800 records. Do not infer that the paper's availability in arXiv means the underlying dataset is open. Keep as candidate pending author/official repository confirmation.

## 2. MachinePlan-10K — public dataset, but AI experiment gate not met
Paper: *MachinePlan-10K: A BRep-Based Synthetic Dataset for Machining Process Planning with Tool-Aware Feature Sampling*.
arXiv: 2612.25209 v1, first submitted 2026-10-15.
Dataset DOI: https://doi.org/10.5281/zenodo.21653081
Paper: https://arxiv.org/abs/2612.25209

- 10,000 unique validated B-rep parts; 2.5-axis planar CNC machining; STEP/B-rep, rendered views, process plans, IPW snapshots, tools, machining times and toolpaths.
- 91,702 operation labels: 53,075 hole-making, 20,067 contour milling, 18,560 planar milling.
- 10,000 retained from 11,416 generated candidates (87.6%); validation checks include >99% material removal and final IPW/CAD IoU >0.999 for retained cases.
- Zenodo record v1 created 2026-07-29; record page showed files embargoed in the retrieved snapshot, with scheduled availability 2026-08-13. NLM catalog identifies CC BY 4.0.
- Authors report use in an ASME IDETC-CIE 2026 hackathon for sequence prediction, IPW prediction, tool selection and toolpath prediction, but do not report a reproducible AI model benchmark with quantitative results in the paper.

Decision: retain as a promising openly licensed dataset candidate, not a main-list item until a paper or official benchmark supplies actual model/task/evaluation results. Entirely synthetic, one valid sequence per part, top-face features only, and no real material/machine variation.

## 3. LingYu Real-World Robotics Dataset v1.1.0 — new release, no benchmark yet
Official HF dataset card: https://huggingface.co/datasets/LingYu-Robotics/lingyu-realworld-robotics-dataset
Official release note: https://huggingface.co/blog/LingYu-Robotics/lingyu-real-world-robotics-dataset-v110-47-tasks

- Release 2 / v1.1.0, dataset information update dated 2026-12-30.
- 53.05 hours, 2,683 episodes, 47 tasks, seven application scenarios, single LingYu TA2 wheeled dual-arm platform (2 × 7 DoF).
- Native MCAP retains independent original stream rates: stereo video 45 Hz, VR controller inputs 77 Hz, arm joint commands 200 Hz; nanosecond timestamps. 430 GB repository size.
- License: CC BY-NC-SA 4.0.
- Release 1 v1.0.0 remains a separate release: 139.4 h / 13,263 episodes / 22 subsets / LeRobot v2.1 / approximately 9.16 TB. Release 2 totals must not be added to Release 1 because the data are separate.
- Release 2 includes 26 continuous long-horizon demonstrations across two long-horizon tasks, plus broader task coverage.

Decision: important new dataset release candidate, but not a main-list entry under the strict current rule because the release note describes intended imitation-learning uses without reporting an actual trained-policy experiment, benchmark split, or quantitative model evaluation. No data files downloaded or redistributed. The supermarket operational recordings described separately remain gated and are not part of this release.

## 4. FactoryNet — current snapshot discrepancy; existing D143 retained
Paper: arXiv 2605.09081, first submitted 2026-05-09; current paper text describes 56,591 executions and 113M logged timesteps across 7 embodiments.
Official HF card: https://huggingface.co/datasets/Forgis/FactoryNet

Current HF card labels its dataset card v4 and reports 56,591 episodes in the paper composition, but its actual current dataset viewer exposes 40,592,518 rows and 25.6 GB. The card explicitly says the current snapshot still carries an earlier Isaac Sim 4.5.0 synthetic campaign and not the paper's five-arm Isaac Sim 5.1 / Isaac Lab 2.3 campaign of 41,744 episodes; that later campaign was being uploaded during review. The current snapshot says every real subset is final and matches the paper, while the synthetic subset is not yet the full paper campaign.

Paper composition: 8,863 real UR3 lab episodes; 1,799 real KUKA KR10; 2,122 voraus-AD; 2,045 AURSAD; 18 UMich CNC; 41,744 synthetic episodes; total 56,591 episodes / 113M timesteps, plus 1,553 real counterfactual episodes.

AI evidence: S-E-F-C MLP on 24 channels reaches 83.2% mean AUROC on voraus-AD; role ablation reaches 94.8 ± 0.3 AUROC for Setpoint→Feedback torque on the official split (5 seeds), while the reported 18→6 Setpoint→Effort configuration reaches 82.8 ± 0.6. MiniRocket + ridge transfer experiments show phase structure transfers better than fault signatures; uncalibrated simulation-to-real fault transfer fails. Real test sets are single sessions because program/day/speed override partly predict fault labels. One calibrated UR3 payload-fault case is not a general transfer result.

Subset licensing is heterogeneous: novel lab and synthetic data MIT; voraus-AD CC BY-NC-SA 4.0; AURSAD CC BY 4.0; UMich CNC follows its source terms. Do not apply one license to the whole corpus. Existing D143 already records the paper/snapshot discrepancy; no new D ID or P ID assigned here.

## 5. Other surfaced research
- STEP-NC LLM harness paper (arXiv 2612.24264, first submitted 2026-12-15): 1,245 automatically scored questions over 24 machining tasks, 4 CNC systems, 580 planned/388 executed workingsteps, 1,013.5 min and ~14.57M signal samples. Qwen-plus harness 97.5% vs reimplemented CNC-Talks 27.1%; five LLMs all >92%. But authors explicitly state the production machining data cannot be shared publicly; benchmark generator, harness/tool code and run traces are available from corresponding author on reasonable request. Therefore candidate only, not main list.
- Kaneko & Li, *Prediction of tool-path and cycle time errors of CNC machining using a transformer-based deep learning model*, DOI 10.1016/j.rineng.2026.112872, Results in Engineering 32 (Dec 2026): Transformer trained on real CNC runs, evaluated on six G-code sets, reports ±1 μm tool-path and ±1 ms cycle-time prediction accuracy vs Bi-LSTM. Public full text is available via Okayama University repository; no publicly accessible raw data or data license was verified. Candidate only.

## Reproducibility and redistribution
No raw dataset was downloaded, extracted, cleaned, or rehosted in this batch. No local SHA-256 values were computed. No new dataset or paper ID is assigned. Existing D143 is retained; this note documents current public-source discrepancies and candidates without promoting inaccessible or unlicensed data.
