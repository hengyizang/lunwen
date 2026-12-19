# Primary sources — SMART-Data / SMART-VLA

1. arXiv v1 record (first submission 2026-10-06): https://arxiv.org/abs/2610.07652
2. Full paper HTML, including data synthesis, simulation results, real-robot results and limitations: https://arxiv.org/html/2610.07652v1
3. Official Hugging Face dataset card, file tree, LeRobot v3.0 schema, licence field and current size metadata: https://huggingface.co/datasets/TeleEmbodied/SMART-Data
4. Author project page: https://teamillusion-smart.github.io/
5. Author model card linked from the dataset page: https://huggingface.co/TeleEmbodied/SMART-VLA

## Key evidence locations
- Paper identity/date: arXiv record, submitted 2026-10-06.
- Dataset size and composition: paper Section 4.3 and HF dataset card.
- AI baselines: paper Section 5, Table 3 (LIBERO) and Table 4 (RoboCasa365).
- Real robot protocol/results: paper Section 6.1–6.2; 12 tasks across RM75, R1Pro and AC1; 15 independent trials per policy/task.
- Scaling: paper Section 6.3; nested 1/10/50/100/200/500 synthetic demonstrations.
- Limitations: paper Section 7.
- Data format and current HF metadata: dataset card; LeRobot v3.0, Parquet, episode metadata and videos, HF page reports 2.03 TB and 16,130 viewer rows (not episode count).
- Licence caveat: HF metadata declares MIT, while paper Section 3.1 identifies third-party asset origins. Asset-level rights require separate verification.

## Integrity status
No raw dataset downloaded. No archive extracted. No SHA-256 calculated. No claim of local reproducibility or full-asset redistribution clearance.
