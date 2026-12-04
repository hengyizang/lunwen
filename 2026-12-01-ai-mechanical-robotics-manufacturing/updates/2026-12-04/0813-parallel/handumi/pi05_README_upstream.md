---
base_model: lerobot/pi05_base
library_name: lerobot
license: gemma
model_name: pi05
pipeline_tag: robotics
tags:
- pi05
- robotics
- lerobot
- HandUMI
---

# HandUMI towel folding: π0.5 fine-tuned on bimanual PiPER

[π0.5](https://www.physicalintelligence.company/blog/pi05) fully fine-tuned from `pi05_base` on robot-free HandUMI demonstrations only: the 562-episode cohort retargeted to PiPER at full 1280×960 wrist resolution ([`NONHUMAN-RESEARCH/yellow-towel-562-piper`](https://huggingface.co/datasets/NONHUMAN-RESEARCH/yellow-towel-562-piper)), using the two wrist views. Batch 16 (8 × 2 accumulation), lr 4e-5, chunk 50; lowest-validation-loss checkpoint. **Folds the towel in 7/20 real-robot attempts**; the base model without fine-tuning folds it in 0/20.

Fine-tuned from `pi05_base`, which builds on PaliGemma; use is subject to the [Gemma Terms of Use](https://ai.google.dev/gemma/terms).

Evaluated on real AgileX PiPER arms: 20 unassisted attempts with the flat towel
placed at a new random position within the area covered by the training data.

- Project website: https://murobotics.ai/research/handumi
- Hardware: https://github.com/murobotics-ai/handumi-hw
- Software: https://github.com/murobotics-ai/handumi-sw
- Documentation: https://murobotics-ai.github.io/handumi-sw/

Collected with the NONHUMAN community. Originally published as [`NONHUMAN-RESEARCH/yellow-towel-562-piper-pi05-best`](https://huggingface.co/NONHUMAN-RESEARCH/yellow-towel-562-piper-pi05-best).

## Citation

```bibtex
@misc{meza2026handumi,
  title  = {{HandUMI}: A Modular Hand-Worn Parallel-Jaw Interface for
            Robot-Free Bimanual Data Capture},
  author = {Meza, Brik and Perez, Leonardo and Mendoza, Alvaro and
            Ubillus, Aniela and Ramos, Mitshell and Bastidas, Raul and
            Olivera, Mauricio and Bastidas, Bryan},
  year   = {2026},
  url    = {https://murobotics.ai/research/handumi}
}
```
