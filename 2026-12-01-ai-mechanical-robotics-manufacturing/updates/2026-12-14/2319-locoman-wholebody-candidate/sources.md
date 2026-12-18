# LocoMan — first-party source register

Audit date: 2026-12-14 (Asia/Shanghai)

1. arXiv paper, v1 first submitted 2026-12-01: https://arxiv.org/abs/2612.01678
   - Abstract states 121 tasks, 14,510 trajectories, 301 objects, 42.37 hours and 384 3DGS scenes.
2. Author project page and benchmark results: https://zhutengjie.github.io/LocoMan_page/
   - Six policy results; WB-WAM overall 62.95%, GR00T N1.7 48.88%, pi0.5 48.02%, MotionWAM 37.20%, OpenWAM 30.85%, Psi0 27.28%.
3. Author-maintained code, evaluation protocol, release scope and TODO list: https://github.com/LocoManBench/LocoMan
   - README states public data release covers 36 tasks, 4,549 MuJoCo episodes / 2,574,111 frames at 50Hz; 720 fixed-scene trials per policy; full 121-task and Isaac Sim release remains incomplete.
4. Author Hugging Face data repository: https://huggingface.co/datasets/Zhutengjie/LocoMan
   - Viewer shows train-only split; 2.57M rows in displayed subset; page currently reports 13,434,799 rows and 241GB total. Dataset license field not evident on the page.
5. Author publication list: https://zhutengjie.github.io/
   - Links to the project page, paper, code and dataset.

No GitHub repository or local artifact was used as the research discovery source; the author's repository was consulted only after the paper/project page to verify implementation, release coverage and reproducibility instructions.