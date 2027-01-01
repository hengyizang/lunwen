# Bench2Dex leaderboard follow-up — current official page check
**Audit time:** 2027-01-01 13:19 Asia/Shanghai  
**Disposition:** addendum to PR #479; no new P/D identifier; no core-index edit.

## Current official leaderboard state

The author-hosted leaderboard was checked again on 2027-01-01. Its news log now includes:
- 2026-12-28: DexA2P-0 added (Task 73 SR 64.0%).
- 2026-12-23: DexWLA added (Score 77.34).
- 2026-12-23: VITRA2-preview added (Score 68.68).
- 2026-12-22: Paidex 4B added (Score 72.32).
- 2026-12-21: WAX added (Score 75.63).

The official results table still lists tactile-labelled submissions, including Phanes AITouchWAM-preview w/ Tactile and NTU Space Lab UniTacWAM w/ Tactile. The leaderboard history dates the original Bench2Dex Team tactile entries GR00T N1.7 w/ Tactile to 2026-10-27 and GR00T N1.5 w/ Tactile to 2026-10-21. UniTacWAM was added 2026-11-23 and TouchWAM-preview 2026-12-02. These entries predate the 2026-12-11 ModelScope Tactile 2.0 card update / December Tactile 2.0 announcement.

## Correct interpretation

The presence of tactile-labelled policies on the current leaderboard does **not** establish a Tactile 2.0 rerun. The official issue #19 maintainer response still says all tactile leaderboard results had been evaluated using the previous tactile data, with future reruns only contemplated. The leaderboard's later December additions include new policies, but no result entry or log currently inspected identifies a Tactile 2.0 dataset revision or matched post-2.0 evaluation.

The correct status is therefore:
- Leaderboard is active and received new policy submissions through 2026-12-28.
- It contains tactile and vision-only policy entries.
- The tactile entries visible in the official dated news log are pre-Tactile-2.0.
- No provider evidence found in this check that any tactile leaderboard score was recomputed using Tactile 2.0.

## Protocol and score caveats

The leaderboard defines overall score as 0.45×SR + 0.45×LSCR + 10×Eff. SR and LSCR are averaged equally across tasks and four channels; efficiency is success-conditioned and uncapped. The reference protocol uses 50 episodes per task and channel, while submissions must disclose actual episode counts and protocol differences. The current leaderboard's Agent and Policy tracks are distinct; do not compare an Agent entry directly with ranked policy entries.

The Tactile 2.0 ModelScope card remains a 397.96 GB Apache-2.0 listing updated 2026-12-11, but it still uses a generic template and does not supply a detailed episode-level manifest or explicit post-2.0 benchmark logs.

## Sources checked
1. Official leaderboard and dated news: https://bench2dex.github.io/Bench2Dex-Leaderboard/
2. Official project page: https://bench2dex.github.io/
3. Official maintainer issue #19: https://github.com/Bench2Dex/Bench2Dex/issues/19
4. Tactile 2.0 dataset card: https://www.modelscope.cn/datasets/Bench2Dex/Bench2Dex_tactile2.0
5. Official benchmark protocol and metrics are linked from the leaderboard.

## Verification boundary
No policy checkpoint, evaluation log bundle, or 397.96 GB dataset was downloaded in this check. No per-episode audit, checksum, or rerun was performed. The update is a source-based chronology and interpretation correction only.

## Dec 28 DexA2P-0 result: useful benchmark update, not an AI policy result

The official leaderboard's Dec 28 news item links to merged submission PR #29. Its README reports 128/200 stable successes (64.0%) on Task 73, Jigsaw Puzzle Assembly, using two IIWA7 arms and Sharpa hands. Four channels each contain 50 episodes: None 33/50, Equi 32/50, Inv 36/50, Full 27/50. The submission includes per-episode JSONL and summary logs in the public leaderboard log dataset, and reports that recomputed summaries match the sanitized records. A frozen controller SHA-256 is provided.

However, the submitter explicitly states that this was a prewritten task-specific controller, with no weight training, no learned policy checkpoint, no DexS0 inference, and no online language-model call. It uses simplified RGB-D reconstructed from simulator privileged state and a PhysX fingertip contact-force proxy; it does not use native TacMap (usesTactile=false, usesPrivilegedInputs=true). A small pilot shared some puzzle layouts with evaluation, although the program was frozen before the 200-episode run. Therefore this is a transparent agent/controller benchmark submission, not evidence of a newly trained AI policy or of Tactile 2.0 benefit. The 64% is single-task only and carries no overall benchmark rank.

The run pins Bench2Dex commit fd90dcc, uses the benchmark unseen split setting, 20 Hz policy queries, up to 1,213 queries / 3,639 physics steps per episode, 0.5 s terminal dwell, and seeds 107300000 / 207300000 by channel. This is a useful reproducibility improvement, but the privileged observation pathway and pilot-layout overlap must be retained in any comparison.

Primary evidence: https://github.com/Bench2Dex/Bench2Dex-Leaderboard/pull/29/files (merged 2026-12-28), linked from the official leaderboard news.
