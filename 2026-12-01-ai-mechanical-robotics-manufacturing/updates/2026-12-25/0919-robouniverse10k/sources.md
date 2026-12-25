# RoboUniverse-10K — source register

All factual claims in the accompanying audit are grounded in primary paper/project/data-host sources. GitHub is used only to deliver this audit, not to select or substantiate the research.

1. **Paper / arXiv record** — https://arxiv.org/abs/2611.31002  
   First submission: 2026-11-23. No publisher DOI independently verified.
2. **Author project paper PDF** — https://lab.einsia.ai/robouniverse/paper.pdf  
   Paper date, 10,807 task count, 10,307/500 split, task-family composition, 11-model benchmark protocol, model scores, post-training setup and results, real Franka demonstration, source-data provenance, hierarchical deduplication and privileged verifier isolation.
3. **Official Hugging Face dataset card** — https://huggingface.co/datasets/Einsia/RoboUniverse-10K  
   Current repository size (18.6 GB), catalog split (10,807 rows), per-task byte count and SHA-256 fields, 4,132 Franka / 6,675 AgileX tasks, official `heldout500.csv` split, package contents and third-party-terms warning.
4. **Official Hugging Face repository tree** — https://huggingface.co/datasets/Einsia/RoboUniverse-10K/tree/main  
   Observed release commit `0775b48`; LICENSE, NOTICE, THIRD_PARTY.md, asset-verification.json, catalog.csv, splits and tasks.
5. **Official benchmark protocol / paper PDF, section 3** — https://lab.einsia.ai/robouniverse/paper.pdf#page=6  
   500 zero-shot tasks, 200 Franka / 300 AgileX; one attempt per task; 250–4,000 action steps; hidden independent verifier; 11-model results and harness pairings.
6. **Official paper PDF, post-training section** — https://lab.einsia.ai/robouniverse/paper.pdf#page=9  
   Approx. 17K multi-turn trajectories / 0.79B tokens, Qwen3.6-35B-A3B SFT, 0.8% -> 21.2% held-out success.
7. **Official PRNewswire release** — https://www.prnewswire.com/news-releases/einsia-ai-open-source-robouniverse-10k-the-first-10k-scale-rl-environment-suite-for-agential-robotics-302950545.html  
   Corroborates public release and project resources; used as secondary corroboration, not sole evidence.
8. **AIRoA MoMa duplicate check** — https://research.airoa.io/publications/moma/ and existing repository PR #341 / #208. AIRoA MoMa is already recorded; it is not a new item in this batch.
