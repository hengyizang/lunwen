# WET-OP Bench candidate audit

Status: qualified new robotics increment. The paper first appeared on arXiv on 2026-12-03 (v1, `2612.05836`); the public training release predates it (HF created 2026-11-20) and is therefore recorded separately as an older data release paired with a new paper.

## Public data and version

- Fixed dataset revision: `043dbdb6a26134876bebf82b4468d922f614d0d9`.
- License: MIT (`raw/LICENSE`).
- 14 demonstrated wet-lab tasks, 500 simulated Lift2 episodes per task: 7,000 episodes total.
- Official task counts sum to 19,654,550 frames at 15 fps, with four 640×480 RGB streams.
- Parsed fixed manifest: 35,056 payload files, 541,374,302,769 bytes (504.19 GiB): 7,000 Parquet episodes, 28,000 MP4 videos, 42 JSONL and 14 JSON files.
- The repository is 14 independent LeRobot v2.1 task roots; episode indices are local to a task.

## AI experiment evidence

The paper fine-tunes three end-to-end policies (`pi0.5`, OpenWAM, InternW0-Delta) for 100k steps with batch size 256. Evaluation uses success rate and a 0–100 stage score over three independent runs. InternW0-Delta is best overall at 24.2% SR / 47.1 stage score; its demonstrated-task result is 34.2% / 60.7 and its six-task zero-shot result is only 0.8% / 15.5. Exact headline values are transcribed in `derived/paper_main_results.csv`.

## Split, unit and leakage audit

- Train: 14 tasks × 500 episodes; each task draws from 50 task configurations, 10 backgrounds and 20 instruction variants.
- Within-task test: the same 14 task identities, four settings (C-only/B-only/I-only/Mixed) × 10 episodes per task = 560 episodes/run.
- Zero-shot test: six held-out task compositions × 20 episodes = 120 episodes/run.
- Independent experimental unit is an episode, not a frame or camera video. Four synchronized camera files and all frames from one episode must stay together. Task-local indices require the key `(task, episode_index)`.
- Random frame/video splits would leak synchronized views and near-identical C/B/I factors. For new work, group at least by task + configuration seed + background + instruction template; use task-disjoint evaluation for cross-task claims.
- The paper states that test configuration seeds, textures/HDRI and instruction templates are held out. However, the 14-task within-task test reuses task identity, objective, assets and operation structure, so it is not unseen-task evidence.
- The full 680-episode test suite is private on the online evaluation server. Public validation contains only one Task-01 initialization with no trajectory. Exact offline replay of the paper's test set is therefore unavailable; reproducibility is through the documented client/server interface and online service.

## Extracted representative material

`representative/task01_episode_000000.parquet` is an unmodified MIT-licensed episode (3,118 rows, 16 columns) verified against the publisher manifest SHA-256. The associated task metadata are included. `derived/task01_episode000000_16frame_sample.csv` is a deterministic 16-frame summary with vector norms and base state; it is a derivative, not a substitute for the original trajectory. No videos were mirrored.

