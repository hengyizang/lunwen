# ManyWorlds-81K — candidate audit

Audit timestamp: 2026-12-30 07:19 Asia/Shanghai  
Status: Candidate-only; no permanent P/D identifier and no core-index entry.  
Domain: AI × robotics — robot video-action augmentation and policy learning.

## Paper and release chronology
Yuzhuo Chen et al., “One Trajectory, Many Worlds: Scaling Robot Video-Action Data with Quality-Aware Generative Re-Rendering.” arXiv:2612.43752v1, first submitted 2026-12-27 16:21:49 UTC. DOI 10.48550/arXiv.2612.43752 is an arXiv-issued DOI, not a journal DOI. Paper date is distinct from dataset release/current dataset-card state.

Primary links:
- Paper: https://arxiv.org/abs/2612.43752
- Project: https://suchenl.github.io/ManyWorlds/
- Code: https://github.com/Suchenl/ManyWorlds
- HF: https://huggingface.co/datasets/Suchenl/ManyWorlds-81K
- ModelScope: https://modelscope.cn/datasets/suchenl/ManyWorlds-81K

## Dataset scope and units
Paper reports 80,894 verified video-action pairs (162 hours) from 6,414 demonstration records, across 25 embodiments. Two source records are byte-identical, leaving 6,413 distinct source clips. Real demonstrations contribute 60,864 pairs; simulation contributes 20,030. The pipeline processed 129,272 requests and 141,525 render attempts, retaining 62.6% of requests. Estimated generation and verification cost: 4,508.6 GPU-hours.

The HF card's indexed mirror reports 235 PAX tar shards, approximately 2.0 GiB each, 461.3 GB total. JSONL/Parquet indices record source collection, episode, clip range, edit request, generator, verifier scores/thresholds and skipped checks. Source state/action arrays are stored once per distinct trajectory. Original source RGB videos are not redistributed. Generated video is 24 fps; alignment.source_frame_index maps generated frames back to the source-frame action/state on the original control clock.

## Actual AI experiments
- Frozen video generator creates requested appearance edits; source-conditioned checks compare robot/object tracks, camera consistency, timing and edit completion.
- Human audit: estimated action-incompatible share falls from 23.9% before screening to 3.3% after screening.
- RoboTwin 2.0: four tasks (Hammer, Bell, Pot, Bottles), 50 original demonstrations per task. At equal variant counts per source and fixed training schedule, mean success across six settings rises from 29.2% with random/unverified selection to 38.3% with screened variants.
- Real robot: 110 demonstrations on Franka FR3 + Robotiq 2F-85; policies include π0.5, Diffusion Policy and Fast-WAM; 10 trials per task per condition. Across lighting, distractor and background shifts, pooled mean success is 35.6% unverified vs 45.0% verified. Under background shift, verified is 41.7% vs 16.7% for 2D augmentation.
- Residual timing errors remain: the paper reports a sampled accepted-video audit and an all-pair timing screen that flags 4.6% with both signals indicating at least four render frames of shift.

## Split, leakage and statistical caveats
- The release card does not provide one immutable global train/validation/test manifest for all 80,894 pairs. Paper task experiments have their own source-demo/task protocols; these are not a universal split.
- All variants from one source trajectory must remain in the same partition. Randomly splitting pairs or frames leaks source actions and scene content across partitions.
- Two source records are byte-identical. The release deduplicates the source payload and records the alias but retains all 80,894 pairs; four repeated requests on the duplicate source are flagged.
- Three training seeds are reported for Verified runs, which are reused; Unverified uses one random draw. Seed variation therefore does not measure variation across candidate draws.
- Physical-robot rates pool three policy families on two tasks in one lab; one success changes a pooled rate by 1.7 percentage points. Transfer to unseen robots is not demonstrated.
- Human audit of accepted clips is limited; contact may be occluded. Automatic scores are screening evidence, not ground truth.

## Licensing and redistribution
There is no single blanket license safely covering the entire 461.3 GB release. The dataset card lists per-domain upstream terms and says derived videos inherit their source dataset's terms. Examples include CC BY-NC-SA 4.0 (AgiBot, Galaxea, RealSource), MIT (Dexora), CC BY 4.0 (OXE Fractal; BridgeData V2 component), Apache-2.0 (RoboCOIN, YAM), and upstream-specific or research-use terms for DROID, RH20T, RoboCasa, RoboMIND 2.0, RoboTwin and Table30. Some sources are gated. Original source videos are excluded and must be obtained from their upstream collections under those collections' terms.

Do not mirror the full dataset or extract/re-publish a subset until domain-level rights and source-specific conditions are checked. The paper's license does not override third-party source rights.

## Reproducibility and coverage
- Format: PAX tar shards, JSONL/Parquet metadata and NPZ state/action arrays.
- Pair-level frame alignment, source IDs, edit text, generator and verifier records are described.
- HF card lists a SHA256SUMS manifest for 235 shards; this is publisher-provided, not a locally verified checksum.
- Paper provides screening and evaluation protocols; code is linked above.
- Not downloaded in this audit (461.3 GB); no extraction, cleaning, local checksum computation or redistribution.

## Decision
High-value new robot-learning data/augmentation study. Candidate-only until complete per-domain rights and redistribution permissions are confirmed. No permanent P/D identifier and no core-index update in this batch.
