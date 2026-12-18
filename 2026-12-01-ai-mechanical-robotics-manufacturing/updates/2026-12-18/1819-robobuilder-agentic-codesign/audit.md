# RoboBuilder: Agentic Robot Co-Design — candidate audit

Audit date: 2026-12-18 (Asia/Shanghai)

## Decision
Candidate-only; no P/D identifiers assigned. Multiple open PRs already collide on P266 and D477–D479, and the existing index already contains extensive concurrent work. Do not allocate a number until merge reconciliation.

## Research identity and dates
Ghadi Nehme, Dahyun Nam, Akshay Govind Srinivasan, Faez Ahmed, MIT Department of Mechanical Engineering, “RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop”, arXiv:2611.23855 v1, first submitted 2026-11-18. This is not a newly published paper in this run; the material update is the accessible author release of code and data. arXiv DOI: 10.48550/arXiv.2611.23855.

## Actual AI experiment
Four coding agents (Opus 5.5, Sonnet 5.5, GPT-6 Astra, GPT-6.1 Sol) co-design robot hardware and open-loop motor programs from a fixed inventory of brick-compatible parts, motors and a custom 3D-printed part. Ten obstacles each have three difficulty levels. The paper reports 16,427 simulations of 12,774 distinct robot designs and 135 physical robots built/tested (~240 estimated hours). Across all levels, 66% of simulated passes transferred to the physical course; per-level transfer was 77%, 68%, and 42%. A single video-feedback redesign loop removed 72% of level-1/2 real failures (18 down to 5; reported real pass rate 73% to 93%). Search baselines (random search and genetic algorithm) did not solve the benchmark tasks. The author project page reports 461 paired real videos; the paper dataset card describes designs, programs, simulation verdicts/renders, videos, redesign cases and printed-part build packages.

## Data, access and license
Official HF dataset: https://huggingface.co/datasets/DeCoDELab/RoboBuilder
Author code: https://github.com/ghadinehme/RoboBuilder
Project: https://ghadinehme.com/robobuilder.github.io/
Paper: https://arxiv.org/abs/2611.23855

The author repository states data are CC BY 4.0; code is MIT. Paper appendix describes 16,427 simulation records / 12,774 robots, 461 real videos paired with simulations, plus courses, inventory, task definitions, simulator parameters, design/program JSON, simulation JSON/MP4, real 4K 30fps H.264 videos, CadQuery and STL build packages. Data and code licenses are distinct.

## Reproducibility and leakage/validity cautions
- The benchmark's physical trials are sparse/coarse: only 135 physical robots, and the project page notes 461 video clips, not 461 independent robot designs or independent repeated trials.
- 66% is conditional transfer among simulated passes, not an unconditional success rate over all generated designs.
- Real-world loop feedback is part of the evaluated agent workflow; do not compare post-feedback results with one-shot agent baselines as if protocols were identical.
- The simulator was calibrated from bench tests and real videos; the authors note some parameters are not identifiable and each loop correction is fitted to a failure case.
- Light/Fast designs were not built in the physical course according to the project page; do not infer physical validation for every design.
- Each real clip is trimmed and paired to a simulation at motion onset. Preserve pairing IDs when splitting; keep all redesign descendants of a robot/task lineage in one partition to avoid leakage.
- The benchmark measures small, slow, battery-powered robots and obstacle-course traversal, not industrial robot safety or manufacturing-grade reliability.

## Extraction / redistribution
No files were downloaded, extracted or mirrored in this run; no local SHA-256 is claimed. The CC BY 4.0 license permits reuse with attribution within its scope. Before redistributing individual STL/part assets, preserve the dataset card's provenance and check any third-party asset exclusions; do not assume MIT code license covers data.

## Source register
See sources.md.