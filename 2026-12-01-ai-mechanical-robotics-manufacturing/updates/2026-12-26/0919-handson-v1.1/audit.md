# HandsOn v1.1 — 2026-12-26 audit update

## Scope and identity
This is a material benchmark-version update to the already indexed HandsOn record P211/D225. It is not a new paper or dataset identity; do not allocate new P/D identifiers.

## Newly verified change
The author-maintained benchmark release notes announce HandsOn v1.1 on 2026-12-21. Seven tasks receive revised interaction or scoring rules. The laptop hinge is now passive; task T22 is scored using the screwdriver collision geometry. The release notes state existing leaderboard scores and ranks are unchanged. This is a protocol/version change, not a new data-corpus release.

## Paper and experimental evidence
Paper: Tianwei Luo et al., “HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation.”
arXiv:2610.26765, first submitted 2026-10-19; paper page reports 56 pages. ICLR 2027 acceptance was announced by the authors on 2026-12-16.
The paper reports 18,000 curated human demonstrations, 6,053,555 timesteps at 30 Hz, 66 human-verified tasks; five robotic arms, six dexterous hands, and about 200 rigid/articulated/deformable assets. Core-50 supports demonstration-based learning and execution; Transfer-16 is evaluation-only with no target-task demonstrations.
Reported results in the arXiv abstract: best trained multi-task policy 29.1% Core-50 success; prompted GPT-6 move_eef 5.2% Core-50 and 1.9% Transfer-16 over 660 trials. These are paper-version results, not assumed to be re-run under v1.1. A later author-reported GPT-6.3 Astra evaluation on 660 trials (110/660, 16.7%) is separately documented in prior P211/D225 updates.

## Dataset / version / units
The original PhysX/Wuji1 paper corpus remains 18,000 episodes and 6,053,555 frames/timesteps at 30 Hz. It has 15,178 train and 2,822 validation episodes according to the author dataset documentation. The 2026-12-12 additions (privileged state supplement and two 10,000-trajectory Newton releases) are separate supplements already recorded in earlier updates; do not merge their counts into the original corpus.
The 2026-12-21 v1.1 change modifies task interaction/scoring semantics for seven tasks; no new episode count or re-split is announced. Existing leaderboard scores/ranks are stated unchanged.

## License and reproducibility
The benchmark code repository declares MIT, but third-party assets and robot descriptions have separate attribution/license notices; do not infer a blanket MIT license for every data asset. The author paper is available on arXiv and has an arXiv-issued DOI 10.48550/arXiv.2610.26765. The author release notes and task manifests are the authoritative places to pin the v1.1 task rules. Reproduction requires the stated Isaac Sim 5.1 / Isaac Lab 2.3.2 environment and model-specific inference servers; archived trial inputs are needed for exact historical reproductions.
No raw data was downloaded, mirrored, or re-distributed in this update. No local SHA-256 is claimed.

## Split, leakage and limitations
The paper corpus split is episode-level (15,178 train / 2,822 validation); evaluation-only Transfer-16 has no target-task demonstrations. Do not treat frame count as independent sample count. Adjacent frames within episodes are highly correlated, so frame-random splits would leak temporal content. Privileged simulator states are diagnostic labels, not policy observations. Newton supplement trajectory releases have their own selection manifests and are not interchangeable with the PhysX paper corpus.
The v1.1 update changes seven task definitions/scoring rules; compare any new results only under a pinned task version. The author states old leaderboard ranks/scores remain unchanged, but this does not establish that every external reproduction has adopted v1.1.

## Decision
Record as a substantive version/protocol update to P211/D225 only. No new P/D identifiers. No core index edit is included because the canonical index path could not be located with the available repository search results in this run; avoid guessing or overwriting an index file.
