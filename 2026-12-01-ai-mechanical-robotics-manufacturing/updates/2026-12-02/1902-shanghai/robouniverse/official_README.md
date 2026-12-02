---
pretty_name: RoboUniverse-10K Harbor Environments
tags: [robotics, simulation, embodied-ai, benchmark]
configs:
- config_name: catalog
  data_files:
  - split: catalog
    path: catalog.csv
---
# RoboUniverse-10K environments

<p align="center">
  <a href="https://arxiv.org/abs/2611.31002"><img alt="arXiv: 2611.31002" src="https://img.shields.io/badge/arXiv-2611.31002-b31b1b?style=flat-square"></a>
  <a href="https://lab.einsia.ai/robo-universe/"><img alt="Project Page: Website" src="https://img.shields.io/badge/Project%20Page-Website-29618a?style=flat-square"></a>
</p>

![Task taxonomy for 10,807 RoboUniverse-10K environments, with examples across eight Franka and AgileX task families.](assets/task-taxonomy.png)

*From the paper: task families and example environments across the full RoboUniverse-10K collection.*

This release contains 10,807 distinct Harbor tasks: 4,132 single-arm Franka and 6,675 dual-arm AgileX Piper environments. Each archive packages a reconstructed simulation with its instruction, scene, agent client, reference controller, and verifier. Reference solutions and verifiers are included for reproducibility and should not be exposed to evaluated agents.

![The Real2Sim pipeline turns curated robot videos into Isaac Sim tasks and reviews scene fidelity, reset and replay, and verifiers.](assets/real2sim-pipeline.png)

*From the paper: the Real2Sim pipeline, from source video to a packaged Harbor environment.*

See `catalog.csv` for each task's case ID, archive path, size, and SHA-256 checksum. The [evaluation repository](https://github.com/Einsia/RoboUniverse-10K) provides setup instructions and `evaluate.py` to unpack tasks into runnable Harbor environments and fetch upstream robot assets.

The official evaluation split is `splits/heldout500.csv` (200 Franka and 300 AgileX tasks).

Third-party assets retain their respective terms. See `THIRD_PARTY.md`.

## Citation

If you use RoboUniverse-10K in your research, please cite:

~~~bibtex
@article{liu2026robouniverse10kscalingeraagentic,
      title={RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim
              Environments},
      author={Jinkun Liu and Yingze Wang and Situ Wang and Deyao Hong and Mingju Gao and Wenyi
              Li and Yizhe Chi and Youjie Zheng and Kaisen Yang and Xiangyang Wang and
              Bingxiang He and Yuxin Zuo and Boyuan Chen and Yue Chen and Cheng Qian and
              Tianxing Chen and Huichi Zhou and Huaxiu Yao and Hao Tang and Hao Zhou and
              Ya-Qin Zhang and Calvin Xiao and Tiga Altman and Huan-ang Gao},
      journal = {arXiv preprint arXiv:2611.31002},
      year={2026},
      eprint={2611.31002},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2611.31002},
}
~~~
