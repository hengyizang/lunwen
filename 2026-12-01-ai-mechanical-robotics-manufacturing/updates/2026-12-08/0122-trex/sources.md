# D232 / P218 — primary sources

1. Author project page and quantitative 12-task results: https://tactile-rex.github.io/  
   Project page states the 100-hour research dataset, variable-rate MoT + temporal tactile VQ-VAE, 12 real-world tasks, per-task success table and 16 evaluation rollouts. Public dataset page separately clarifies 50 open-source hours.
2. Author dataset page: https://tactile-rex.github.io/dataset/  
   50 open-source hours, 200+ objects, 22 primitives, 3 RGB views, 10-fingertip tactile modalities, 30Hz sync, robot and teleoperation details, streaming quickstart.
3. Official Hugging Face dataset card: https://huggingface.co/datasets/zekaiwang/trex_dataset  
   MIT license; LeRobotDataset v3.0; 5,464 episodes; 5,473,459 frames; 5,370 language-annotated trajectories; 22 primitives; 207 objects; 1.53TB; 2026-10 tactile update and decode instructions.
4. arXiv v1: https://arxiv.org/abs/2606.17055  
   First submission 2026-06-15; paper title/authors; model and 12-task experimental claim.
5. Author lab publication page: https://ut-austin-rpl.github.io/publications/2026/11/09/niu-corl26-trex/  
   CoRL 2026 listing and links to paper, project and code.

## Evidence boundaries
- The paper's 100-hour figure is not the publicly downloadable corpus size. The public HF dataset page reports about 50 hours and the detailed dataset card gives 5,473,459 frames.
- No immutable HF commit hash or formal semantic data version was established in this pass; record LeRobotDataset v3.0 and the 2026-10 tactile processing update, with snapshot date 2026-12-08.
- No public fixed train/val/test manifest was verified. Recommend episode-level and object/primitive holdouts.
- No data files copied into this repository. 1.53TB full resource is linked to its official host.
