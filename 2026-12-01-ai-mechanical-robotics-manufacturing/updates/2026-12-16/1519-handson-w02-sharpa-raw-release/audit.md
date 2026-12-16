# HandsOn Newton + Sharpa Wave W02 release addendum

Date: 2026-12-16 Asia/Shanghai. This is a follow-up to existing P211/D225, not a new paper or dataset ID.

## Newly documented release
- Dataset-card update dated 2026-12-12: 10,000 raw trajectories for the 50 HandsOn Core tasks, recorded with ROKAE AR5 dual arms + Sharpa Wave W02 hands in Isaac Sim using Newton SolverSteel at 30 Hz.
- 5,439,036 steps; 50.36 hours. Each task contributes 200 trajectories (selection: shortest duration, then episode ID).
- 11,001 eligible recordings existed on 2026-12-11; selected first 200 by duration for each task. This creates duration-selection bias toward shorter demonstrations.
- 400 tar shards total 298,669,690,880 bytes. Manifest publishes per-shard SHA-256; no local download/hash verification was performed.
- Data card identifies MIT licence. This should be treated as the dataset card's stated licence; confirm upstream assets/vendor-model terms before redistributing dependent rendered assets.
- Raw Zarr archives are preserved; schema describes fields, dimensions, units and pose conventions. No prescribed train/validation split. Collection success labels have not been independently certified by physical replay for every trajectory.

## Relationship to the original paper corpus
The original HandsOn paper (arXiv:2610.26765 v1 first submitted 2026-10-19) describes 18,000 curated PhysX/Wuji1 demonstrations. The W02 Newton set is a separate embodiment/physics backend and raw archive format. Do not add it to the paper's 18,000 episodes or claim it has the same LeRobot split. Prior Wuji2 Newton 10,000-trajectory release is also separate.

## AI evaluation context
HandsOn benchmark has Core-50 (demonstrations + execution tests) and Transfer-16 (no target-task demonstrations). The 2026-12-12 author project update reports GPT-6.3 Astra zero-shot move_eef success on 110/660 trials (16.7%) with a 100-call budget per trial. This is a benchmark-controller result, not a trained policy result and not an evaluation of the new W02 trajectories. Do not conflate this result with the paper's multi-task policy baselines or use it to claim W02 improved model performance.

## Reproducibility / leakage
- No official train/validation split for W02; split by complete trajectory and preferably task/session/scene/object, never frames.
- The shortest-200-per-task selection is not random and biases duration distribution; report selection rule in any training/evaluation.
- All frames and views from one raw Zarr trajectory must remain in one partition.
- Isaac Sim/Newton synthetic trajectories do not establish physical robot execution success.

## Handling
No data downloaded, unpacked, cleaned, mirrored or redistributed. No local SHA-256 computed. Official manifest hashes are published by the dataset card but were not independently checked in this run.
