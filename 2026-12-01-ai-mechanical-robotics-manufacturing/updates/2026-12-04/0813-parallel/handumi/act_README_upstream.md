---
datasets: murobotics/handumi-towel-piper-562-640
library_name: lerobot
license: apache-2.0
model_name: act
pipeline_tag: robotics
tags:
- act
- robotics
- lerobot
- HandUMI
---

# HandUMI towel folding: ACT on bimanual PiPER

[ACT](https://huggingface.co/papers/2304.13705) trained only on robot-free HandUMI demonstrations: the 562-episode cohort ([`murobotics/handumi-towel-piper-562-640`](https://huggingface.co/datasets/murobotics/handumi-towel-piper-562-640)), using the two wrist views (the top view is not used). Batch 96, lr 1e-5, chunk 100, 26,150 updates. **Folds the towel in 12/20 real-robot attempts.**

Evaluated on real AgileX PiPER arms: 20 unassisted attempts with the flat towel
placed at a new random position within the area covered by the training data.

- Project website: https://murobotics.ai/research/handumi
- Hardware: https://github.com/murobotics-ai/handumi-hw
- Software: https://github.com/murobotics-ai/handumi-sw
- Documentation: https://murobotics-ai.github.io/handumi-sw/

Collected with the NONHUMAN community. Originally published as [`NONHUMAN-RESEARCH/yellow-towel-562-piper-640-act`](https://huggingface.co/NONHUMAN-RESEARCH/yellow-towel-562-piper-640-act).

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
