---
license: mit
pretty_name: Neso-18K
language:
- en
tags:
- robotics
- libero
- multimodal
size_categories:
- 10K<n<100K
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*.parquet
dataset_info:
  features:
  - name: id
    dtype: string
  - name: images
    list: image
  - name: messages
    dtype: string
---

# Neso-18K

This dataset contains 18,249 successful robot trajectories selected from reinforcement learning rollouts across ten LIBERO Spatial scenes. Each row contains one dialogue and its observations. The training split includes 16,954 full-task trajectories, 609 picking subtasks, and 686 placing subtasks.

## Technical Report

**Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning**  
MolinX Team

[Technical Report](https://arxiv.org/abs/2612.02557) · [Project homepage](https://molinx.com/research/neso/) · [GitHub](https://github.com/molinx-ai/Neso)

### Abstract

We introduce Neso, a family of open-weight robot-use agent (RUA) with 4B and 27B variants for closed-loop robot manipulation. Both models issue end-effector commands directly from task instructions, visual observations, and robot state. We train Neso-27B through simulated interaction on LIBERO-Spatial tasks, without expert demonstrations or external action policies. To facilitate efficient reinforcement learning (RL) for Neso-27B, we devise Neso-RL that uses a tree-structured curriculum to accelerate exploration on full tasks, verifiable task progress to address sparse rewards, and staged context annealing to reduce the cost of long rollouts. We further distill the successful RL rollouts of Neso-27B into Neso-4B and refine it with RL to enable local deployment of RUA. On LIBERO-Spatial, post-training raises the success rate of Neso-27B from 0.2% to 70.6%, and the 4B model even reaches 71.6%. In addition, Neso-27B shows strong robustness to various task perturbations, obtaining 67.8% and 68.2% success rates on the Spatial subsets of LIBERO-Plus and LIBERO-PRO, respectively. More surprisingly, although trained only on a single-arm Franka in simulation, it achieves 60.0% zero-shot success rate on the `general-pickup` task of RoboDojo (dual-arm ARX-X5 in simulation) and succeeds in 12 of 40 trials on four unseen real-robot tasks (OpenARM). This study provides an efficient approach for robot-use agent training, showing promising potential for scaling and generalizing to demanding real-world tasks.

## Dataset contents

| Column | Contents |
| --- | --- |
| `id` | Public sample identifier. |
| `images` | Original PNG observations in dialogue order, including repeated references. The image bytes are embedded in the Parquet files. |
| `messages` | The full dialogue as a JSON string, including message roles, text, reasoning fields and tool calls as recorded in the anonymized release. |

## Sample preview

| Sample | User instruction (excerpt) | Observation 1 | Observation 2 |
| --- | --- | --- | --- |
| sft-000001 | pick up the black bowl on the ramekin and place it on the plate | ![sft-000001 observation 1](./preview/sft-000001-1.png) | ![sft-000001 observation 2](./preview/sft-000001-2.png) |
| sft-009125 | pick up the black bowl on the wooden cabinet and place it on the plate | ![sft-009125 observation 1](./preview/sft-009125-1.png) | ![sft-009125 observation 2](./preview/sft-009125-2.png) |
| sft-018249 | pick up the black bowl on the stove and place it on the plate | ![sft-018249 observation 1](./preview/sft-018249-1.png) | ![sft-018249 observation 2](./preview/sft-018249-2.png) |

To match an image to its message, walk the messages and their content blocks in order. The first block with `type == "image"` corresponds to `images[0]`, the second to `images[1]`, and so on. The split contains 716,291 such references to 662,288 distinct images.

```python
import json
from datasets import load_dataset

data = load_dataset("molinx-ai/Neso-18K", split="train", streaming=True, token=True)
row = next(iter(data))
messages = json.loads(row["messages"])
images = iter(row["images"])
for message in messages:
    if isinstance(message["content"], list):
        for block in message["content"]:
            if block["type"] == "image":
                observation = next(images)
```
