# Primary sources — ArmnetBench v0.1

1. Selvaraj, P., Uttini, L. & Kuosmanen, V. (2026), *Rollout then Recycle: 3,718 Labelled Real-Robot Episodes from Benchmarking 7 Policies on 12 Tasks*, arXiv:2611.03168v1, first submitted 2026-11-02. https://arxiv.org/abs/2611.03168 ; DOI https://doi.org/10.48550/arXiv.2611.03168
2. Official single-arm SO-101 dataset card, v1.0, Apache-2.0: https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101
3. Official bimanual SO-101 dataset card, v1.0, Apache-2.0: https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_bimanual_so101
4. Official collection page (three HF repositories; 12 tasks, seven policies, 3,718 labelled episodes): https://huggingface.co/collections/armnet/armnetbench-v01
5. Benchmark project / hardware context: https://armnet.dev/

## Verified primary-source facts
- arXiv paper: date, data collection, policies, rollouts, labels, outcome counts, caveats.
- Hugging Face single-arm card: Apache-2.0, v1.0, 2,499 episodes, 8 tasks, camera/state/action fields and per-episode labels.
- Hugging Face bimanual card: Apache-2.0, v1.0, 1,219 episodes, 4 tasks, 12-DoF state/action and per-episode labels.
- The 600 teleoperated demonstrations are included in the 3,718 episode total, not additive.
- No source payload was downloaded or checksummed locally in this run.
