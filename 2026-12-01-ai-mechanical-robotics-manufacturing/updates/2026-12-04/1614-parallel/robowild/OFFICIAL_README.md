---
pretty_name: RoboWild
license: apache-2.0
tags:
  - robotics
  - simulation
  - openusd
  - isaac-sim
  - isaac-lab
---

# RoboWild

[🏠 Homepage](https://robowild.xlang.ai) · [📄 Paper](https://huggingface.co/datasets/xlangai/RoboWild/blob/main/RoboWild.pdf) · [📊 Slides](https://docs.google.com/presentation/d/1VMG5HpbCefa9syTL6qDlzPQjGyknmAiw9wQr1JHTIfQ/edit?usp=sharing) · [💻 Code](https://github.com/xlang-ai/RoboWild)

RoboWild agents use robots to carry out tasks across 38 simulated environments.
This dataset contains the OpenUSD scenes, objects, robot models, and materials that the benchmark loads in Isaac Lab.

## Download the assets

From your workspace directory, use Git LFS to download the assets and set `ASSETS_DIR` for the current shell.

```bash
git lfs install
git clone https://huggingface.co/datasets/xlangai/RoboWild robowild_assets
export ASSETS_DIR="$PWD/robowild_assets"
```

To set up the simulator and run your first task, follow the [RoboWild installation guide](https://github.com/xlang-ai/RoboWild/blob/main/docs/installation.md).

## Repository layout

| Directory | Contents |
| --- | --- |
| `scenes/` | `scene01` through `scene38`, with source and split USD scenes, YAML configuration, and behavior scripts |
| `objects/` | Reusable objects, room backgrounds, textures, and object scripts |
| `robots/` | Models and configurations for Dexmate Vega-1, Mobile ALOHA, Franka Mobile, and Unitree G1 |
| `materials/` | Shared material definitions |
| `utils/` | Shared USD layers |
| `.ci/` | Scene conversion and dependency records |

## License and third-party assets

This repository is licensed under the **Apache License 2.0** (see [`LICENSE`](https://huggingface.co/datasets/xlangai/RoboWild/blob/main/LICENSE)). Third-party assets under `objects/`, `robots/`, and `materials/` retain their respective upstream licenses and attributions (see [`NOTICE`](https://huggingface.co/datasets/xlangai/RoboWild/blob/main/NOTICE)).
