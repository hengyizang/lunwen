---
license: cc-by-4.0
tags:
- robotics
- embodied-agents
- isaac-sim
- benchmark
---

# RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents

Kaining Ying, Lihong Lin, Haonan Han, Zhiquan Wu, Junyan He, Chen Xin, Guanglu Wan, Jie Hu, Henghui Ding<sup>✉</sup><br>
*Fudan University, Tsinghua University, Meituan*

[Project Page](https://fudancvl.github.io/robotics/roboescape/) · [Paper](https://github.com/FudanCVL/RoboEscape/blob/main/RoboEscape.pdf) · [Code](https://github.com/FudanCVL/RoboEscape)

RoboEscape composes reusable mechanisms into multi-room escape rooms, admits a level only after a symbolic solver plans it and a reference controller escapes it in Isaac Sim, and evaluates foundation models that drive a mobile manipulator through low-level robot tools.

## Release

- [x] Paper ([PDF](https://github.com/FudanCVL/RoboEscape/blob/main/RoboEscape.pdf))
- [x] The 100 physically verified levels across five difficulty tiers (`levels/`)
- [x] The 560 scored evaluation attempts of the paper (`episodes/`)
- [x] The CC0 texture library the scenes use (`assets/realism/library/`)

## Download

```bash
hf download FudanCVL/RoboEscape --local-dir data --include "levels/*"   # levels only
hf download FudanCVL/RoboEscape --local-dir data                        # everything
```

The code ([FudanCVL/RoboEscape](https://github.com/FudanCVL/RoboEscape)) reads this directory: `scripts.evaluate`
plays the levels and `scripts.analyze data` recomputes the paper's main table from the attempts.

## Levels

`levels/<tier>/<level>.yaml` holds the 100 levels: 20 Basic single-room levels and 20 each of Easy, Medium, Hard and
Pro multi-room levels. A level lists its rooms and doors, the objects with their hints and marks, and the atom
instances (mechanisms) that connect them; `levels/index.json` gives each level's tier. Every level was planned by the
symbolic solver and escaped by the reference controller in Isaac Sim before admission.

## Episodes

`episodes/index.jsonl` has one row per attempt: tier, level, model, harness, path, escaped, robot calls, shell calls and
termination reason. The attempts cover:

| Set | Models | Attempts |
|---|---|---:|
| Basic | 11 models | 220 |
| Easy, Medium, Hard, Pro | GPT-6.2 Sol, GPT-6.2 Astra, DeepSeek-V4.1-Flash, LongCat-2.5 | 320 |
| Easy | Claude Opus 5.5 | 20 |

Each attempt directory `episodes/<tier>/<level>/<model>/` contains:

| File | Content |
|---|---|
| `verdict.json` | the judge: `solved` is true when the symbolic state read from the physics reached the goal; also the final symbolic state, simulated time and robot tool calls |
| `protocol.json`, `metrics.json` | harness, model, reasoning effort, tool budget; token usage, termination reason, call counts |
| `actions.jsonl`, `contacts.json` | every robot tool call with its arguments and result; the contacts recorded on each control step |
| `transcript.jsonl` / `claude-stream.jsonl` / `agy-stream.jsonl` | the model's turns, tool calls and reasoning, from the Codex, Claude Code or Antigravity harness |
| `shell.jsonl` | the commands the model ran in its sandboxed shell and their output |
| `observations.tar` | the camera images (left, right, wrist) and proprioception returned by each tool call |
| `workspace.tar` | the text files the model wrote in its shell (notes, scripts), when there are any |

Notes on the release:

- The models ran through different harnesses and API providers (`protocol.json` records which); compare across models
  with that in mind, as the paper does.
- Reasoning is stored as the provider returns it: the original text where available, a summary otherwise
  (Claude and Gemini give summaries; GPT reasoning is encrypted, so Codex attempts keep the reasoning summary).
- Local file paths, API endpoints and the network proxy given to the shell are replaced with placeholders such as
  `<host-path>`, `<api-relay>` and `<proxy>`. Base64 images inside the harness streams are replaced by a pointer to
  `observations.tar`.
- The episode videos, the images the models derived in their shell and the server logs are not included.

## License

The levels and episodes are released under CC BY 4.0. The texture library under `assets/realism/library/` comes from
[ambientCG](https://ambientcg.com) and [Poly Haven](https://polyhaven.com) (CC0) together with maps derived from them.
Model outputs in the episodes are also subject to the terms of the model providers.

## Citation

```bibtex
@article{ying2026roboescape,
  title   = {RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents},
  author  = {Ying, Kaining and Lin, Lihong and Han, Haonan and Wu, Zhiquan and He, Junyan and Xin, Chen and Wan, Guanglu and Hu, Jie and Ding, Henghui},
  journal = {arXiv preprint},
  year    = {2026}
}
```
