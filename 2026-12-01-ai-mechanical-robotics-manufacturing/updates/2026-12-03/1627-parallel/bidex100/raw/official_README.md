---
pretty_name: BiDex-100
language:
  - en
license: other
tags:
  - robotics
  - robot-learning
  - imitation-learning
  - simulation
  - bimanual-manipulation
  - dexterous-manipulation
  - lerobot
---

<p align="center">
  <img src="https://raw.githubusercontent.com/robbyant-research/BiDex-100/gh-pages/static/images/title.png" alt="BiDex-100" width="760">
</p>

<p align="center">
  <strong>A comprehensive benchmark for bimanual dexterous manipulation across 100+ simulation tasks</strong>
</p>

<p align="center">
  <a href="https://robbyant-research.github.io/BiDex-100/"><img alt="Project Website" src="https://img.shields.io/badge/Project-Website-blue"></a>
  <a href="https://arxiv.org/abs/2610.25459"><img alt="arXiv: 2610.25459" src="https://img.shields.io/badge/arXiv-2610.25459-B31B1B?logo=arxiv&logoColor=white"></a>
  <a href="https://github.com/robbyant-research/BiDex-100"><img alt="GitHub Code" src="https://img.shields.io/badge/GitHub-Code-181717?logo=github&logoColor=white"></a>
  <a href="https://huggingface.co/datasets/Robbyant-Research/BiDex-100"><img alt="Dataset on Hugging Face" src="https://img.shields.io/static/v1?label=%F0%9F%A4%97%20Dataset&message=HuggingFace&color=yellow"></a>
  <a href="https://modelscope.cn/datasets/Robbyant-Research/BiDex-100"><img alt="Dataset on ModelScope" src="https://img.shields.io/static/v1?label=Dataset&amp;message=ModelScope&amp;color=purple&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyMCAyMCI%2BPHBhdGggZD0iTTAsOS4zMzU3NTY3Nzg3MTcwNDFMMi4yOTA0MjcyLDkuMzM1NzU2Nzc4NzE3MDQxTDIuMjkwNDI3MiwxMS42NjI1MDQ2Nzg3MTcwNDJMMCwxMS42NjI1MDQ2Nzg3MTcwNDJMMCw5LjMzNTc1Njc3ODcxNzA0MVpNOC44NTM4ODE4LDExLjY2MjUwNDY3ODcxNzA0MkwxMS4xNDUxNzksMTEuNjYyNTA0Njc4NzE3MDQyTDExLjE0NTE3OSwxMy45ODc0ODYzNzg3MTcwNEw4Ljg1Mzg4MTgsMTMuOTg3NDg2Mzc4NzE3MDRMOC44NTM4ODE4LDExLjY2MDczOTY3ODcxNzA0MUw4Ljg1Mzg4MTgsMTEuNjYyNTA0Njc4NzE3MDQyWk0xNS43MjYwMzMsMTMuOTg3NDg2Mzc4NzE3MDRMMTMuNDM1NjA2LDEzLjk4NzQ4NjM3ODcxNzA0TDEzLjQzNTYwNiwxNS45OTk5OTk5Nzg3MTcwNEwxNy43MDg2MzMsMTUuOTk5OTk5OTc4NzE3MDRMMTcuNzA4NjMzLDExLjY2MDczOTY3ODcxNzA0MUwxNS43MjYwMzEsMTEuNjYwNzM5Njc4NzE3MDQxTDE1LjcyNjAzMywxMy45ODc0ODYzNzg3MTcwNFoiIGZpbGw9IiM2MjRBRkYiLz48cGF0aCBkPSJNMTEuMTQ1MTgsOS4zMzY2NjM1MjA3MDAwNzNMMTMuNDM1NjA3LDkuMzM2NjYzNTIwNzAwMDczTDEzLjQzNTYwNywxMS42NjI1Mjc4MjA3MDAwNzRMMTEuMTQ1MTgsMTEuNjYyNTI3ODIwNzAwMDc0TDExLjE0NTE4LDkuMzM2NjYzNTIwNzAwMDczWk0wLDcuMDEyNTY0NDIwNzAwMDczTDIuMjkwNDI3LDcuMDEyNTY0NDIwNzAwMDczTDIuMjkwNDI3LDkuMzM3NTQ2MTIwNzAwMDc0TDAsOS4zMzc1NDYxMjA3MDAwNzRMMCw3LjAxMjU2NDQyMDcwMDA3M0wwLDcuMDEzNDQ2ODg2MjEwMDczTDAsNy4wMTI1NjQ0MjA3MDAwNzNaIiBmaWxsPSIjMzZDRkQxIi8%2BPHBhdGggZD0iTTE3LjcwODcwMzk5NDc1MDk3Nyw5LjMzNTc1Njc3ODcxNzA0MUwyMC4wMDAwMDAxOTQ3NTA5NzgsOS4zMzU3NTY3Nzg3MTcwNDFMMjAuMDAwMDAwMTk0NzUwOTc4LDExLjY2MjUwNDQ3ODcxNzA0MUwxNy43MDk1NzMzNDQ3MzA5NzcsMTEuNjYyNTA0NDc4NzE3MDQxTDE3LjcwOTU3MzM0NDczMDk3Nyw5LjMzNTc1NzcyMTUyMjEwMkwxNy43MDg3MDM5OTQ3NTA5NzcsOS4zMzU3NTY3Nzg3MTcwNDFaIiBmaWxsPSIjNjI0QUZGIi8%2BPHBhdGggZD0iTTE3LjcwODcwMzk5NDc1MDk3Nyw3LjAxMjU2NDQyMDcwMDA3M0wyMC4wMDAwMDAxOTQ3NTA5NzgsNy4wMTI1NjQ0MjA3MDAwNzNMMjAuMDAwMDAwMTk0NzUwOTc4LDkuMzM3NTQ2MTIwNzAwMDc0TDE3LjcwOTU3MzM0NDczMDk3Nyw5LjMzNzU0NjEyMDcwMDA3NEwxNy43MDk1NzMzNDQ3MzA5NzcsNy4wMTI1NjQ0MjA3MDAwNzNMMTcuNzA5NTczMzQ0NzMwOTc3LDcuMDEzNDQ2ODg2MjEwMDczTDE3LjcwODcwMzk5NDc1MDk3Nyw3LjAxMjU2NDQyMDcwMDA3M1oiIGZpbGw9IiMzNkNGRDEiLz48cGF0aCBkPSJNMTMuNDM1NDgzOTMyNDk1MTE3LDVMMTMuNDM1NDgzOTMyNDk1MTE3LDcuMDEyNTEzMkwxNS43MjU5MTA5MzI0OTUxMTgsNy4wMTI1MTMyTDE1LjcyNTkxMDkzMjQ5NTExOCw5LjMzNzQ5NDlMMTcuNzA4NTEzNzMyNDk1MTE3LDkuMzM3NDk0OUwxNy43MDg1MTM3MzI0OTUxMTcsNUwxMy40MzU0ODM5MzI0OTUxMTcsNVoiIGZpbGw9IiM2MjRBRkYiLz48cGF0aCBkPSJNNi41NjI0Nzc1ODg2NTM1NjQ1LDkuMzM1NzU2Nzc4NzE3MDQxTDguODUzNzczNzg4NjUzNTY0LDkuMzM1NzU2Nzc4NzE3MDQxTDguODUzNzczNzg4NjUzNTY0LDExLjY2MjUwNDQ3ODcxNzA0MUw2LjU2MjQ3NzU4ODY1MzU2NDUsMTEuNjYyNTA0NDc4NzE3MDQxTDYuNTYyNDc3NTg4NjUzNTY0NSw5LjMzNTc1Njc3ODcxNzA0MVoiIGZpbGw9IiMzNkNGRDEiLz48cGF0aCBkPSJNNC4yNzM3NjI3ODM0OTYwOTQsNy4wMTI1MTMyTDYuNTY0MTg5ODgzNDk2MDk0LDcuMDEyNTEzMkw2LjU2NDE4OTg4MzQ5NjA5NCw1TDIuMjkxMTYwNTgzNDk2MDkzOCw1TDIuMjkxMTYwNTgzNDk2MDkzOCw5LjMzNzQ5NDlMNC4yNzM3NjI3ODM0OTYwOTQsOS4zMzc0OTQ5TDQuMjczNzYyNzgzNDk2MDk0LDcuMDEyNTEzMlpNNC4yNzM3NjI3ODM0OTYwOTQsMTEuNjYyNDc2NUwyLjI5MTE2MTA0Nzg5MjQ0MzYsMTEuNjYyNDc2NUwyLjI5MTE2MTA0Nzg5MjQ0MzYsMTUuOTk5MDg4TDYuNTY0MTg5ODgzNDk2MDk0LDE1Ljk5OTA4OEw2LjU2NDE4OTg4MzQ5NjA5NCwxMy45ODY1NzQyTDQuMjczNzYyNzgzNDk2MDk0LDEzLjk4NjU3NDJMNC4yNzM3NjI3ODM0OTYwOTQsMTEuNjYyNDc2NVoiIGZpbGw9IiM2MjRBRkYiLz48L3N2Zz4%3D"></a>
</p>

## Overview

<p align="center">
  <img src="https://raw.githubusercontent.com/robbyant-research/BiDex-100/gh-pages/static/images/figures/overview.png" alt="BiDex-100 benchmark overview" width="92%">
</p>

BiDex-100 evaluates vision-language-action policies on coordinated, bimanual,
dexterous manipulation. It combines declarative task definitions, reproducible
MuJoCo environments, matched in-domain and out-of-domain evaluation, 3D assets,
and 8,080 success-validated demonstrations.

- **106 tasks across five capability axes:** Memory, Long-Horizon,
  Instruction-Following, Limited-Demonstrations, and Generalization.
- **Two bimanual embodiments:** dual Franka FR3 v2 arms and Astribot S1,
  both equipped with dexterous hands.
- **8,080 demonstrations and 6.25M frames:** six synchronized RGB-D streams at
  25 FPS, released as task-level LeRobot v2.1 and v3.0 datasets.
- **58-D unified action space:** 14 arm/end-effector dimensions plus 44
  dexterous-hand joint dimensions.
- **Matched ID/OOD protocol:** deterministic seeds, scene and object shifts,
  predicate-based progress scoring, and a strict score-100 success criterion.

The same trajectories are provided in two LeRobot-compatible layouts:

- `datasets/lerobotv21/`
- `datasets/lerobotv30/`

These directories are alternative representations of the same dataset and should not be counted as separate demonstrations.

## Dataset Overview

| Category | Tasks | Episodes | Frames | Duration |
| --- | ---: | ---: | ---: | ---: |
| Generalization | 40 | 4,000 | 2,720,517 | 30.23 h |
| Instruction Following | 20 | 1,300 | 663,275 | 7.37 h |
| Limited Demonstrations | 26 | 780 | 387,591 | 4.31 h |
| Long Horizon | 10 | 1,000 | 1,242,818 | 13.81 h |
| Memory | 10 | 1,000 | 1,234,772 | 13.72 h |
| **Total** | **106** | **8,080** | **6,248,973** | **69.43 h** |

All trajectories are recorded at 25 FPS.

## Robot Configurations

| Robot type | Number of tasks |
| --- | ---: |
| `dual_fr3v2_sharpa` | 96 |
| `astribot_s1_fixed_sharpa` | 10 |

## Data Modalities

Each task contains six synchronized video streams:

- `observation.images.head_color`
- `observation.images.head_depth`
- `observation.images.left_wrist_color`
- `observation.images.left_wrist_depth`
- `observation.images.right_wrist_color`
- `observation.images.right_wrist_depth`

The videos are stored at 480 × 360 resolution and 25 FPS using H.264 encoding.

The structured observations and actions include:

| Group | Fields |
| --- | --- |
| End-effector state | Absolute poses for both arms, including camera-frame poses |
| Dexterous-hand state | Joint positions and velocities for 44 hand joints |
| Arm state | Joint positions and velocities for 14 arm joints |
| Actions | End-effector poses, 44-dimensional hand commands, and 14-dimensional arm commands |

Exact schemas, dimensions, paths, and data types are recorded in each task's `meta/info.json`.

## Repository Structure

```text
BiDex-100/
├── README.md
├── assets/
│   ├── README.md
│   ├── LICENSE
│   ├── articraft_objects/
│   ├── assembly_objects/
│   ├── astribot_descriptions/
│   ├── libero/
│   └── robocasa_assets/
└── datasets/
    ├── lerobotv21/
    │   ├── Generalization/
    │   ├── Instruction_Following/
    │   ├── Limited_Demonstrations/
    │   ├── Long_Horizon/
    │   └── Memory/
    └── lerobotv30/
        ├── Generalization/
        ├── Instruction_Following/
        ├── Limited_Demonstrations/
        ├── Long_Horizon/
        └── Memory/
```

Each category contains one directory per task. A typical task directory contains:

```text
<task>/
├── data/
├── videos/
└── meta/
    ├── episodes.jsonl
    ├── episodes_stats.jsonl
    ├── info.json
    └── tasks.jsonl
```

The precise data and video paths differ between the two LeRobot layouts. Applications should read the `data_path` and `video_path` templates from `meta/info.json`.

## Storage

| Component | Approximate size |
| --- | ---: |
| `datasets/lerobotv21/` | 95.66 GiB |
| `datasets/lerobotv30/` | 93.89 GiB |
| `assets/` | 5.45 GiB |
| **Complete repository** | **195.00 GiB** |

Download only the representation and categories needed for your experiments when possible.

## Download

Run the download scripts from the [BiDex-100 code repository](https://github.com/robbyant-research/BiDex-100):

```bash
git clone https://github.com/robbyant-research/BiDex-100.git
cd BiDex-100
```

The release is available on [Hugging Face](https://huggingface.co/datasets/Robbyant-Research/BiDex-100) and [ModelScope](https://modelscope.cn/datasets/Robbyant-Research/BiDex-100), with the same three independently downloadable components:

```text
assets/                    compressed simulation asset packs
datasets/lerobotv21/       LeRobot v2.1 datasets
datasets/lerobotv30/       LeRobot v3.0 datasets
```

Download everything from Hugging Face (the default source) and prepare the simulation assets:

```bash
python -m pip install -U huggingface_hub
hf auth login  # omit for public, unauthenticated downloads

bash scripts/download_release.sh all downloads/BiDex-100
bash scripts/setup_assets_links.sh downloads/BiDex-100
```

To download from ModelScope instead, install its CLI and select the source:

```bash
python -m pip install -U modelscope

bash scripts/download_release.sh --source modelscope all downloads/BiDex-100
bash scripts/setup_assets_links.sh downloads/BiDex-100
```

Public ModelScope downloads do not require login. Each component can instead be downloaded separately into the same destination:

```bash
bash scripts/download_release.sh assets downloads/BiDex-100
bash scripts/download_release.sh lerobotv21 downloads/BiDex-100
bash scripts/download_release.sh lerobotv30 downloads/BiDex-100

# The same component selection works with ModelScope.
bash scripts/download_release.sh --source modelscope assets downloads/BiDex-100
bash scripts/download_release.sh --source modelscope lerobotv21 downloads/BiDex-100
bash scripts/download_release.sh --source modelscope lerobotv30 downloads/BiDex-100
```

`scripts/download_assets.sh` and `scripts/download_datasets.sh` remain as convenience wrappers. Run `download_datasets.sh lerobotv21`, `download_datasets.sh lerobotv30`, or `download_datasets.sh all` to fetch one or both dataset formats. The download destination preserves the repository layout shown above.

Both wrappers accept `--source modelscope` before their positional arguments:

```bash
bash scripts/download_assets.sh --source modelscope downloads/BiDex-100
bash scripts/download_datasets.sh --source modelscope all downloads/BiDex-100
```

Set `BIDEX_DOWNLOAD_SOURCE=modelscope` to select ModelScope by default; `--source` overrides this setting. `BIDEX_HF_REPO` and `BIDEX_MODELSCOPE_REPO` override the repository ID for their respective source (both default to `Robbyant-Research/BiDex-100`). Rerun the same command to reuse downloaded files and resume an interrupted download. After downloading, the script checks for all five asset packs or all 106 task directories per selected dataset format, including task metadata, Parquet data, and videos.

The asset setup script accepts either `downloads/BiDex-100` or `downloads/BiDex-100/assets`. It extracts each archive in place, creates the repository links, and recreates the relative aliases used by assembly tasks. It is idempotent, so an interrupted setup can be rerun safely. Alternatively set `BIDEX_ASSETS=/path/to/BiDex-100/assets`. Export `HF_TOKEN` instead of using `hf auth login` in non-interactive environments.

For full simulation installation instructions, see the [setup guide](https://github.com/robbyant-research/BiDex-100/blob/master/docs/DOCUMENT.md#installation).

## Assets

The `assets/` directory contains the scene, object, robot-description, texture, and mesh resources used by the BiDex-100 simulation benchmark.

## License

The trajectory data and metadata in both dataset layouts are licensed under the
**Creative Commons Attribution-NonCommercial 4.0 International License
(CC BY-NC 4.0)**:

- [`datasets/lerobotv21/LICENSE`](datasets/lerobotv21/LICENSE)
- [`datasets/lerobotv30/LICENSE`](datasets/lerobotv30/LICENSE)

Appropriate attribution is required, and commercial use is not permitted
without separate permission.

Asset licensing is component-specific. Original BiDex-100 assets are licensed
under CC BY-NC 4.0, while third-party assets retain their upstream terms. See
[`assets/README.md`](assets/README.md), [`assets/LICENSE`](assets/LICENSE), and
the notices in each asset directory.

## Dataset Limitations

- The trajectories were generated in simulation and may not directly reflect real-world sensing, dynamics, or control noise.
- Performance on these tasks should not be treated as evidence of unrestricted real-world robotic capability.
- The two LeRobot directories contain alternative representations of the same trajectories.
- Users are responsible for reviewing the applicable licenses before redistribution or commercial use.

## Citation

```bibtex
@article{wang2026bidex,
  title={BiDex-100: A Comprehensive Benchmark for Bimanual Dexterous Manipulation Across 100+ Simulation Tasks},
  author={Wang, Yong and Zheng, Kecheng and Zhu, Xing and Xu, Chao and Shen, Yujun and Cai, Shengze},
  journal={arXiv preprint arXiv:2610.25459},
  year={2026}
}
```
