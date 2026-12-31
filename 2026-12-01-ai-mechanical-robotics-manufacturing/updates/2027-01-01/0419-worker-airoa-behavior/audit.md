# Research delta — 2027-01-01 04:19 Asia/Shanghai

## Executive decision

This run found one high-quality manufacturing-motion benchmark, one major bimanual robot dataset/model release with non-redistribution terms, and one newly submitted humanoid simulation benchmark. No raw dataset was mirrored: two sources have unresolved or restrictive dataset terms, and the AIRoA terms expressly prohibit redistribution without prior written approval.

## A. A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition

- Paper: Andrea Sbaragli and Matteo Nardello, *Sensors* 26(20), 6665.
- First online publication: 2026-10-21 (received 2026-09-21; accepted 2026-10-19).
- DOI: https://doi.org/10.3390/s26206665
- Data record: https://doi.org/10.5281/zenodo.23266446 (Zenodo page/API could not be independently opened in this run; record identifier is confirmed by the publisher's data availability statement).
- Publisher article license: CC BY. **Do not assume this automatically licenses every underlying dataset file**; the Zenodo record's own license metadata still needs direct verification.
- Gross WAR: 814,065 RTLS positioning samples; eight production setups, each repeated twice; more than 40 workers. LSTM micro-F1 86%, Random Forest 82%, Industrial DBSCAN 87%.
- Fine Assembly WAR: about 7 hours, >1 million sensor samples, 50 complete pump assemblies, three workers; two IMUs at 52 Hz plus RFID smart glove. SqueezeNet F1 85.2%, ResNet 84.3%, Transformer 82.0%.
- Reproduction: exact GrossSplit.xlsx and Fine range.xlsx/DataSplit.txt are reported in the dataset repository. Gross split 70/15/15 by recording day/setup/operator, with two documented exceptions split by operator; same operator time series do not cross subsets. Fine split uses complete days 1–3 train, day 4 validation, day 5 test; Participant 3 windows are randomly assigned by repetition.
- Leakage caveat: sliding windows overlap by 50% for the Transformer. The paper says split occurs before feature extraction, which is appropriate. The Participant 3 random repetition split can still permit within-person/session correlation; do not interpret this as unseen-worker generalization. The paper explicitly says unseen layouts/workers need dedicated evaluation.
- Decision: strong main-list candidate for human-centric smart manufacturing, but keep dataset redistribution status **unverified** until Zenodo metadata/license is directly read. No data downloaded or rehosted.

## B. AIRoA-0 / YUBI A0 16k

- Paper: *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*.
- arXiv: 2611.03815v1; submitted 2026-11-02. DOI: https://doi.org/10.48550/arXiv.2611.03815 (arXiv-issued DOI; registration status noted by arXiv).
- Dataset announcement: 2026-12-14. Hugging Face collection: https://huggingface.co/collections/airoa-org/yubi-a0-16k
- Data: 16,151 hours; ~10.65 million subtask segments; ~1.74 billion timesteps at 30 Hz; two wrist RGB cameras; gripper pose/opening-width actions; task/subtask language; LeRobot v3.0, five parts.
- Experiment: A-0 evaluated on ten bimanual tasks, 15 trials each, at a site with no training data collection. Mean reported success 78%, versus 27% for strongest of four VLA baselines post-trained on the same task demonstrations. Held-out pretraining-data scaling experiment reports lower action prediction error with more pretraining data. Demonstrated across Franka, TX-G2, OpenArm and UR platforms; the ten-task table is specifically the Franka evaluation.
- Access/license: Hugging Face gated acceptance of AIRoA Dataset Terms D-01 v1 (effective 2026-10-07) and applicable Data Sharing Provisions (Philippines, effective 2026-12-11). Commercial and noncommercial use is allowed for the accepting user/entity; license is revocable, nontransferable and nonsublicensable. Redistribution of dataset and derived datasets is prohibited absent AIRoA prior written approval. The Japanese terms control.
- Decision: eligible for research-use tracking with explicit gated custom terms; **not redistributable**. No files copied. For replication, acceptance and institutional scope must be reviewed by the user; do not share access across collaborators by assuming group coverage.

## C. BEHAVIOR Humanoid

- Paper: *BEHAVIOR Humanoid: A Large-scale Loco-manipulation Simulation Benchmark for Whole-body Intelligence*.
- arXiv: 2612.44088v1, first submitted 2026-12-28 01:29 UTC. arXiv DOI: https://doi.org/10.48550/arXiv.2612.44088.
- Project: http://behavior-humanoid.stanford.edu/
- Benchmark: 50 multi-stage tasks across five scenes; 200 teleoperated SONIC whole-body-controller demonstrations per task; ~160.5 hours.
- Experiments: state-of-the-art visuomotor policies; multi-task demonstrations improve mean success over single-task training, but best policy completes only about one-third of trials. Reported fragility under unseen objects, textures, lighting and sim-to-real transfer; agentic policy also rarely succeeds.
- Decision: high-value new humanoid benchmark candidate. Public project/source availability is stated, but a stable data version, exact dataset license and detailed evaluation split were not confirmed in this run. Keep outside the fully verified main list pending those checks.

## Exclusions / corrections

- Liaohe-CobotMagic-PnP: arXiv ID 2509.23111 has an original arXiv submission date of 2025-09-27, despite some secondary index pages displaying a 2026-12-03 publication/update date. Treat Dec 2026 as an index/update event unless a new arXiv version history establishes otherwise. Abstract alone did not expose enough benchmark metrics, data scale and split details to qualify.
- AIRoA YUBI data must not be copied into this repository because its terms prohibit redistribution absent written permission.
- No dataset payload downloaded, cleaned, or hashed in this run; no SHA-256 is claimed.

## Next verification targets

1. Read Zenodo record 23266446 metadata directly and confirm dataset license, files, version and checksums.
2. Obtain BEHAVIOR Humanoid release metadata and license, then inspect per-task split and policy evaluation protocol.
3. Confirm whether the AIRoA terms' Philippines-specific data-sharing provisions apply to the user's intended access/use jurisdiction before any access request.
