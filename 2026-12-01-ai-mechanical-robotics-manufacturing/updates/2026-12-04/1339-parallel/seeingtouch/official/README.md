---
license: cc-by-4.0
task_categories:
- robotics
tags:
- LeRobot
- robotics
- tactile
- visuotactile
- manipulation
- contact-rich
- imitation-learning
pretty_name: SeeingTouch Demonstrations
size_categories:
- 100K<n<1M
---

# SeeingTouch demonstrations

This dataset holds the 600 real-robot teleoperated demonstrations used in **SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation**.

[Project page](https://seeingtouch.github.io/) · [Code](https://github.com/ZhangZhiyuanZhang/SeeingTouch) · [Models](https://huggingface.co/ZhiyuanZhangZhiyuan/SeeingTouch-Models) · arXiv (coming soon)

Zhiyuan Zhang, Md Rakibul Islam Prince, Katherine Pesetski, Davood Soleymanzadeh, Bihao Zhang, Jiuzhou Lei, Yicong Wang,
Parth Yadav, Adyaa Khera, Cyrus Chan, Beiwen Li, Xiao Liang, Minghui Zheng, Yu She (Purdue University, Texas A&M University,
University of Georgia).

## Summary

| | |
|---|---|
| Episodes | 600 (6 tasks × 100) |
| Frames | 279,217 at 30 fps |
| Size | about 20 GB (19.97 GB, 18.6 GiB) |
| Format | LeRobotDataset v3.0: 60 blocks of 10 episodes each, stored unchanged from recording |
| LED conditions | per task: 50 LED-on and 50 LED-off episodes, collected in alternating blocks of 10 |
| Splits | the paper's exact split: per task and condition, 45 train and 5 validation episodes (one per block) |
| Licence | CC BY 4.0 |

| Task | Key | LED-on episodes | LED-on frames | LED-off episodes | LED-off frames | Folder |
|---|---|---|---|---|---|---|
| Peg-in-Hole Insertion | `peg` | 50 | 22,937 | 50 | 21,307 | `seeing_touch_peg_abab_100/` |
| Three-Prong Power Adapter Insertion | `adapter` | 50 | 27,648 | 50 | 24,271 | `seeing_touch_adapter_abab_100/` |
| Elastic Clip Removal | `clip` | 50 | 21,871 | 50 | 19,554 | `seeing_touch_clip_abab_100/` |
| Gear Assembly | `gear` | 50 | 23,446 | 50 | 21,558 | `seeing_touch_gear_abab_100/` |
| Two-Prong Power Plug Insertion | `plug` | 50 | 22,375 | 50 | 20,832 | `seeing_touch_plug_abab_100/` |
| USB Insertion | `usb` | 50 | 27,873 | 50 | 25,545 | `seeing_touch_usb_abab_100/` |

## LED-on versus LED-off

SeeingTouch shows the DM-Tac contact map on a 13×9 RGB LED matrix on the gripper. The wrist camera observes that matrix, so a
vision-only policy can perceive touch.

- **LED-on** (`vision_led`, even blocks 000, 002, …, 008): the display is lit with the live contact map (fixed range [0, 0.8],
  rainbow colormap). SeeingTouch and SeeingTouch-WAM are trained on these episodes. The raw DM-Tac map is still recorded,
  under `analysis.dmtac_depth`, so LED policies cannot consume it by accident.
- **LED-off** (`vision_depth`, odd blocks 001, …, 009): the same setup with the display dark. The raw DM-Tac map is recorded as
  `observation.dmtac_depth`. The Vision baseline, the tactile-encoder baselines and the VAE teachers use these episodes.

The two conditions alternated in blocks of 10 demonstrations (ABAB…), to reduce temporal and operator-related bias. They share
the same task configurations and object-placement protocol.

## Hardware and modalities

**Hardware** (from the paper):
- 6-DoF reBot B601 arm with a parallel gripper;
- Intel RealSense D415 front camera and D405 wrist camera, both 640×480 RGB at 30 Hz;
- DM-Tac visuotactile sensor on one finger;
- 13×9 RGB LED matrix driven by an RP2040 microcontroller, in the lower part of the wrist view.

| Feature | Type / shape | Meaning |
|---|---|---|
| `observation.images.front`, `observation.images.wrist` | video (AV1 MP4), 480×640×3 | RGB cameras. In LED-on blocks the wrist view shows the LED display. |
| `observation.state` | float32 (7) | joint positions (deg) and gripper; the policy input |
| `action` | float32 (7) | teleoperation target joint positions; the policy target |
| `observation.follower_joint_deg`, `action.follower_target_deg` | float32 (7) | raw follower joints and targets (deg) |
| `analysis.dmtac_depth` (LED-on) / `observation.dmtac_depth` (LED-off) | float32 (240×320) | raw DM-Tac deformation map (SDK units, unclipped) |
| `observation.dmtac_*` | int64 / float32 / uint8 | DM-Tac timestamp, frame id, age, validity, repeated-content flag |
| `observation.led_*` | int64 / uint8 | the DM-Tac frame shown on the LED, controller ACK time, LED mode, verification flag |
| `observation.*_timestamp_ns`, `observation.front_valid`, `observation.wrist_valid` | int64 / uint8 | monotonic host timestamps (capture-return, not exposure) and camera validity |
| `timestamp`, `frame_index`, `episode_index`, `index`, `task_index` | LeRobot standard | task strings: `peg`, `adapter`, `clip`, `gear`, `plug`, `usb` |

Each block also has a `seeing_touch.json` that records the acquisition contract and the exact LED mapping, plus the block,
order and success criterion. The `protocol/` folders hold the collection protocol: block order and per-block plans.

## Layout

```
seeing_touch_<task>_abab_100/
  <task>/vision_led/block_000 … block_008      LED on  (5 blocks × 10 episodes)
  <task>/vision_depth/block_001 … block_009    LED off (5 blocks × 10 episodes)
    block_NNN/data/chunk-000/file-*.parquet    frame table
    block_NNN/videos/observation.images.{front,wrist}/chunk-000/file-*.mp4
    block_NNN/meta/                            LeRobot v3.0 metadata (info, stats, tasks, episodes)
    block_NNN/seeing_touch.json                acquisition contract and conditions
  protocol/                                    collection protocol
release/episodes.csv                           one row per episode: task, mode, LED on/off, block, episode, frames, fps, split
release/splits/<task>_<mode>.json              the paper's 45/5 train/validation episodes
release/dataset_index.json                     episode-index hashes used by the code to verify a rebuilt index
```

## Loading

```bash
hf download ZhiyuanZhangZhiyuan/SeeingTouch --repo-type dataset --local-dir data
# one task: add  --include "seeing_touch_peg_abab_100/*" --include "release/*"
```

Each block is a complete LeRobotDataset v3.0. With upstream LeRobot (tested with commit `4aaff99b`):

```python
from lerobot.datasets.lerobot_dataset import LeRobotDataset
ds = LeRobotDataset("seeingtouch/peg_vision_led_block_000",
                    root="data/seeing_touch_peg_abab_100/peg/vision_led/block_000")
x = ds[100]   # images (3, 480, 640), observation.state (7,), action (7,), analysis.dmtac_depth (240, 320)
```

With the [SeeingTouch code](https://github.com/ZhangZhiyuanZhang/SeeingTouch), which builds the paper's validated index, caches and splits:

```bash
export SEEINGTOUCH_DATA=$PWD/data
seeingtouch prepare --task peg --mode vision_led
SEEINGTOUCH_DATA=$PWD/data pytest -q -m data    # verifies that index hashes and splits reproduce
```

The blocks are intentionally **not merged** into one dataset per task. Upstream `aggregate_datasets` cannot currently merge the
2-D float32 depth column, and re-encoding the videos would be lossy.

## Collection and processing

- Teleoperated demonstrations recorded at 30 Hz.
- All 600 episodes used in the paper are included (all 60 blocks).
- Parquet, video and LeRobot metadata files are byte-identical to the recordings. The `seeing_touch.json` and protocol sidecars were
  rewritten only to replace absolute workstation paths with dataset-relative ones.
- Before release, the files were checked for personal metadata: Parquet key-value metadata, MP4 container tags and every text
  sidecar. Frames sampled at 1 fps from all front and wrist videos were also screened for people and faces.

## Known limitations

- A single robot, camera placement, lab scene and tactile sensor. The data are not intended for cross-embodiment use without adaptation.
- Depth values are raw DM-Tac SDK units (`contract.units`: unverified physical units), not millimetres.
- Timestamps are monotonic host capture-return times, not exposure times. Cross-stream alignment uses these timestamps.
- Demonstrations come from teleoperation and vary in speed and strategy. Episodes carry no success labels.
- Cross-sensor (GelSight Mini, FlexiTac) and evaluation rollouts from the paper are **not** part of this dataset.

## Licence and citation

The dataset is released under **CC BY 4.0**.

```bibtex
@misc{zhang2026seeingtouch,
  title        = {{SeeingTouch}: Grounding Touch in Vision for Contact-Rich Manipulation},
  author       = {Zhang, Zhiyuan and Prince, Md Rakibul Islam and Pesetski, Katherine and Soleymanzadeh, Davood and
                  Zhang, Bihao and Lei, Jiuzhou and Wang, Yicong and Yadav, Parth and Khera, Adyaa and Chan, Cyrus and
                  Li, Beiwen and Liang, Xiao and Zheng, Minghui and She, Yu},
  year         = {2026},
  howpublished = {\url{https://seeingtouch.github.io/}}
}
```

Contact: zhan5570@purdue.edu, shey@purdue.edu (corresponding author).
