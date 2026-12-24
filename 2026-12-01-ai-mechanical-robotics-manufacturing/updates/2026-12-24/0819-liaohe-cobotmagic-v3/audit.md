# Liaohe-CobotMagic-PnP v3 candidate audit

Audit date: 2026-12-24 (Asia/Shanghai)
Status: candidate only; no P/D identifiers assigned.

## Identity and chronology
- Work: Chen et al., “Liaohe-CobotMagic-PnP: An Imitation Learning Dataset of Intelligent Robot for Industrial Applications”.
- arXiv identifier: 2509.23111; DOI: 10.48550/arXiv.2509.23111.
- v1 first submitted: 2025-09-27.
- v2 revised: 2026-12-02.
- v3 revised: 2026-12-03.
- Do not describe this as a newly first-published December 2026 paper. The substantive current update is v3 and its expanded/clarified model-validation text.
- Accepted to IAI 2025 is stated in the arXiv comments; the inspected record is still an arXiv preprint, not a verified proceedings DOI.

## Data described by the paper
- The paper reports 2,320 multimodal samples.
- Modalities include RGB/depth imagery, six-axis force sensing, robot joint states/actions and ROS timestamps.
- One RGB stream is described as 640×480 at 30 fps. The four master/puppet joint-state topics are reported at mean 5.00 ms intervals in the displayed one-second sample; color camera intervals are substantially slower and variable (roughly 40.50–45.63 ms in Table III).
- 432 failure instances are annotated with timestamps.
- The selected task table accounts for 2,170 samples, leaving 150 samples not itemized in that table. Do not silently treat the listed table as a full inventory.
- The described platform is an AgileX Cobot Magic dual-arm system in a customized industrial simulation/test platform; the paper mixes hardware acquisition/ROS timing checks with task-model validation. It should not be presented as an independently validated production-line deployment.
- The paper's stated disturbance design includes 300–750 lx factory lighting, ±0.5 mm motion-platform displacement, and distractors with >85% geometric similarity.

## Actual AI experiments
- ACT (Action Chunking with Transformers) and π0 are explicitly reported.
- The abstract/body states ACT success exceeds 60% on tasks with dynamic disturbances and π0 exceeds 40%.
- Figure 10 provides approximate per-task success rates for six placement tasks: ACT about 67, 63, 62, 69, 73, 61%; π0 about 56, 55, 57, 42, 53, 55%. These are chart-read approximations, not a tabulated exact result.
- The paper does not clearly report trial counts per condition, train/validation/test partition, seeds, confidence intervals, training steps, or full configuration. Thus the results establish that AI policy experiments were performed, but are not yet independently reproducible to the user's main-list standard.
- The paper mentions a longest task containing 160K substeps for π0, but the relationship between this count, the 2,320 sample inventory and the actual split is not sufficiently specified.

## Access and licensing
- The paper points to ModelScope at the URL written in v3 as https://modelscope.cn/datasets/Liaoh_LAB/Liaohe-CobotMagic-PnP (note the exact spelling in the paper).
- The current ModelScope page could not be independently read in this audit. Therefore current file listing, download accessibility, immutable revision, byte size and dataset-specific licence are unverified.
- The arXiv metadata's CC BY 4.0 applies to the preprint metadata/document licence context; it must not be assumed to grant redistribution rights for the separate dataset.
- No raw files were downloaded, extracted, cleaned, mirrored or checksummed. No SHA-256 is claimed.

## Leakage and validity risks
- No fixed split manifest or split unit is described in the inspected paper. Random sample/window splitting could leak repeated scenes, object placements, lighting configurations, and near-duplicate trajectories.
- A defensible reproduction should split by complete trial/recording session and, for stronger generalization, hold out object geometry, distractor families, lighting regime and motion-disturbance seeds.
- The ROS timing statistics are from a short displayed sample (four joint topics report 196–203 messages over about one second); they do not by themselves validate synchronization across the entire dataset.
- The reported success rates lack enough protocol detail to infer robust generalization or compare directly with other robot benchmarks.

## Admission decision
Retain as a candidate audit only. It passes the minimum “actual AI experiment + dataset described + public official entry named” screen, but does not yet pass the strict main-list gate because dataset-specific licence/current downloadable artifact and reproducible split/trial protocol are not verified. No P/D IDs and no core-index change.
