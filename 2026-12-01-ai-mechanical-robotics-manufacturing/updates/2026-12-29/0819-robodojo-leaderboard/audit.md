# RoboDojo leaderboard update — 2026-12-29 08:19 CST

## Classification
External benchmark update / candidate audit only. No new P/D identifier assigned and no core index change: this is a leaderboard contribution to an already-public benchmark, not a newly released dataset or paper.

## Primary-source update
The official RoboDojo simulation leaderboard records a 2026-12-27 update adding:
- Galbot-RUA, contributed by GALBOT: Avg. (w/o Open) 96.73 / 95.65%; Generalization 95.45 / 93.83%; Precision 97.70 / 97.50%; Long-Horizon 94.58 / 92.25%; Memory 99.17 / 99.00%.
- SimplEvo*, contributed by Shanghai AI Lab: Avg. (w/o Open) 68.12 / 61.71%.

The official XPolicyLab live board checked on 2026-12-29 reproduces Galbot-RUA at 96.73/95.65 and places it first in the Agent track. These are leaderboard-reported scores, not independent reproductions by this audit.

## Benchmark context
RoboDojo reports 42 simulation tasks and 18 real-world tasks across three embodiments. Its capability dimensions include generalization, memory, precision, long-horizon execution and open-vocabulary instruction following. The official leaderboard protocol is dated 2026-11-29.

## Verification and reproducibility caveats
- The 2026-12-27 additions are new leaderboard submissions; the benchmark itself is not newly released.
- The headline 96.73/95.65 is an aggregate pair as displayed by the official board. Do not treat it as a real-robot success rate.
- Agent-track scores are not directly comparable to all VLA/SFT rows; the board separates tracks and reports an Avg. (w/o Open) for agent ranking.
- The official protocol requires hidden-layout verification and release/review of inference artifacts within three days for verified publication. Until artifact review passes, a listing can remain pending verification.
- The official public materials reviewed here do not expose a full episode-level raw rollout bundle, exact per-task trial log for Galbot-RUA, or a dataset-specific new data release associated with this leaderboard update. Thus no independent confidence interval, seed variance, or per-task re-computation is claimed.
- The RoboDojo benchmark/code repository states MIT, but this does not automatically license third-party model weights, agent harnesses, external API models, or any separately hosted artifacts.
- No raw dataset or checkpoint was downloaded, copied, or redistributed in this audit; no SHA-256 is claimed.

## Decision
Record as a dated external leaderboard update only. Promote to a formal benchmark/model entry only if the contributor's reproducibility artifacts, fixed model/API version, per-task episode logs and verification status become inspectable.
