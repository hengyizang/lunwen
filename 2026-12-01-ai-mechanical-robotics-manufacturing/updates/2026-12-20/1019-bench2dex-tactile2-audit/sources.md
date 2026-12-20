# Sources — Bench2Dex / Tactile 2.0

1. arXiv paper and first-submission timestamp: https://arxiv.org/abs/2609.15726
2. Full paper (experiments, splits, policy training and results): https://arxiv.org/html/2609.15726v1
3. Official project page: https://bench2dex.github.io/
4. Official benchmark repository and release notes: https://github.com/Bench2Dex/Bench2Dex
5. ModelScope Tactile 2.0 dataset card: https://www.modelscope.cn/datasets/Bench2Dex/Bench2Dex_tactile2.0
6. Upstream issue #19, tactile data validity and maintainer response: https://github.com/Bench2Dex/Bench2Dex/issues/19
7. Official leaderboard protocol: https://bench2dex.github.io/leaderboard/index.html

Key source-derived facts:
- Paper v1 first submitted 2026-09-14; arXiv DOI 10.48550/arXiv.2609.15726.
- Paper reports ~1.3K demonstrations, 26 tasks, 12 embodiments, four policy baselines and 20,800 evaluation rollouts.
- ModelScope page lists Tactile 2.0 at 397.96 GB, Apache-2.0, updated 2026-12-11, but its dataset card is generic and does not provide a file-level inventory.
- Upstream repository announces the December 2026 update as improved tactile coverage and patch alignment across all 12 hands.
- Issue #19 records concerns about blank tactile observations in the earlier data. The maintainer states Tactile 2.0 improves surface distribution/alignment. Existing leaderboard tactile results predate the fix; no completed rerun is confirmed in the issue thread.

No files downloaded, extracted, cleaned, mirrored or redistributed; no SHA-256 computed.