# RoboValue — source register

1. **Paper / first-public date** — https://arxiv.org/abs/2610.26663  
   arXiv record reports first submission 2026-10-19; use this date rather than later crawled/publication metadata.
2. **Official project and live leaderboard** — https://robovalue-benchmark.github.io/  
   Four evaluation dimensions, leaderboard updates (including Qwen4-Max in Dec 2026), and current Zero-Shot/One-Shot model results.
3. **Official data overview** — https://robovalue-benchmark.github.io/doc/get-started/data/overview/  
   15 simulation / 20 real tasks; 3,500 expert training demonstrations; private 2,792-trajectory test set; task/embodiment/environment shift definitions.
4. **Official data download and integrity guide** — https://robovalue-benchmark.github.io/doc/get-started/data/download/  
   Four LeRobot v3.0 training subsets, 3,535 episodes / 2,348,375 time steps / 10,605 videos, 60 public diagnostic trajectories, subset layout, revision pinning and SHA-256 instructions.
5. **Official HF diagnostic test repository** — https://huggingface.co/datasets/RoboValue/robovalue-dataset  
   Public test subset card, 30 real + 30 simulation trajectories, video/state metadata and separate annotation instructions. No dataset-specific licence visible in inspected card.
6. **Training data endpoint named by official card** — https://huggingface.co/datasets/wzlllong/value-model-benchmark-training-data  
   Full-shot and one-shot training roots; the exact current immutable revision must be pinned independently.
7. **Official evaluation protocol** — https://robovalue-benchmark.github.io/doc/get-started/protocol/evaluation/  
   Zero-Shot, One-Shot, Full-Shot definitions; private held-out test protection; adapter review and input restrictions.
8. **Official implementation** — https://github.com/RoboValue-Benchmark/RoboValue  
   MIT code/scripts/docs; does not imply data or third-party model weights are MIT.
