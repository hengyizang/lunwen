# RoboBuilder live dataset inventory correction

Audit date: 2027-01-01 18:19 Asia/Shanghai
Status: substantive release/inventory correction to existing candidate audit in PR #283; no new P/D identifier.

## What changed

The 2026-11-18 arXiv v1 paper and its project-page summary report 16,427 simulations, 12,774 distinct robots and 461 paired real videos. The currently accessible author-controlled Hugging Face dataset card (checked 2027-01-01) reports a different live inventory:

- simulations: 16,850 rows (viewer subset/preview displays 16.9k);
- robots: 13,534 rows;
- final_designs: 296 rows;
- real_videos: 417 rows;
- dataset total: 31,097 rows and 131 GB;
- license on the dataset card: CC BY 4.0.

This is not safe to collapse into one count. The paper's 461 videos, project's 461 paired clips, and current dataset card's 417 real_videos differ by 44. Likewise simulation/robot counts differ. The current card does not explain the discrepancy in the visible manifest. Treat paper counts as publication-time reported counts and HF figures as current live card inventory, not as a silently corrected paper. Request/track a versioned manifest or release note before asserting which rows were removed, deduplicated, or reclassified.

## Research and experiment

Paper: Ghadi Nehme, Dahyun Nam, Akshay Govind Srinivasan, Faez Ahmed, “RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop”, arXiv:2611.23855 v1, first submitted 2026-11-18. DOI: 10.48550/arXiv.2611.23855.

Four coding agents co-design physical robot morphology and open-loop motor programs from an inventory of 132 part types and about 3,000 stock pieces, with a custom CadQuery part option. Tasks include ten obstacles at three difficulty levels. Paper reports 16,427 simulation runs / 12,774 distinct designs and 135 hand-built physical robots (~240 estimated hours). Across levels, 66% of simulated passes transferred to the physical course; transfer rates were reported as 77%, 68%, and 42% for levels 1–3. A video-feedback redesign loop removed 72% of level-1/2 real failures; the project page reports 73% to 93% real transfer after redesign. These are protocol-conditional rates, not a generic policy success rate.

## Data and license

Author dataset: https://huggingface.co/datasets/DeCoDELab/RoboBuilder
Author project page: https://ghadinehme.com/robobuilder.github.io/
Paper: https://arxiv.org/abs/2611.23855

Current HF card lists simulations, robots, final designs and real videos as Parquet-backed tables; data total 131 GB / 31,097 rows. The current dataset card states CC BY 4.0 for data; the paper appendix states data CC BY 4.0 and code MIT. Do not conflate data and code licenses. Re-check third-party component/asset provenance before re-distributing any individual part asset.

## Reproducibility, unit and leakage cautions

- Keep distinct units separate: simulation rows, distinct robot designs, final design records and real video trials are not interchangeable.
- Current card inventory (16,850 / 13,534 / 296 / 417) differs from paper/project headline (16,427 / 12,774 / 461). No release note explaining the discrepancy was found in the inspected card.
- Real videos are paired with simulations. Preserve pair IDs; keep robot/task lineage and all redesign descendants in one split to avoid leakage.
- Each real design was built once and could have up to three tries; the paper notes build-to-build and try-to-try variation are not separated.
- The simulator was calibrated from bench tests and videos; some physical parameters are not identifiable, and each correction is fitted to a failure case.
- Only simulation-passing designs are built. Designs that fail simulation but might pass in reality are not measured.
- Light/Fast optimization designs are not physically built; do not imply all benchmark outputs are real-validated.
- Robots are small, slow, battery-powered obstacle-course machines, not industrial production robots or a safety certification benchmark.

## Download / checksum

No raw files were downloaded or extracted in this run. No local SHA-256 is claimed. The live dataset is 131 GB, so no attempt was made to mirror it. No P/D ID or core-index change: this is a version/inventory correction to the existing candidate audit, not a new dataset.

## Sources

See sources.md.
