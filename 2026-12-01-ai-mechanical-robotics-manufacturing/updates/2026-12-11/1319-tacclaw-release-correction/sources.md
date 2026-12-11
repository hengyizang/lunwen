# Primary-source register — TacClaw-Infinity correction

| Claim | Primary source | Verified detail |
|---|---|---|
| Paper first public date and model experiment | https://arxiv.org/abs/2610.20320 | arXiv v1 2026-10-14; π0.5 / StarVLA; three embodiments and tasks |
| Detailed training/evaluation protocol | https://tacclaw-infinity.github.io/assets/paper.pdf | 1,600 train episodes/task, 50 trials/task, 8/4 A100 GPUs, 5 epochs; segmentation held-out sequences |
| Dataset initial release and first batch | https://huggingface.co/datasets/daimonrobotics/Daimon-Infinity | Card says released 2026-04-15; first 1,000 hours; statistics based on ~1,209 hours |
| Current HF portal metadata | https://huggingface.co/datasets/daimonrobotics/Daimon-Infinity | CC BY-NC-SA 4.0; 38.9 TB; 4,929 viewer rows; no semantic version verified |
| Current ModelScope portal metadata | https://modelscope.cn/datasets/daimonrobotics/Daimon-Infinity/ | 38.88 TB; Gated; page reports updated 2026-10-30; CC BY-NC-SA 4.0 |

The full project scale in the paper must not be conflated with the first public release. No raw dataset bytes were downloaded in this audit.