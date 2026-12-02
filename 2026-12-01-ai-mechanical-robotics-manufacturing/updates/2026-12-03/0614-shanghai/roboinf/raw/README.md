---
pretty_name: RoboInF-4K
license: cc-by-4.0
language:
  - en
tags:
  - robotics
  - simulation
  - bimanual-manipulation
  - instruction-following
size_categories:
  - 1K<n<10K
configs:
  - config_name: demonstrations
    default: true
    data_files:
      - split: train
        path: manifests/train.jsonl
      - split: validation
        path: manifests/val.jsonl
  - config_name: evaluation_cases
    data_files:
      - split: validation
        path: evaluation/val-cases.jsonl
      - split: test
        path: evaluation/test-cases.jsonl
---

# RoboInF-4K

[Project](https://sjtu-deepvisionlab.github.io/RoboInF/) · [Benchmark v1.0.0](https://github.com/SJTU-DeepVisionLab/RoboInF/tree/v1.0.0) · [Data format](docs/format.md)

RoboInF-4K is a simulated manipulation dataset for evaluating whether a robot follows the details of a natural-language instruction. Across eight tasks, a single physical scene admits multiple valid instructions. The four tasks involving bottles, a fan and a divider test object, pose, arm, or route choices; the remaining tasks involve a laptop, switches, buttons and blocks.

| Split or condition | Unique task/scene pairs | Instructions | Distributed content |
| --- | ---: | ---: | --- |
| Train | 336 | 2,520 | Labeled demonstrations |
| Validation | 115 | 861 | Labeled demonstrations and evaluation inputs |
| Test, clear | 115 | 861 | Scene configuration and natural-language instructions |
| Test, randomized appearance | Same 115 | Same 861 | Alternate texture and lighting configuration for each test scene |

The name **4K** refers to the 4,242 train, validation and clear-test cases in the original benchmark. There are **3,381 public labeled demonstrations**. The two test appearances share scene seeds and instructions. Neither test condition includes reference actions, success labels or expert recordings. Train, validation and test have no overlapping scenes within a task.

## Load the evaluation inputs

```bash
python -m pip install huggingface_hub
hf download JGuo666/RoboInF-4K --repo-type dataset --include 'evaluation/*' --local-dir ./RoboInF-4K
```

Join `evaluation/test-cases.jsonl` with `evaluation/test-scenes.jsonl` by **task and scene ID**. Pass only the instruction and the current camera/robot observation to the evaluated policy. To read a training or validation episode, start with the split manifest, download its referenced shard, and follow the [annotated example](docs/format.md). Verify a complete download using `sha256sum -c SHA256SUMS` from the dataset root.

The Hub's `demonstrations` configuration exposes the episode indexes, and `evaluation_cases` exposes the validation and test instructions. The corresponding images and trajectories are in the downloadable shards.

## Scope and limitations

Training and validation provide four synchronized RGB views (head, front, left wrist and right wrist), robot states and actions, camera calibration, object and robot keypoints, task annotations, contact events and segmentation IDs. Across 955,781 sample times there are 3,823,124 images. The action-aligned views preserve the original JPEGs. At each episode's final sample, which has no outgoing action or native JPEG, the four views are lossless PNG encodings of the last decoded frames of the recorded videos. See [the format reference and loading example](docs/format.md) for details.

Measurements come from simulation. Frame times may repeat and do not have a fixed sampling interval. A recorded demonstration is not a reference judgment for a new policy's rollout. The source did not complete the latest comparison against acquisition records for every episode; file-integrity checks do not establish full annotation accuracy. The benchmark does not establish real-robot safety or generalization.

## Citation and license

Jiawei Guo, Yu Huang, Dijiang Dong, Yue Liu, Peiran Ren, and Wei Shen. *RoboInF: A Benchmark for Instruction Fidelity in Robotic Manipulation* (2026). See [CITATION.cff](CITATION.cff).

RoboInF-4K, including its released RGB recordings and annotations, is distributed under [CC BY 4.0](LICENSE). The simulations used third-party assets from [TianxingChen/RoboTwin2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0), distributed under MIT. See [third-party notices](THIRD_PARTY_NOTICES.md) for attribution.
