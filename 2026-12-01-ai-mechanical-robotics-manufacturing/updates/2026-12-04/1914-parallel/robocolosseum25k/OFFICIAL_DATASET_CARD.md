---
license: apache-2.0
task_categories:
- robotics
tags:
- LeRobot
- robotics
- robocolosseum
- policy-evaluation
- real-world
- franka
- yam
- so101
- unitree-g1
size_categories:
- 10K<n<100K
pretty_name: RoboColosseum 25K
configs:
- config_name: open-track-franka
  data_files: open-track/franka/data/*/*.parquet
- config_name: open-track-bimanual-yam
  data_files: open-track/bimanual-yam/data/*/*.parquet
- config_name: open-track-so101
  data_files: open-track/so101/data/*/*.parquet
---

# RoboColosseum 25K

**26,472 real-world policy evaluation trials** from [RoboColosseum](https://robocolosseum.ai): robot policies run
in real rooms, recorded, and scored by people. Successes, failures and everything in between are included, on four
embodiments (Franka, Bimanual YAM, SO-101 and Unitree G1). **All faces are blurred.**

- **Open track** (23,996 trials): two policies run the same prompt, written on the spot by an evaluator, in the
  same scene; the evaluator scores both and picks the better one. These comparisons produce the public
  [leaderboard](https://robocolosseum.ai/leaderboard).
- **Fine-tune track** (2,476 trials): models fine-tuned on a task's demonstrations, 25 trials per model and task,
  each scored on the task's steps.

## What is in this repository

Each folder is its own dataset (one robot, one recording format), so they can be loaded one at a time.

| Folder | Track | Robot | Trials | Format |
|---|---|---|---|---|
| `open-track/franka/` | Open | Franka Panda (DROID setup) | 10,907 | LeRobot v3.0, 3 cameras, 15 fps |
| `open-track/bimanual-yam/` | Open | Bimanual YAM | 10,535 | LeRobot v3.0, 3 cameras, 30 fps |
| `open-track/so101/` | Open | SO-101 | 2,554 | LeRobot v3.0, 2 cameras, 30 fps |
| `fine-tune/bimanual-yam-<task>-<model>-evals` (25 folders) | Fine-tune | Bimanual YAM | 585 | see below |
| `fine-tune/g1-<task>-<model>-evals` (26 folders) | Fine-tune | Unitree G1 | 653 | see below |
| `fine-tune/droid-finetuning-<task>-<model>-evals` (25 folders) | Fine-tune | Franka (DROID setup) | 613 | see below |
| `fine-tune/so101-finetuning-rollouts` (1 folder) | Fine-tune | SO-101 | 625 | see below |
| **Total** | | | **26,472** | |

## Loading

Download only the folder you need, then open it with [LeRobot](https://github.com/huggingface/lerobot) (tested with 0.6.1):

```python
from huggingface_hub import snapshot_download
from lerobot.datasets.lerobot_dataset import LeRobotDataset
import pandas as pd

sub = "open-track/so101"   # or open-track/franka, open-track/bimanual-yam, fine-tune/<folder>
local = snapshot_download("RoboColosseum/RoboColosseum-25K", repo_type="dataset",
                          allow_patterns=f"{sub}/*", local_dir="RoboColosseum-25K")
ds = LeRobotDataset("RoboColosseum/RoboColosseum-25K", root=f"{local}/{sub}")
results = pd.read_parquet(f"{local}/{sub}/meta/robocolosseum/episodes.parquet")  # Open track scores, one row per episode
```

## Open track

An evaluator sets up a scene, types a prompt in their own words, and two policies the platform paired run it one after the
other from the same start (trial A, trial B). After both, the evaluator scores each trial's progress from 0 to 100
(`partial_success`, stored 0–1), marks full successes, says which trial was better or calls a tie (`preference`), and
writes a note. A trial ends when the policy reaches its step limit (800 control steps), the evaluator stops it, or the
policy reports it is done.

| | Franka | Bimanual YAM | SO-101 |
|---|---|---|---|
| Trials (episodes) | 10,907 | 10,535 | 2,554 |
| A/B comparisons | 5,916 (4,991 with both trials in this dataset) | 5,372 (5,163 with both trials in this dataset) | 1,330 (1,224 with both trials in this dataset) |
| Policies | 10 | 13 | 12 |
| Prompts | 4,254 distinct, written by evaluators | 4,223 distinct, written by evaluators | 1,282 distinct, written by evaluators |
| Scenes | 51 | 106 | 85 |
| Frames | 8,591,073 at 15 fps | 8,183,667 at 30 fps | 1,868,522 at 30 fps |
| Robot time | 400 h wall clock | 331 h wall clock | 100 h wall clock |
| Sites | FrodoBots (10,907) | FrodoBots (8,491), NUS (2,044) | NUS (2,554) |
| Evaluators | 9 (pseudonymous IDs) | 33 (pseudonymous IDs) | 23 (pseudonymous IDs) |
| Recorded | 2026-09-17 to 2026-12-01 | 2026-10-06 to 2026-12-01 | 2026-10-06 to 2026-12-01 |

**Time.** `timestamp` is `frame_index / fps`, as LeRobot requires, and video frame *i* is data row *i*. The robots do not move
at a steady rate, though: one frame is recorded per control step, and between action chunks the robot waits for the policy
(a second or two for the VLAs, up to tens of seconds for LLM-driven policies), so playback is faster than real time.
`observation.capture_timestamp` holds the real time of each frame in seconds from the start of the recording.

### `open-track/franka`: Franka Panda (DROID setup)

**Cameras** (512 × 288, H.264, 15 fps):

- `observation.images.head_image`: wrist camera
- `observation.images.left_image`: left exterior camera
- `observation.images.right_image`: right exterior camera

**State and action.** `observation.state` (8): `joint_0`–`joint_6` joint positions (rad) and `gripper_0` (0 open – 1 closed). `observation.cartesian_position` (6): end-effector position (m) and orientation (rad). `action` (8): the command the robot executed at that step: seven joint values and the gripper. **Its meaning depends on the policy's action space** (column `action_space` in the episode table): `joint_position` = target joint positions (rad); `joint_velocity` = joint velocities (`pi05-droid`). Filter on `action_space` before training on actions. `action` is the command that was sent, not a measured result.

**Policies**

| Policy | Kind | Model | Trials |
|---|---|---|---|
| `molmoact2-droid` | vla | [allenai/MolmoAct2-DROID](https://huggingface.co/allenai/MolmoAct2-DROID) | 2,123 |
| `pi05-droid` | vla | [lerobot/pi05_droid](https://huggingface.co/lerobot/pi05_droid) | 2,113 |
| `gr00t-n17-droid` | vla | [nvidia/GR00T-N1.7-DROID](https://huggingface.co/nvidia/GR00T-N1.7-DROID) | 2,052 |
| `g05-droid` | vla | [OpenGalaxea/G05](https://huggingface.co/OpenGalaxea/G05) | 1,904 |
| `lingbot-vla-v2-6b-droid` | vla | [robbyant/lingbot-vla-v2-6b](https://huggingface.co/robbyant/lingbot-vla-v2-6b) | 1,888 |
| `claude-opus-5-5-droid` | llm | claude-opus-5-5 | 205 |
| `gpt-6-astra-droid` | llm | gpt-6-astra | 194 |
| `grok-4.7-droid` | llm | grok-4.7 | 191 |
| `FLUX3` | vla | [black-forest-labs/flux-3-action-droid](https://huggingface.co/black-forest-labs/flux-3-action-droid) | 124 |
| `gpt-6-2-astra` | llm | gpt-6.2-astra | 113 |

Trials by action space: `joint_position` 8,794, `joint_velocity` 2,113.
Results across all trials: 4,517 wins, 4,430 losses, 1,960 ties; median partial success 0.17.

### `open-track/bimanual-yam`: Bimanual YAM

**Cameras** (640 × 480, H.264, 30 fps):

- `observation.images.head_image`: top camera
- `observation.images.left_image`: left wrist camera
- `observation.images.right_image`: right wrist camera

**State and action.** `observation.state` (14): per arm (`left_`, `right_`) six joint positions `joint_1`–`joint_6` (rad) and the gripper. `action` (14): target joint positions in the same order as the state (`action_space` = `joint_position`). `action` is the command that was sent, not a measured result.

**Policies**

| Policy | Kind | Model | Trials |
|---|---|---|---|
| `molmoact2-yam` | vla | [allenai/MolmoAct2-BimanualYAM](https://huggingface.co/allenai/MolmoAct2-BimanualYAM) | 1,661 |
| `g05-yam` | vla | [RoboColosseum/G05-MolmoAct2-YAM](https://huggingface.co/RoboColosseum/G05-MolmoAct2-YAM) | 1,656 |
| `groot-n17-yam` | vla | [NUSMAGIC/GR00T-N1.7-MolmoAct2-YAM](https://huggingface.co/NUSMAGIC/GR00T-N1.7-MolmoAct2-YAM) | 1,625 |
| `pi05-yam` | vla | [NUSMAGIC/pi05-MolmoAct2-YAM](https://huggingface.co/NUSMAGIC/pi05-MolmoAct2-YAM) | 1,599 |
| `lingbot-vla-v2-6b-yam` | vla | [helen9975/lingbot-vla-v2-6b-molmoact2-yam](https://huggingface.co/helen9975/lingbot-vla-v2-6b-molmoact2-yam) | 1,578 |
| `dream-1` | vla | [dreamlabs/dream-1](https://huggingface.co/dreamlabs/dream-1) | 709 |
| `gpt-6-astra-yam` | llm | gpt-6-astra | 403 |
| `grok-4.7-yam` | llm | grok-4.7 | 391 |
| `claude-opus-5-5-yam` | llm | claude-opus-5-5 | 373 |
| `claude-fable-5-2-yam` | llm | claude-fable-5-2 | 182 |
| `gpt-6-2-astra-yam` | llm | gpt-6-2-astra | 166 |
| `gemini-4-hydrogen-yam` | llm | gemini-4-hydrogen | 147 |
| `gemini-4-neon-yam` | llm | gemini-4-neon | 45 |

Trials by action space: `joint_position` 10,535.
Results across all trials: 4,249 wins, 4,289 losses, 1,997 ties; median partial success 0.20.

### `open-track/so101`: SO-101

**Cameras** (640 × 480, H.264, 30 fps):

- `observation.images.head_image`: top camera
- `observation.images.left_image`: wrist camera

**State and action.** `observation.state` (6): five joint positions and the gripper, in the SO-101 LeRobot order. `action` (6): target joint positions in the same order as the state (`action_space` = `joint_position`). `action` is the command that was sent, not a measured result.

**Policies**

| Policy | Kind | Model | Trials |
|---|---|---|---|
| `groot-n17-so101` | vla | [hqfang/groot-so100_101](https://huggingface.co/hqfang/groot-so100_101) | 270 |
| `molmoact2-so101` | vla | [allenai/MolmoAct2-SO100_101](https://huggingface.co/allenai/MolmoAct2-SO100_101) | 267 |
| `g05-so101` | vla | [OpenGalaxea/G05](https://huggingface.co/OpenGalaxea/G05) | 258 |
| `lingbot-molmoact2-so101` | vla | [RoboColosseum/LingBot-MolmoAct2-So101](https://huggingface.co/RoboColosseum/LingBot-MolmoAct2-So101) | 258 |
| `pi05-so101` | vla | [hqfang/pi05-so100_101](https://huggingface.co/hqfang/pi05-so100_101) | 250 |
| `claude-opus-5-5-so101` | llm | claude-opus-5-5 | 223 |
| `gpt-6-astra-so101` | llm | gpt-6-astra | 221 |
| `gpt-6-2-astra-so101` | llm | gpt-6-2-astra | 221 |
| `grok-4.7-so101` | llm | grok-4.7 | 215 |
| `claude-fable-5-2-so101` | llm | claude-fable-5-2 | 193 |
| `gemini-4-hydrogen-so101` | llm | gemini-4-hydrogen | 114 |
| `gemini-4-neon-so101` | llm | gemini-4-neon | 64 |

Trials by action space: `joint_position` 2,554.
Results across all trials: 787 wins, 840 losses, 927 ties; median partial success 0.10.

### Evaluation results (all three Open track folders): `meta/robocolosseum/episodes.parquet`

One row per episode, joined on `episode_index`:

| Column | Meaning |
|---|---|
| `run_id`, `comparison_id`, `side` | Trial and comparison identifiers; `side` is `A` or `B` |
| `opponent_episode_index` | The other trial of the comparison in this dataset (null if it is not included) |
| `policy`, `model_kind`, `model_repo`, `model_name`, `model_revision` | Policy as named on the leaderboard; `model_kind` is `vla` (open weights, `model_repo` on Hugging Face) or `llm` (an API model driving the arm) |
| `action_space`, `control_hz` | How the policy's actions are interpreted |
| `instruction` | The prompt |
| `scene`, `site`, `country` | Scene label typed by the evaluator, evaluating site, country where recorded |
| `evaluator_id` | Pseudonymous evaluator (or station) ID |
| `created_at`, `started_at`, `ended_at` | UTC times (`started_at`/`ended_at` exist from 3 Nov 2026) |
| `partial_success`, `success` | The evaluator's score for this trial (0–1) and full success |
| `preference`, `result` | The comparison's verdict (`A`, `B`, `tie`) and this trial's `win`, `loss` or `tie` |
| `task_difficulty` | Evaluator's difficulty rating, 1–10 |
| `evaluator_note` | The evaluator's note on the comparison (free text, covers both trials) |
| `frames`, `capture_span_s`, `capture_time_in_pauses_over_1s` | Length in frames, real duration, and time spent in pauses longer than 1 s |
| `faces_blurred_frames` | Per camera, frames in which at least one face was blurred |
| `on_public_leaderboard` | Whether the policy appears on the public leaderboard |

## Fine-tune track

Each task has a set of human demonstrations; each model is fine-tuned on them and run about 25 times on the task, and
operators score each trial on the task's steps. Folders are named `<robot>-<task>-<model>-evals`.

| Path | Robot | Folders | Trials | Tasks | Layout |
|---|---|---|---|---|---|
| `fine-tune/bimanual-yam-<task>-<model>-evals` | Bimanual YAM | 25 | 585 | cups, drawer, dustpan, microwave, tray | LeRobot v3.0 in `<run>/dataset/` (top camera 640 × 360, wrist cameras 640 × 480, 30 fps, 14-D state and action); per-trial MP4s in `<run>/videos/`; scores per trial and subtask in `<run>/episode_logs.json`, the task's subtasks in `annotation_<task>.yaml` |
| `fine-tune/g1-<task>-<model>-evals` | Unitree G1 | 26 | 653 | carry box, fold towel, hang keys, load clothes into the washing machine, plate into rack | LeRobot v3.0 at the folder root (head camera 640 or 1280 × 480, two wrist cameras, 30 fps, 29-D state, 39-D action); model and checkpoint per episode in `meta/episodes/`; per-trial scores are not included. Carry box has a second GR00T run with a 640-px head camera |
| `fine-tune/droid-finetuning-<task>-<model>-evals` | Franka (DROID setup) | 25 | 613 | close laptop, mug on coaster, open drawer, put marker, towel in basket | LeRobot v3.0 at the folder root (three cameras 640 × 360, 30 fps, 8-D state and action); `success`, `score` and `note` per episode in `meta/episodes/` |
| `fine-tune/so101-finetuning-rollouts` | SO-101 | 1 | 625 | cube drawer, screwdriver box to table, stack cubes, stack white bowls, upright bottle | `<task>/<model>/front/` and `wrist/` MP4s per trial (640 × 480, 30 fps); every trial's score in `results.csv`; LeRobot v3.0 datasets with state and action for 300 of the trials in `<task>/<model>/dataset/` |

Models, by folder name: `pi05` (π0.5), `g05` (G0.5), `gr00t`/`groot` (GR00T N1.7), `molmoact2` (MolmoAct2),
`lingbot` (LingBot-VLA v2) and, on G1, `galaxea`. The LeRobot folders load like the Open track ones (`root=f"{local}/fine-tune/<folder>"`, or `<folder>/<run>/dataset` for the Bimanual YAM runs).

## Privacy: face blurring

People appear in these recordings: evaluators, and bystanders in shared rooms, offices and canteens. Before release, every
frame of every camera went through a face detector (an RF-DETR face model) and every detected face was blurred, with a 15 %
margin and the blur held a few frames before and after each detection. The detector ran on all frames, with a minimum face
size of 8 px. In the Open track folders, at least one face was blurred in 3,048,101 frames.

Automatic detection is not perfect: it can miss faces that are very small, turned away or motion-blurred, and it also
blurs some things that only look like faces (posters, toys, objects on the table). If you find an identifiable face that
was not blurred, please open a discussion on this repository and we will fix it.

Evaluator identities are replaced by pseudonymous IDs. Image statistics in `meta/stats.json` were computed on the recordings
before blurring (the difference is negligible).

## Quality checks

- Blurred videos have the same frame count and resolution as the recordings, and their frames keep the recordings'
  timestamps.
- Open track: every file matches the checksum recorded when the robot uploaded it; data rows, `meta/info.json` and every camera have the same number of frames; `timestamp` equals
  `frame_index / fps`; capture time increases strictly; states and actions are finite; no camera is frozen while the robot
  moves, and none is black. Trials that failed a check are left out. Each folder was loaded with LeRobot 0.6.1 and decoded
  frames were compared with the blurred per-trial videos: identical.

## Limitations

- Prompts and scene labels are free text typed by evaluators, with typos and mixed languages.
- Scores are one evaluator's judgement, and evaluators differ in how they score.
- Policies differ in action space and control rate; see `action_space` and `control_hz`.
- Not included: trials of policies that are not on the public leaderboard, trials recorded in other formats or frame
  rates, and Fine-tune results that were imported without video.

## License

Apache 2.0, the same license as the RoboColosseum demonstration datasets.

## Citation

```bibtex
@article{nguyen2026robocolosseum,
  title={RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild},
  author={Nguyen, Tan Sang and Wang, Yi Ru and Shailesh, Shailesh and Yang, Gang and Hu, Jiamo and Jiang, Jianuo and Fang, Haoquan and Ren, Zhongzheng and Luo, Zhongyi and Chong, Ian and Tung, Aaron and Pravisani, Santiago and others},
  journal={arXiv preprint arXiv:2611.02497},
  year={2026}
}
```
