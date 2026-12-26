# Sources and audit notes — 2026-12-26 11:19 Asia/Shanghai

## Primary evidence
- AIRoA's 2026-12-14 dataset release states 16,151 hours, ~10.65m subtask segments, ~1.74bn 30Hz timesteps, dual wrist video, gripper pose/opening, language instructions and LeRobot format: https://airoa.org/updates/20261214/925/
- AIRoA technical report states 78% average across 10 tasks, 15 trials/task, partial credit, 4 VLA baselines, evaluation at unseen site, and scaling experiment using 6.25–100% pretraining data: https://a-0.airoa.io/
- arXiv record date for AIRoA-0: 2026-11-02: https://arxiv.org/abs/2611.03815
- HF dataset card part 1 states gated access, LeRobot v3.0, 3,089,390 episodes, 711,515,437 frames, 6,588.1h, 25.2TB and redistribution restriction absent prior written approval: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-01-6k6
- Nature Communications LARA published online 2026-12-12, DOI 10.1038/s41467-026-79488-4; received 2026-04-24 and accepted 2026-10-21: https://www.nature.com/articles/s41467-026-79488-4
- LARA project page reports hybrid controller design, 5h10m / 108 motors / 324 operations / two failures / routine tensile and electrical QC: https://lee-robotics.github.io/projects/solder/
- PLOS article and supplementary file descriptions for reducer dataset: https://pmc.ncbi.nlm.nih.gov/articles/PMC13833112/

## Important distinctions
- AIRoA public announcement's “available for commercial and research use” does not mean unrestricted redistribution. The HF legal terms govern actual use; no data mirroring is allowed without written approval.
- AIRoA dataset release is dated 2026-12-14; model announcement was 2026-11-06; technical report/preprint first appeared 2026-11-02. Keep these dates separate.
- LARA's Nature accepted-article online date is 2026-12-12; the arXiv preprint was 2026-04-24. Do not conflate first preprint date with peer-reviewed online publication.
- LARA's supplementary XLSX is not proof that raw training trajectories or all production sensor data are openly downloadable.
- Reducer dataset was already tracked in PR #380; this audit adds evidence detail only, not a duplicate entry.
- No Exa-specific endpoint or independent subagents were available in this run. Web, publisher, author and data-provider pages were used.