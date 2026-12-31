# AIRoA-0 / YUBI A0 16k — release and evaluation audit

**Audit date:** 2026-12-31 11:19 Asia/Shanghai  
**Record:** P266 (new research / newly public corpus); no D-number because redistribution is prohibited.  
**Primary direction:** AI × robotics / bimanual manipulation / robot-free data collection.

## Research identity and chronology

- Yueh-Hua Wu et al., *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*.
- arXiv:2611.03815 v1; first submitted 2026-11-02. This is a technical report/preprint, not a journal publication.
- The dataset collection was publicly announced on 2026-12-14 as five LeRobot v3.0 parts. Dataset publication date is therefore distinct from the paper date.
- The technical report and project page describe the system as trained on 16,151 hours of YUBI handheld bimanual demonstrations; no robot teleoperation, RL, or on-robot corrections are used in pretraining.

## Dataset scope and release

Official collection: https://huggingface.co/collections/airoa-org/yubi-a0-16k

Five shards, individually gated and each requiring a separate acceptance of terms:

| Part | Episodes (approx.) | Duration |
|---|---:|---:|
| 01 | 3,089,390 | 6,588.1 h |
| 02 | 1,672,464 | 2,075.4 h |
| 03 | 961,059 | 2,013.2 h |
| 04 | ~1.94M | 3,935 h |
| 05 | ~588k | 1,540 h |
| Total | ~8.25M | 16,151 h |

The official release announcement reports ~10.65M subtask segments (mean 5.5 s), ~1.74 billion timesteps at 30 Hz, two wrist-camera video streams, per-gripper pose/opening-width actions, and task- and subtask-level language. The per-part HF cards report LeRobot v3.0 and 480×640 RGB H.264 wrist views. Do not confuse episode count, subtask-segment count, and timestep count.

Part 03 had a schema harmonization patch merged on/around 2026-12-16: four sin/cos joint-state features were added so the part aligns with the 78-feature schema of parts 01, 04 and 05. The discussion says only data/meta changed and existing columns, episodes, frames and videos were unchanged. Preserve the pre-patch 74-feature metadata as historical state; re-fetch the current card/manifest before reproducing. The displayed part-03 card search result still reported 74 features, so the card and merged patch need a final live manifest check before assuming all five parts are identical.

## Actual AI experiments

A-0 is a bimanual vision-language-action manipulation system initialized from π0.5. The report describes visual-budget gating over the two wrist views, language at task and subtask levels, task-stage prediction, recent-motion memory, and streaming action generation.

1. **Real-robot task evaluation:** on a Franka at a site not represented in training collection, ten bimanual tasks, 15 trials per task. A-0 averages 78% success, versus 14–27% for four other VLA models post-trained on the same task demonstrations. The metric grants partial credit when a task is partly completed. The four baselines were each searched over multiple action horizons, frequencies and 60k/80k/100k update settings; A-0 uses one post-training recipe across tasks. This is not a perfectly matched hyperparameter-budget comparison.
2. **Data scaling:** same model pre-trained on 6.25%, 12.5%, 25%, 50%, and 100% of the corpus using the full-run batch size and schedule. Checkpoints at 100,000 steps are post-trained on the same 16 task sets, whose demonstrations were excluded from each pretraining share. Held-out action-prediction loss decreases with more pretraining hours and follows a reported power-law trend. The project page's rendered formula omits some numeric text in the browser extraction; do not invent a scaling exponent.
3. **Cross-embodiment demonstrations:** the same gripper/camera interface and weights are shown on Franka, TX-G2, OpenArm and UR. The headline 78% quantitative table is specifically the Franka ten-task evaluation; demonstrations on the other platforms should not be represented as equivalent ten-task statistical evaluations.

## Split, leakage and reproducibility cautions

- The paper reports held-out demonstrations for pretraining loss and 16 post-training task sets excluded from pretraining. The public material inspected here does not provide a complete immutable episode-level manifest or a clearly documented collector/site/task-grouped train/validation/test partition.
- The Franka evaluation site is described as unseen during data collection. This is useful site-level evidence, but it does not by itself prove all task/object/operator semantics are unseen.
- For independent replication, group by collector/session, physical site, task family and object instance before splitting; keep all segments and frames from one source demonstration in one partition. Do not randomly split frames or 5.5-second subtask segments.
- Report both task success and partial-progress scoring, and publish per-task counts, seeds, confidence intervals and complete evaluation logs. The report gives 15 trials per task, a small sample for precise success-rate claims.

## Terms, access and redistribution

This is **not an OSI/Creative Commons open-data licence**. Access requires Hugging Face login and acceptance of AIRoA Dataset Terms of Use D-01 v1 (effective 2026-10-07) plus Data Sharing Provisions (Philippines) v1 (effective 2026-12-11), applied as individual conditions. The Japanese D-01 text is authoritative; the English text is a translation.

The terms allow commercial and non-commercial research/development/business use by the accepting user/entity, and permit the user's resulting models, code and products to be used/licensed commercially. However:
- dataset access is non-exclusive, revocable, non-transferable and non-sublicensable;
- the licence does not automatically extend to affiliates, collaborators, contractors or customers;
- onward disclosure, redistribution, public hosting and sharing the dataset or derivative datasets are prohibited without AIRoA's prior written approval;
- access must be requested separately for each shard;
- security incidents must be reported within 24 hours;
- additional personal-data/data-sharing conditions apply.

**Repository handling decision:** record metadata, paper findings, source links and terms only. Do not download, extract, mirror, upload or redistribute any dataset bytes or derivative subset to hengyizang/lunwen absent written permission. A public HF page is not permission for onward redistribution.

## Integrity and data processing

No raw shard was downloaded in this audit. No extraction, cleaning, local checksum, or byte-level verification was performed. The dataset is ~59 TB according to the first shard card's sharing-provisions summary; the five-part HF collection is a gated access catalogue, not a freely redistributable mirror. No local SHA-256 is claimed.

## Related resources and non-duplicates

- TacClaw-Infinity is already recorded as P217/D231; do not create a duplicate record. Its scale and tactile-transfer results are distinct from YUBI/A-0.
- AIRoA MoMa 5k is an earlier, separate dataset already recorded in the repository; do not conflate it with YUBI A0 16k.
- ME-AD is already present as a candidate audit; this run found no new verified benchmark metrics or resolved DOI discrepancy, so it is not revised here.

## Decision

P266 is added as a research/release audit because the newly announced 16,151-hour five-part release is materially new and has a concrete model evaluation. No D-number is assigned because the dataset's terms prohibit redistribution and no re-distributable sample may be copied into this repository.
