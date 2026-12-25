# Evidence and reproducibility audit: SafeRobo

## Bibliographic identity and date
- Title: *SafeRobo: Real-World Data for Training Generalist Robots in Safe Manipulation*
- Authors: Pengteng Li, Ruxue Wen, Xijie Wang, Xiqin Zhou, Dong Fan, Bowen Sun, Mingyang Yang, Hui Xiong.
- First public version: 2026-12-21 16:27 UTC, arXiv:2612.35137 v1.
- DOI: no separate publisher DOI verified; cite the arXiv identifier/landing page.
- Do not confuse the current arXiv posting date with a later journal issue date.

## Data description reported by the paper
- 500 hours; 38,148 complete trajectories; 14,924 unique instructions.
- Four platforms: AGIBOT G1, AgileX Cobot Magic, Galaxea R1 Lite, Galaxea R1 Pro.
- 45 tasks across three risk settings: bare-hand interference, hand-held-object interference, non-target obstacle avoidance.
- Paper Table 1 contrasts 45 tasks, 500.00 h, 38,148 episodes.
- These are paper-reported counts. The audit has not independently downloaded the archive or inspected its files.
- Dataset version, downloadable data endpoint, file-level manifest, and dataset-specific licence: **not verified**.

## Actual AI experiments
Continued pretraining (CPT) followed by task-specific post-training is tested on VLA/WAM systems, including pi0, pi0.5, LingBot-VLA 2.0, Fast-WAM, and QSafe. Real-robot evaluation covers five tabletop tasks, matched layouts/interference schedules, randomized initial object positions, and unseen intrusion locations/timings/hand poses. Simulation evaluation uses LIBERO-Safety, RoboTwin 2.0 clean-to-randomized, and LIBERO-Pro.

Selected real-robot results (CPT vs no CPT):
- pi0.5: General SR 76.00→92.00%; Safety SR 3.33→30.00%; Safety PSR 29.33→53.67%.
- pi0: composite task Avg 38.18→40.13%; Safety SR 3.33→10.00%.
- Across four models in the behavioural analysis, mean SRC gains are +25.98 to +39.88 percentage points; mean penalized SRL decreases by 4.89 to 7.00 seconds.
- pi0.5 mean recovery rate rises 55.12→77.69%; its task-specific RR reaches 100% across the five listed tasks in the CPT condition.
- Cross-embodiment pot-opening experiment: adding 150 safety demonstrations from AGIBOT G1 to 200 general target-task demonstrations raises Safety SR 0→20%, Safety PSR 16→48%, SRC 28→68%, and RR 36→68%.

Metrics are not interchangeable: SR/PSR are task/episode-level; SRC is event-level; SRL is penalized response latency; RR is post-disturbance recovery. Reported changes are absolute percentage-point differences, not relative percentages.

## Split, leakage, and validity
- The five real-robot evaluation tasks are stated not to have been collected for SafeRobo, and initial object positions are randomized.
- Interference locations, timing, hand poses, and tabletop layouts are unseen in the real-robot evaluation, but interference still occurs at predefined task stages and schedules/gestures are matched across models.
- Cross-embodiment transfer uses a separate explicitly described 150-demo source-platform intervention; do not generalize this single task result to arbitrary embodiments.
- The paper reports data-scale and platform-diversity studies, but the complete data manifest and episode-level split file were not independently inspected here.
- Reproduction requires the CPT corpus, model checkpoints, training configuration, robot/platform setup, safety-event protocol, and evaluator definitions. The paper reports 128 Ascend 910C devices for CPT and downstream post-training on 8 NVIDIA H20 GPUs or 16 Ascend 910C devices.
- Public data availability and data licence remain unverified; the paper alone is insufficient to authorize redistribution.

## Decision
High-priority candidate. Do not assign P/D identifiers or place in the formal main list until the authors provide a verifiable dataset URL, versioned manifest, data licence, and sufficient split/protocol details. No data payload was copied.
