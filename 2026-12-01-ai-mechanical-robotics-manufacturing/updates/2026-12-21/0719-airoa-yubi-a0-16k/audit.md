# AIRoA-0 / YUBI A0 16K — evidence and reproducibility audit

Audit date: 2026-12-21 (Asia/Shanghai)

## Registration
- P266: Wu et al., *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*, technical report, November 2026; arXiv:2611.03815.
- D477: YUBI AIRoA-0 16K Hours Dataset, five Hugging Face dataset parts; public release announcement 2026-12-14.
- Keep paper date and dataset release date separate. The technical report is dated November 2026; the dataset announcement is dated December 14, 2026.
- No journal DOI identified; use arXiv identifier 2611.03815, not a fabricated publisher DOI.

## Dataset and versions
AIRoA's 2026-12-14 announcement reports:
- 16,151 hours of bimanual handheld-gripper demonstrations.
- About 10.65 million subtask segments, averaging 5.5 seconds.
- About 1.74 billion timesteps at 30 Hz.
- Two wrist-camera videos; gripper pose and opening width; task- and subtask-level language instructions.
- LeRobot v3.0, distributed as five separate HF dataset repositories.

The collection page lists five parts with durations 6,588.1 h, 2,075 h, 2,013 h, 3,935 h and 1,540 h (sum ~16,151 h). Part 1's card reports 3,089,390 episodes, 711,515,437 frames, 5,377 tasks, two 480x640 RGB H.264 camera views and 78 features. Do not confuse episode count with the release announcement's 10.65m subtask segments. The five parts' collection-page episode figures are rounded and should not be treated as a fully reconciled global episode total.

The HF collection is mutable; no immutable dataset revision/hash was established in this audit. The dataset card/legal schedule describes approximately 59 TB overall, while the visible part-1 HF page shows 25.2 TB as a total-file-size figure. These are not reconciled and must not be silently equated. The announcement and collection metadata are sufficient for discovery, not byte-level replication.

## Actual AI experiments
A-0 is a vision-language-action policy initialized from pi0.5. Its pipeline includes data filtering/outlier detection/retiming, pre-training on two wrist views and two-level language instructions, task post-training with stage prediction and recent-motion memory, and streamed action inference.

Publisher/author project page reports:
- Ten bimanual tasks evaluated on Franka at a site where no training data was recorded.
- 15 trials per task; average success 78% for A-0 versus 14–27% for four VLA baselines post-trained on the same task demonstrations.
- A-0 achieved the highest reported success on each of the ten tasks.
- Partial task completion receives partial credit, so the reported score is not a strict binary all-or-nothing success rate.
- Four robot platforms (Franka, TX-G2, OpenArm, UR) are shown running the same weights with the YUBI gripper; the detailed ten-task quantitative table is specifically the Franka evaluation, not a 4-embodiment pooled benchmark.
- Scaling experiment pre-trains on 6.25%, 12.5%, 25%, 50% and 100% data shares; checkpoints at 100,000 steps are post-trained on the same 16 task sets, whose demonstrations were excluded from each pre-training share. Held-out action loss decreases with more pre-training data.

The official release states that pre-trained weights, post-training code and dataset are released. New-task post-training is reported as under four hours on one 8xH200 node. This is a high compute requirement for exact reproduction.

## Split/leakage and generalization audit
- The report's 16 post-training task sets are excluded from the pre-training shares in the scaling experiment; this is a meaningful task-set holdout.
- The 10-task Franka test is at a site not represented in training, which is stronger than random episode splitting.
- The public dataset card does not provide a fully inspectable immutable episode-level train/validation/test manifest in the pages checked. For independent work, group by original recording session/operator/task/environment and preserve all segments/frames from a recording in one split. Never randomly split adjacent video frames or subtask segments.
- Cross-embodiment demonstrations on four robot families are evidence of portability, but do not establish statistically balanced held-out evaluation across all four platforms.
- The task success comparison gives 15 trials per task; confidence intervals and per-task variance should be reported by independent replications before making fine-grained superiority claims.

## License and redistribution — critical restriction
This dataset is **not an OSI/Creative Commons open-data license**. Each part requires accepting AIRoA Dataset Terms of Use D-01 v1 (effective 2026-10-07) and the individual Data Sharing Provisions (Philippines) v1 (effective 2026-12-11).
- Commercial and non-commercial research/development use is allowed for the entity that accepts the terms.
- Access is gated by acceptance; the five parts require separate access requests.
- Dataset copies and derived datasets may not be redistributed or made publicly available without AIRoA's prior written approval.
- The individual provisions explicitly prohibit onward disclosure/public access of shared personal data except as permitted by the terms.
- The dataset includes masked operator appearance/body/movement data; privacy and security obligations apply.
- Do not download through an unaccepted account, mirror, extract a redistributable subset, upload raw/derived data to GitHub, or publish a derivative dataset. This repository entry contains metadata and audit notes only.
- If the user wants to use the data, they must review and personally accept the current terms on the official HF pages; no acceptance was performed in this run.

## Reproducibility status
- Model report, task metrics, dataset schema summary and collection links are public.
- Data bytes are gated behind click-through terms; no files were downloaded.
- No local extraction, cleaning, subset generation or SHA-256 calculation was performed.
- The official HF part-1 page gives example LeRobot loading code and states that metadata alone is ~60 GB; do not assume a small partial download is possible without checking the access conditions and storage needs.
- Exact immutable dataset revision and complete episode-level split manifest remain to be captured after authorized access.

## Decision
Qualifies as a high-value paper+dataset record because it has actual real-robot AI evaluation and an accessible official dataset access route with explicit terms. D477 is tracked as **access-controlled / no redistribution**, not as a freely mirrorable dataset. Only metadata/audit documentation is committed.
