---
license: mit
task_categories:
  - robotics
language:
  - zh
  - en
size_categories:
  - n<1K
tags:
  - robotics
  - embodied-ai
  - multi-agent
  - manipulation
  - benchmark
  - simulation
  - world-model
  - world-action-model
  - mawam
---

<div align="center">

# MA-Bench: Multi-Agent Collaborative Robot Manipulation Benchmark Dataset

<p>
  <a href="https://embodiedcity.github.io/MAWAM/"><img src="https://img.shields.io/badge/Project-Page-2ea44f?style=flat-square" alt="Project Page"></a>
  <a href="https://arxiv.org/abs/2611.29501"><img src="https://img.shields.io/badge/arXiv-2611.29501-b31b1b?style=flat-square" alt="arXiv"></a>
  <a href="https://arxiv.org/pdf/2611.29501"><img src="https://img.shields.io/badge/Paper-PDF-d93025?style=flat-square" alt="Paper PDF"></a>
  <a href="https://huggingface.co/EmbodiedCity/MAWAM"><img src="https://img.shields.io/badge/Checkpoints-MAWAM-ffd21e?style=flat-square&logo=huggingface" alt="MAWAM Checkpoints"></a>
  <a href="https://github.com/EmbodiedCity/MAWAM"><img src="https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github" alt="GitHub"></a>
</p>

**Rongze Tang**<sup>1,3</sup>, **Chenyu Zhou**<sup>2,3</sup>, **Jianjie Fang**<sup>4</sup>, **Ziming Liu**<sup>4</sup>, **Zhaolu Wang**<sup>3</sup>, **Ziyou Wang**<sup>4</sup>,  
**Xvyuan Liu**<sup>4</sup>, **Wei Wu**<sup>5</sup>, **Chen Gao**<sup>3,4,&dagger;</sup>, **Yong Li**<sup>4</sup>, **Zhibo Chen**<sup>1,3,&dagger;</sup>

<sup>1</sup>University of Science and Technology of China &nbsp;&middot;&nbsp; <sup>2</sup>Nanjing University &nbsp;&middot;&nbsp; <sup>3</sup>Zhongguancun Academy  
<sup>4</sup>Tsinghua University &nbsp;&middot;&nbsp; <sup>5</sup>Manifold AI  
<sup>&dagger;</sup>Corresponding authors: `chgao96@gmail.com`, `chenzhibo@ustc.edu.cn`

<br>
<img src="https://embodiedcity.github.io/MAWAM/static/images/harness.png" alt="MA-Task Harness and MA-Bench Overview" width="96%">

</div>

---

## Overview

**MA-Bench** is the dual-robot collaborative manipulation benchmark introduced in [**MAWAM: Joint Imagination for Collaborative Robot Manipulation with a Multi-Agent World Action Model**](https://arxiv.org/abs/2611.29501).

Designed along three formal axes of *multi-agent-necessary* manipulation — **Complementarity (*Why*)**, **Temporal Coupling (*When*)**, and **Embodiment (*Who*)** — and constructed via **MA-Task Harness**, this dataset provides **700 synchronized multi-robot expert demonstration pairs** (100 episodes per task across 7 tasks, totaling **852,514 synchronized joint control steps**).

- **Multi-Agent-Necessary Coverage**: Spans spatial handoffs, cross-table partial observability (information asymmetry), partially synchronous hold-and-act, and synchronous $SE(3)$ / dynamic co-manipulation.
- **Homogeneous & Heterogeneous Teams**: Covers dual ALOHA teams (`ALOHA + ALOHA`) as well as heterogeneous pairings (`Panda + ALOHA` and `Panda + UR5`), preserving native per-robot observations and action dimensions.
- **Synchronized Multi-View Video & Actions**: Every episode aligns both robots' egocentric RGB camera streams (`head`, `wrist` / `left_wrist`, `right_wrist`) with joint control ticks and hierarchical global + role-specific language instructions.

---

## Tasks & Roles

| Task | Directory | Why (Complementarity) | When (Timing) | `agent_a` Role | `agent_b` Role | Episodes | Joint Control Steps |
| --- | --- | --- | --- | --- | --- | ---: | ---: |
| **Joint bowl placing** | [`tasks/joint_bowl_placing`](tasks/joint_bowl_placing) | Spatial | Asynchronous | ALOHA: pick bowl & place into handoff zone | ALOHA: receive bowl & place at goal | 100 | 228,916 |
| **Find common color** | [`tasks/find_common_color`](tasks/find_common_color) | Information | Asynchronous | ALOHA: pick shared-color block (side A) | ALOHA: pick shared-color block (side B) | 100 | 33,570 |
| **Hold and scan** | [`tasks/hold_and_scan`](tasks/hold_and_scan) | Spatial | Partially sync. | ALOHA: pick & hold target box | ALOHA: align & hold scanner on box | 100 | 141,328 |
| **Open door, place pot** | [`tasks/open_door_place_pot`](tasks/open_door_place_pot) | Capability | Partially sync. | Panda: open & hold spring-loaded door | ALOHA: dual-arm lift & place pot inside | 100 | 156,532 |
| **Lift tray, keep blocks** | [`tasks/lift_tray_keep_objects`](tasks/lift_tray_keep_objects) | Capability | Synchronous | ALOHA: co-lift tray (side A) | ALOHA: co-lift tray (side B) | 100 | 100,568 |
| **Lift tray, pour food** | [`tasks/lift_tray_pour_food`](tasks/lift_tray_pour_food) | Capability | Synchronous | ALOHA: co-lift & tilt tray to pour | ALOHA: co-lift & tilt tray to pour | 100 | 97,100 |
| **Pour and catch** | [`tasks/pour_and_catch`](tasks/pour_and_catch) | Capability | Synchronous | Panda: tilt hopper to pour spheres | UR5: track stream with catching cup | 100 | 94,500 |
| **Total** | — | — | — | — | — | **700** | **852,514** |

> **Dataset Notes**:
> - `find_common_color` provides 100 balanced episodes across five target color categories (red, orange, yellow, blue, purple; 20 pairs each).
> - `lift_tray_keep_objects` demonstrations use the single-ball training scene setup (evaluated on stacked blocks in MA-Bench).

---

## Repository Structure

All seven tasks follow an identical layout: each task directory contains one `instructions.json` and 100 episode folders numbered `episode0` through `episode99` (unpadded decimal). Each episode contains `agent_a/` and `agent_b/`, each holding `trajectory.h5` and per-camera MP4 videos under `videos/`.

```text
EmbodiedCity/MA-Bench/
├── README.md
└── tasks/
    ├── joint_bowl_placing/
    │   ├── instructions.json
    │   └── episode0/ ... episode99/
    │       ├── agent_a/
    │       │   ├── trajectory.h5
    │       │   └── videos/
    │       │       ├── head.mp4
    │       │       ├── left_wrist.mp4
    │       │       └── right_wrist.mp4
    │       └── agent_b/
    │           ├── trajectory.h5
    │           └── videos/
    │               ├── head.mp4
    │               ├── left_wrist.mp4
    │               └── right_wrist.mp4
    ├── find_common_color/
    ├── hold_and_scan/
    ├── open_door_place_pot/
    ├── lift_tray_keep_objects/
    ├── lift_tray_pour_food/
    └── pour_and_catch/
```

---

## Data Format

### Instructions (`instructions.json`)

Each task's `instructions.json` contains four fields shared across all 100 episodes of that task:
- `task`: canonical task directory name.
- `instruction`: team-level global task instruction ($g$).
- `agent_a` / `agent_b`: role-specific local instructions ($\ell^A, \ell^B$).

### Egocentric Camera Videos (`videos/`)

- **Dual-arm ALOHA**: `head.mp4`, `left_wrist.mp4`, `right_wrist.mp4` (3 views).
- **Single-arm Panda / UR5**: `head.mp4`, `wrist.mp4` (2 native views).

### Trajectory Schema (`trajectory.h5`)

| HDF5 Path / Attribute | Description |
| --- | --- |
| `/action` | Shape `(N, D)` native per-agent control actions synchronized across both roles for all `N` ticks (`D = 14` for ALOHA, `D = 8` for Panda, `D = 7` for UR5 in `pour_and_catch`). |
| `/tick` | Length-`N` integer control tick index starting at `0`. |
| `/video_tick/<view>` | Control tick index corresponding to each frame of `videos/<view>.mp4` (e.g., `video_tick/head`). |
| Attr `scene_seed`, `control_hz` | Simulation scene seed and control frequency (25 Hz). |

> **Synchronization Tip**: Control actions are recorded at 25 Hz across all tasks, while video capture rates vary by task (e.g., 25 Hz for `joint_bowl_placing`, 6.25 Hz for `open_door_place_pot`). Always index `/action` via `/video_tick/<view>` to align video frames with exact control steps.

---

## Download & Quickstart

### Download a single task or the full benchmark

```bash
pip install -U huggingface_hub

# Example: download Open door, place pot only
hf download EmbodiedCity/MA-Bench \
  --repo-type dataset \
  --include "tasks/open_door_place_pot/*" \
  --local-dir ./ma_bench

# Or download all 7 tasks
hf download EmbodiedCity/MA-Bench \
  --repo-type dataset \
  --local-dir ./ma_bench
```

### Read synchronized videos and actions in Python

```bash
pip install h5py opencv-python
```

```python
from pathlib import Path
import cv2
import h5py

episode = Path("ma_bench/tasks/joint_bowl_placing/episode80")

for role in ("agent_a", "agent_b"):
    folder = episode / role
    with h5py.File(folder / "trajectory.h5", "r") as traj:
        tick = int(traj["video_tick/head"][0])
        action = traj["action"][tick]
    cap = cv2.VideoCapture(str(folder / "videos" / "head.mp4"))
    ok, frame = cap.read()
    cap.release()
    if not ok:
        raise RuntimeError(f"Failed to decode first head frame for {role}")
    print(role, f"tick={tick}", f"action={action.shape}", f"frame={frame.shape}")
```

---

## Related Resources

- **Model Checkpoints (MAWAM)**: [EmbodiedCity/MAWAM](https://huggingface.co/EmbodiedCity/MAWAM)
- **Project Page & Demos**: [embodiedcity.github.io/MAWAM](https://embodiedcity.github.io/MAWAM/)
- **Paper**: [arXiv:2611.29501](https://arxiv.org/abs/2611.29501) ([PDF](https://arxiv.org/pdf/2611.29501))
- **GitHub Repository**: [github.com/EmbodiedCity/MAWAM](https://github.com/EmbodiedCity/MAWAM)

---

## License & Acknowledgements

- This dataset is released under the **MIT** license.
- Built on simulation infrastructure adapted from [RoboTwin](https://github.com/TianxingChen/RoboTwin), [SAPIEN](https://sapien.ucsd.edu/), and [ALOHA](https://tonyzhaozh.github.io/aloha/).

---

## Citation

```bibtex
@article{tang2026mawam,
  title   = {MAWAM: Joint Imagination for Collaborative Robot Manipulation
             with a Multi-Agent World Action Model},
  author  = {Rongze Tang and Chenyu Zhou and Jianjie Fang and Ziming Liu and
             Zhaolu Wang and Ziyou Wang and Xvyuan Liu and Wei Wu and
             Chen Gao and Yong Li and Zhibo Chen},
  journal = {arXiv preprint arXiv:2611.29501},
  year    = {2026}
}
```
