# P279 / D490 — Primary sources

Audit date: 2026-12-14 (Asia/Shanghai)

1. arXiv paper and first-submission chronology:
   https://arxiv.org/abs/2610.37799
   v1 first submitted 2026-10-27; DOI 10.48550/arXiv.2610.37799.

2. Author project page:
   https://dexsuiteorg.github.io/
   30 tasks, robot/hand framework, 16 benchmark pairs and 4,700-episode dataset overview.

3. Author dataset documentation:
   https://dexsuite.readthedocs.io/en/latest/data/index.html
   Three data tiers, per-pair counts, 20 Hz, camera/state/action modalities and LeRobot format.

4. Author benchmark protocol and results:
   https://dexsuite.readthedocs.io/en/latest/data/benchmark.html
   Six imitation-learning baselines, training data quantities, checkpoint selection, three new evaluation seeds × 50 episodes, full task-level result table and uncertainty warning.

5. Author task definitions and success predicates:
   https://dexsuite.readthedocs.io/en/latest/tasks/stack.html
   https://dexsuite.readthedocs.io/en/latest/tasks/pick_place.html
   https://dexsuite.readthedocs.io/en/latest/tasks/push.html

6. Official HF dataset card — Reach / Franka / Robotiq:
   https://huggingface.co/datasets/dexsuite/reach_franka_robotiq
   Card shows 51 episodes, 2,536 frames, 20 fps, LeRobot v3.0 metadata and Apache-2.0.

7. Official HF dataset card — Lift / Franka / UMI tactile:
   https://huggingface.co/datasets/dexsuite/lift_franka_franka_umi_tacticle
   Card shows 50 episodes, 3,515 frames, 20 fps, tactile force grids/points, LeRobot v3.0 metadata and Apache-2.0.

The GitHub repository and the user's local/archive records were not used to discover or establish research facts. The user's repository was consulted only for duplicate checks and delivery.
