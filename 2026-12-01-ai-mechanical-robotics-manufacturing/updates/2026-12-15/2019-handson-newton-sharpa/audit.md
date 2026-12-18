# HandsOn 2026-12-12 release audit

Date audited: 2026-12-15 (Asia/Shanghai)
Existing record updated: D225 (no duplicate dataset ID; no new paper ID).

## Research evidence and release delta

The author-maintained dataset card records two material additions on 2026-12-12:

1. PhysX/Wuji1 privileged-state supplement: all 18,000 paper episodes / 6,053,555 frames, with object poses, articulation states, robot joints, velocities and validity masks. The original LeRobot episodes and their split are unchanged.
2. Newton + Sharpa Wave W02: 10,000 raw SolverSteel trajectories from ROKAE AR5 + Sharpa Wave W02, 5,439,036 steps at 30 Hz (50.36 h). The release selects the shortest 200 recordings per each of the 50 Core tasks. Selection cutoff states 11,001 eligible recordings as of 2026-12-11; 23 tasks had more than 200 candidates. The release is 400 TAR shards totaling 298,669,690,880 bytes.

The previous Newton + Wuji Hand 2 addition remains separate: 10,000 raw trajectories / 7,077,577 steps, no train/validation split. Do not merge its counts with the W02 release without labeling each embodiment/backend separately.

## AI experiment and benchmark context

The underlying paper is HandsOn, arXiv:2610.26765, first submitted 2026-10-19. The original paper reports 18,000 curated demonstrations, 66 verified tasks (Core-50 + Transfer-16), and a best trained multi-task Core-50 task-macro success of 29.1%. Its evaluation compares diffusion, VLA and world-action policies. The official project release subsequently reports GPT-6.3 Astra zero-shot move_eef: 110/660 trials (16.7%) on 2026-12-12. This is a subsequent controller evaluation on the same benchmark, not a new paper or a training-data performance result.

## Split, leakage and representativeness audit

- Main PhysX/Wuji1 corpus: 15,178 train episodes from 895 collection sessions; 2,822 validation episodes from 155 sessions. The dataset card states collection-session separation and train-only normalization.
- Newton/Wuji2 and Newton/Sharpa W02 raw additions: no prescribed train/validation split. They must not be described as pre-split training corpora.
- W02 selection is duration-biased (shortest 200 per Core task), so it is not a random sample of the eligible recording pool.
- W02 success labels are assigned during collection; authors explicitly state they have not independently certified physical replay or task success for all 10,000 trajectories.
- The new privileged-state supplement covers the same PhysX episodes; it is paired additional supervision, not 18,000 new episodes. Split membership remains the original session-based split.
- For new experiments, split by source recording/session and task/scene/object instance before extracting frames or windows. Do not randomly split frames from the same episode.

## License and redistribution

The dataset card declares MIT for the dataset and reader code. Third-party task assets, robot descriptions, simulator components and source lineage retain their own licenses; the project NOTICE explicitly warns that the repository-level MIT license does not relicense those components. We therefore retain the official download links and do not mirror large archives or bundled third-party assets.

## Local extraction and checksum status

No raw archive was downloaded or extracted in this run. No local SHA-256 was calculated. The W02 author-published shard manifest contains per-shard sizes and SHA-256 values, but these are publisher-provided values, not locally verified checksums. W02 archive size and frame counts above are official metadata, not a local byte audit.

## Entry decision

Update existing D225 only. Do not allocate a new D number for a release extension of the same HandsOn dataset family. Do not allocate a new P number: the underlying paper is unchanged. The 2026-12-12 benchmark controller result is recorded as a later evaluation update, not a new publication.
