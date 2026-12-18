# Primary-source ledger — 2026-12-18 19:19 batch

## AIRoA-0 / YUBI
1. AIRoA release notice, 2026-12-14: https://airoa.org/updates/20261214/925/ — confirms dataset release date, aggregate hours/segments/timesteps, sensor/action/language fields, LeRobot format and four robot platforms.
2. AIRoA-0 author project page: https://a-0.airoa.io/ — technical report summary, 10-task physical evaluation, baseline table, data scaling protocol, release links.
3. arXiv record: https://arxiv.org/abs/2611.03815 — first submission 2026-11-02 19:00:18 UTC; distinguish from 2026-12-14 dataset release.
4. HF collection: https://huggingface.co/collections/airoa-org/yubi-a0-16k — five parts and part-level episode/hour summaries.
5. HF part 1 dataset card: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-01-6k6 — LeRobot v3.0 metadata, 3,089,390 episodes, 711,515,437 frames, 6,588.1 h, 5,377 tasks, access gating, D-01 and Philippines individual conditions, no redistribution absent written approval.
6. AIRoA post-training code: https://github.com/airoa-org/AIRoA-0 — code license Apache-2.0; model weights are separate and governed by Gemma terms.

## RoboTrack
1. arXiv record/full text: https://arxiv.org/abs/2611.35306 — first submitted 2026-11-25 23:11:50 UTC; model experiments, protocol, 307 clips/2,522 tracks and wet-lab robot application.
2. RoboTrack-Bench HF card: https://huggingface.co/datasets/allenai/RoboTrack-Bench — 265 viewer rows, test split, annotation/source-video license field.
3. RoboTrack-15M HF card: https://huggingface.co/datasets/allenai/RoboTrack-15M — ODC-BY 1.0, 3,000 videos, 15M tracks, train-only split, 18.8GB current card size, generation and limitations.
4. Author code: https://github.com/allenai/robotrack — regeneration pipeline and implementation.

## Audit notes
- arXiv first-submission dates are not dataset publication dates.
- AIRoA D-01 is a custom contractual license, not an OSI or Creative Commons license.
- RoboTrack-15M's ODC-BY license is distinct from RoboTrack-Bench's annotation + upstream-video terms.
- No GitHub repository content was used to select either research item or establish experimental claims; it was used only as the code/reproducibility link where relevant and for delivery/deduplication.
