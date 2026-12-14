# Primary sources — P281 / D493

1. arXiv abstract and submission chronology (v1, 2026-12-07 19:43:31 UTC; DOI 10.48550/arXiv.2612.11989): https://arxiv.org/abs/2612.11989
2. Full arXiv HTML (methods, data collection, policy settings, Main/Dex/Tac/Real results and evaluation protocol): https://arxiv.org/html/2612.11989v1
3. Authors’ project page and benchmark overview/leaderboard: https://humanoiddojo.github.io/
4. Official demonstration dataset v1.0, dataset card, license, rows and file-size metadata: https://huggingface.co/datasets/HumanoidLab/HumanoidDojo
5. Separate scene-asset package and its third-party asset licensing boundaries: https://huggingface.co/datasets/HumanoidLab/HumanoidDojo-Scenes

## Source facts used
- arXiv states first submission 2026-12-07; v1 paper is 36,246 KB.
- Paper describes 40 Main tasks, four Dex tasks, eight Tac tasks, four Real tasks; 2,800 demos, and six policy baselines plus a tool-using GPT agent.
- Main protocol: 20 episodes per task; policies fine-tuned 40,000 steps on demonstrations from all tasks.
- Official dataset card: v1.0; Apache-2.0; 2,800 trajectories, 56 tasks, 164 stages, 6 environments; Main 2,000 / Dex 200 / Tac 400 / Real 200 demos; HF viewer 6,327,228 rows and 22.3 GB.
- The official project site describes 56 tasks / 164 stages / 2,800 demonstrations. The arXiv paper’s abstract focuses on the 40-task Main setting plus additional suites; these counts are complementary, not contradictory.
- The scene-assets HF package uses Apache-2.0 for original team-authored components but retains third-party licenses and explicit non-commercial limitations for certain legacy props/textures. It is not treated as part of D493’s blanket dataset license.
