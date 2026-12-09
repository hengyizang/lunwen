# FineART audit — primary sources

1. arXiv v1, first submitted 2026-09-29: https://arxiv.org/abs/2609.36416
2. Official Hugging Face dataset card and current README (LeRobot v3.0, 40,543 episodes, 185,534,500 frames, 533,913 subtasks, CC BY 4.0, single train split): https://huggingface.co/datasets/lerobot/FineART
3. Scale AI author/publisher post, dated 2026-10-29; reports 3,400 real-world evaluations and describes spatial instruction following, long-horizon execution and cross-embodiment transfer: https://labs.scale.com/blog/fineart
4. Official FineART-VLA checkpoint: https://huggingface.co/lerobot/FineART-VLA-subtask-midtrained
5. LeRobot training documentation: https://huggingface.co/docs/lerobot/main/fineart_vla

Interpretation rules:
- Dataset episode count, model evaluation-run count and benchmark test-set size are different units.
- Dataset CC BY 4.0 does not automatically license the checkpoint or upstream π0.5/Gemma-derived weights.
- No official fixed held-out split was found in the dataset card.
