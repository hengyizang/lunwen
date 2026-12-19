# Candidate audit — SMART-Data / SMART-VLA (2026-12-19)

## Decision
Candidate-only audit. Do not assign a P/D identifier or update the core index in this batch: the repository has multiple open PRs concurrently allocating P267/P268 and D478+, so a new identifier would be collision-prone until the pending numbering is reconciled. This is a substantial robotics research/data release and merits later admission.

## Paper identity and chronology
- Title: *SMART: Zero-Shot Sim-to-Real Articulated Object Manipulation via Large-Scale Synthetic Pretraining*
- Authors: Jicong Ao, Shuhan Jiang, Yuling Zhong, Yanwen Liu, Yuhan Gao, Jiangyuan Zhao, Yang Zhang, Shiqiang Zhu, Chenjia Bai, Xuelong Li.
- arXiv: 2610.07652v1, first submitted 2026-10-06. DOI: 10.48550/arXiv.2610.07652.
- Technical report, 31 pages; do not infer a peer-reviewed journal issue from the arXiv record.
- Dataset publication is later and separate: current official Hugging Face card reports “Published 12 days ago” when checked on 2026-12-19 (approximately 2026-12-07; exact UTC publication timestamp not independently resolved). Dataset card's visible metadata snapshot has no immutable commit/release tag confirmed in this audit.

## Dataset
- Official dataset: https://huggingface.co/datasets/TeleEmbodied/SMART-Data
- Format: LeRobot v3.0.
- Data card declares MIT.
- Scope: >1,000,000 simulated manipulation episodes; approximately 500 million frames; >4,600 hours; five released robot setups (AC1, R1Pro, dual RM75, dual Franka, single Franka); 23 manipulation skills; 44 atomic task types; 2,507 articulated objects; 1,122 scenes; about 10,000 task YAML configurations.
- HF page's platform row count (16,130) is not the same unit as episode count and must not replace the paper/card's >1M episode statistic. The HF page currently reports total file size 2.03 TB; the paper/card's “>4,600 hours” is a duration statistic, not a storage size.
- Data is synthetic, not raw sensor recordings from physical robots. It contains frame-level Parquet actions/states/timestamps, episode metadata and videos. Example schema shows 30 fps, RGB camera streams and 14-dimensional action/state arrays for an example AC1 task; example task metadata is not the entire corpus schema.
- Licence caveat: MIT is the HF dataset-card field, but the paper says source assets include RoboTwin, GenManip, PartNet-Mobility, GRU-Scene, commercially acquired articulated assets, SDGScenes and 3DGS-derived scenes. Upstream asset licences/redistribution rights must be audited individually before repackaging or mirroring the full corpus. No source bytes were copied in this audit.

## Actual AI experiments
- SMART-VLA is pretrained exclusively on SMART-Data, then task-specific post-training uses SMART-Sim-generated demonstrations. The paper compares SMART-VLA with SMART-VLA without S1 pretraining, SMART-VLA(Real), and pi0.5; simulation comparisons also include pi0/pi0.5 and GR00T variants.
- LIBERO: SMART-VLA 96.8% average success vs 94.7% same architecture without S1 pretraining, 94.2% pi0, 94.7% Qwen3-VL-pi, and 96.9% pi0.5.
- RoboCasa365: 28.8 average vs 20.0 without S1, 23.9 GR00T N1.5, 21.9 GR00T N1.6, 16.9 pi0.5, 14.8 pi0. Composite unseen is still only 7.5%.
- Real robot: 12 articulated-object tasks across three platforms (dual-arm RealMan RM75, R1Pro, AC1); each policy/task success rate is computed over 15 independent trials. SMART-VLA overall 76.7%, compared with 50.0% for SMART-VLA(w/o S1), a +26.7 percentage-point average difference. It peaks at 85.0% on AC1 and 84.4% on R1Pro. This is direct zero-shot sim-to-real evaluation after synthetic task-specific post-training, not zero-shot from the raw pretraining checkpoint.
- Unseen-height robustness: AC1 deployment height +10 cm relative to synthesis; SMART-VLA average drop 7.5 points vs 19.2 for pi0.5 and 45.0 for no-S1.
- Data-efficiency experiment: nested task-specific synthetic post-training subsets of 500, 200, 100, 50, 10, and 1 episodes; 15 independent physical trials per policy/task. Example R1Pro bucket-handle success rises 13.3% (1 episode) to 73.3% (50 episodes); drawer pulling only reaches 40% at 200 episodes.
- Important metric distinction: LIBERO and RoboCasa365 are simulation benchmark results; 76.7% is a real-robot success rate. Do not pool them.

## Split, leakage and validity risks
- The public dataset page exposes a single train split; no independent held-out test split/episode manifest was verified. The paper's real-world task-specific post-training sets are separate synthetic task sets (500 episodes/task) and physical evaluations, not a public fixed split of the >1M pretraining corpus.
- The 15 trials are independent physical rollouts per policy/task, but only three robot platforms and 12 task/platform settings are covered. This does not establish broad unseen-object, unseen-task or unseen-embodiment generalization.
- Some tasks use object/scene/asset families represented in the synthesis corpus; the paper does not establish a global asset-disjoint split between all pretraining and all downstream tasks. Treat object-level leakage/generalization as unresolved.
- The paper's own limitations include lower synthesis throughput for long-horizon tasks, possible LLM task-generation hallucinations, and significant manual articulated-asset processing.
- Data-card Viewer rows, frame count, episode count and hours are distinct units. Never compare them as interchangeable sample sizes.

## Reproducibility
- Paper gives a 31-page technical report and detailed appendices for training and evaluation; project page links a SMART-VLA model repository and dataset. The public dataset has a LeRobot v3.0 structure, metadata, Parquet, video and task files.
- This audit did not download the 2.03 TB corpus, execute training, verify a fixed snapshot SHA, or compute local file hashes. Full model weights/code and all asset dependencies must be pinned before claiming exact reproduction.
- No dataset mirror or extracted subset was created.

## Admission recommendation
Strong candidate for the robotics main list once (1) pending P/D numbering is reconciled, (2) an immutable dataset revision is pinned, and (3) the per-asset upstream redistribution rights are mapped. Until then, retain as candidate-only; official download remains available from the author/host dataset page under its MIT card declaration, subject to upstream asset conditions.
