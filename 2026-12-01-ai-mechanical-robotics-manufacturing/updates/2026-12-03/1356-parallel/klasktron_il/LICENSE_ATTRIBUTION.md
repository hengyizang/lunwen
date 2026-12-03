# Attribution and redistribution

The copied data originated from **KlaskLab/klasktron-il-benchmark** and is released by its authors under the Creative Commons Attribution 4.0 International license.

- Official dataset: https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark
- Pinned source revision: `037c9acae8e84f22d6f09b9e9ebbfe3940295019`
- Paper: Nicklas Sohm, Aswin Ramachandran, and Raffaello D'Andrea, “KlaskTron-IL: A Contact-Rich Adversarial Imitation Learning Benchmark with a Validated Sim-to-Real Bridge,” arXiv:2611.03091v1, 2026.
- License: https://creativecommons.org/licenses/by/4.0/

Local changes to the representative subset are documented in `validation.json`: deterministic complete-episode sampling, removal of the all-zero reward placeholder, and addition of two explicitly named leakage-mitigated observation columns. The original observation columns remain present.
