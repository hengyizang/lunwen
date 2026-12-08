# FineART source register

1. Paper / arXiv v1 (first submission 2026-09-29): https://arxiv.org/abs/2609.36416
   - Authors, first-public date, dataset scale, FineART-VLA, spatial and long-horizon task results.
2. Official LeRobot dataset card and files: https://huggingface.co/datasets/lerobot/FineART
   - CC BY 4.0; 40,543 episodes; 185,534,500 frames; 1,718 h; 533,913 subtask labels; 151 tasks; 30 fps; 4 cameras; 1.86 TB; one train split; LeRobot v3.0; streaming and episode-index loading.
3. Official dataset README snapshot: https://huggingface.co/datasets/lerobot/FineART/blob/main/README.md
   - Annotation schema, episode/frame structure, 14D state/action, subtask timeline semantics, task imbalance, split limitation and model summary.
4. Official FineART-VLA checkpoint card: https://huggingface.co/lerobot/FineART-VLA-subtask-midtrained
   - Model architecture/inputs, 30/70 training recipe, 300k-step schedule, action chunk/inference details and separate Gemma-derived model license.
5. Lance-format dataset view (secondary packaging/index): https://huggingface.co/datasets/lance-format/fineart-lance
   - 40,543 episode rows; 185,534,500 frames; 162,393 asset rows; approximately 1.89 TB; CC BY 4.0; exact original file hashes/ranges described by publisher. This is a repack and is not counted as another dataset.
6. ZODA metadata mirror: https://zoda.zone/datasets/lerobot--fineart/
   - Reports creation 2026-10-12 and update 2026-11-06. Used only as supporting metadata; official HF card does not expose a semantic version or first-release timestamp.
