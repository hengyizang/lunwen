# P290 / D500 — first-party source register

Snapshot date: 2026-12-16 (Asia/Shanghai)

1. **Authors' project page** — LIBERO-PeRM overview, benchmark composition, tasks, preferences, dataset description, model results, and NeurIPS 2026 Evaluations and Datasets Track identification.  
   https://libero-perm.github.io/

2. **Official Hugging Face dataset card** — ZhixuLi/LIBERO-PeRM. Search-indexed official card snapshot exposes the CC BY 4.0 tag, 20,661 episodes, 219 missions, 360 mission datasets, 263 GB, LeRobot v2.1 conversion by 2026-12-12, lossless HDF5 conversion and per-source-HDF5 SHA-256 lineage in manifest.json.  
   https://huggingface.co/datasets/ZhixuLi/LIBERO-PeRM

3. **arXiv paper** — Zhixu Li, Keqian Tang, Litian Gong, Jingyu Yao, Wenqian Zhang, Tianze Xu, Zehao Wang, Yuping Wang, Junge Zhang, Jiachen Li, “LIBERO-PeRM: Benchmarking Personalized Robotic Manipulation,” arXiv:2610.22372 v1, first submitted 2026-10-15. DOI: 10.48550/arXiv.2610.22372.  
   https://arxiv.org/abs/2610.22372

4. **Official project results page** — exact SR/SA metrics, six zero-shot VLA policies, π0.5 fine-tuning comparisons, ten evaluation runs with fixed checkpoints.  
   https://libero-perm.github.io/

5. **Official project code/reproduction entry** — linked from the project page; used only to verify that generation/evaluation code and reproduction scripts are part of the release, not as a source for selecting the research topic.  
   https://github.com/tasl-lab/LIBERO-PeRM

### Date and version distinctions

- Paper first public date: 2026-10-15 (arXiv v1); this is not the dataset's first-release date.
- Original demonstration representation: HDF5, available before the 2026-12-12 format conversion (exact initial dataset release date not established in inspected official metadata).
- Current checked data representation: lossless LeRobot v2.1 conversion, stated by the official dataset card as converted by 2026-12-12.
- Dataset card's 20,661 episodes / 263 GB and project page's 40.8K rollout episodes are retained as two separate published counts pending an official reconciliation.
