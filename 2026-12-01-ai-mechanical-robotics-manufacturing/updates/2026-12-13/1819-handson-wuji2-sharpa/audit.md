# HandsOn 2026-12-12 release audit — 2026-12-13

## Scope and identity
This is an addendum to the already registered HandsOn record P211 / D225, not a new paper or dataset identity. The paper's first-public date remains 2026-10-19 (arXiv:2610.26765 v1). The author repository announced additional releases on 2026-12-12.

## New raw trajectory release A: Newton + Wuji Hand 2
Official author documentation: https://github.com/TsinghuaC3I/HandsOn/blob/main/docs/newton-wuji2-dataset.md
- 10,000 complete raw trajectories; 200 selected per each of 50 Core tasks, from 11,678 candidates.
- 7,077,577 timesteps at 30 Hz; approximately 65.53 hours; 191,065,403,988 bytes of original files.
- Raw Zarr replay archives, not pre-rendered LeRobot videos.
- Selection: shortest duration per task, then lexicographic episode ID; not random sampling.
- All selected source metadata records task_outcome=success, which is a source metadata claim, not an independently certified replay or policy result.
- No train/validation split is assigned. The authors explicitly recommend collection-session grouping and training-only normalization.
- The documentation provides selection.jsonl, candidates.jsonl, per-task ranges, shard sizes, SHA256s, membership and source-MD5 receipts. Selection manifest SHA256: a9b2aa504d09fc8a26669a73cc18264d98b8f3e528cff42637c2cc113552d704.
- 9,800 trajectories use nvidia_newton_v1; 200 trajectories in task 09 use nvidia_newton_cross_gpu_v2.
- Download instructions and validation/replay code are published by the authors.

## New raw trajectory release B: ROKAE AR5 + Sharpa Wave W02
Official author documentation: https://github.com/TsinghuaC3I/HandsOn/blob/main/scripts/newton_sharpa_w02/README.md
- 10,000 Newton SolverSteel demonstrations across 50 Core tasks; 200 shortest successful recordings per task selected from 11,001 eligible episodes.
- 5,439,036 steps at 30 Hz; approximately 50.36 hours.
- 400 tar shards; 298.67 GB total. A 415 MB example shard is provided.
- No train/validation split. Selection favors shorter demonstrations; source metadata success is not proof of new physical replay success.
- episodes.jsonl records task, rank, duration, step count, shard, episode path and replay SHA-256. Unpacker verifies manifest and shard hashes.
- Raw archives have no rendered RGB streams or LeRobot split. Vendor meshes are separate and subject to vendor terms; the repo documentation identifies Sharpa Pilot 2.0.11 vendor assets separately.

## New model evaluation
Author protocol/results: https://github.com/TsinghuaC3I/HandsOn/blob/main/docs/gpt63-astra-results.md
- GPT-6.3 Astra, medium reasoning, zero-shot, no benchmark demonstrations or fine-tuning.
- 66 tasks × 10 fixed trials = 660 trials.
- Core-50: 94/500 = 18.80%; Transfer-16: 16/160 = 10.00%; overall 110/660 = 16.67%.
- 100-call budget per trial; budget exhaustion counts as failure.
- Three RGB views, measured robot state, task instruction, static guidance and execution feedback; simulation executor at 30 Hz.
- Results file includes task totals, trial outcomes, control-step counts and SHA-256 hashes; 1,980 videos across three views were covered by the audit.
- This is a new external controller evaluation, not an apples-to-apples comparison with learned policy training results. Do not rank it directly against policy success figures without aligning interfaces, trial budgets and seeds.

## Licence and redistribution
The top-level HandsOn repository declares MIT, but the new releases include task assets and embodiment-specific vendor meshes with separate provenance/terms. This audit does not infer that every third-party asset is relicensable under MIT. No raw data was downloaded, extracted, mirrored or redistributed in this run; no local SHA-256 was computed.

## Leakage and reproducibility
- Both new raw trajectory releases lack assigned train/validation splits. Split by collection session, task and source trajectory; never split frames or windows randomly.
- The Wuji2 release is duration-biased (shortest episodes), so it is not representative random sampling of the full 11,678-candidate pool.
- Compute normalization only on the chosen training split and respect per-episode recording_schema.json; do not assume the existing PhysX/Wuji1 52-dimensional action layout.
- The original 18,000-episode PhysX/Wuji1 corpus and its session-level train/validation split remain unchanged. Keep its 6,053,555 frames distinct from the 7,077,577 Wuji2 frames and 5,439,036 Sharpa W02 frames.

## Decision
Substantive update to existing P211/D225 only. No new P/D identifier. Official entry points:
- https://huggingface.co/datasets/Cyan666/HandsOn-Datasets
- https://github.com/TsinghuaC3I/HandsOn
