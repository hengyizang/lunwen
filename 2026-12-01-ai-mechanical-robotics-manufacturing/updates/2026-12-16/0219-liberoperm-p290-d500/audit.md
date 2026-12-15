# P290 / D500 — LIBERO-PeRM personalized manipulation benchmark audit

**Repository snapshot:** 2026-12-16 (Asia/Shanghai)  
**Paper:** Zhixu Li et al., *LIBERO-PeRM: Benchmarking Personalized Robotic Manipulation*  
**Paper identifier:** arXiv:2610.22372 v1; DOI 10.48550/arXiv.2610.22372 (arXiv DOI, not a journal DOI).  
**First public paper date:** 2026-10-15. Project page identifies NeurIPS 2026, Evaluations and Datasets Track.  
**Data-format revision checked:** official Hugging Face card states that on/through 2026-12-12 the previously HDF5 episodes had been converted losslessly to LeRobot v2.1. The card says `manifest.json` preserves the SHA-256 of each source HDF5 dataset. This is a substantive format/accessibility update, not a new independent collection.

## 1. Dataset identity and coverage

- Official dataset: https://huggingface.co/datasets/ZhixuLi/LIBERO-PeRM
- Official project and benchmark: https://libero-perm.github.io/
- Current official card search snapshot reports **20,661 episodes**, **219 missions**, **360 mission datasets**, and **263 GB** in lossless LeRobot format. These are distinct units: episode count is not mission count or dataset-directory count.
- Project page separately summarizes **40.8K rollout episodes** across 312 tasks/five suites. This does not numerically match the 20,661-episode HF export. The public materials inspected do not explain whether the difference reflects paired source trajectories, a subset/export filter, or a counting convention. Keep both claims separate; do not silently replace one with the other.
- Benchmark structure: 312 tasks in five suites: SinglePref (100), PrefScale (100), PrefConflict (48), PrefCompose (64); ComprePref rewrites prompts for tasks in the other suites and adds no new tasks. Preference taxonomy has 37 single preferences and 18 paired preferences across motion, skill, and user-profile levels.
- Observations include third-person and wrist RGB views, full simulator states, subtask metadata, and per-step preference signals. Data are simulation-derived, not a real-robot sensor collection.
- HF card metadata labels the dataset **CC BY 4.0**. The license applies to the released dataset contribution as represented by that card; preserve attribution and upstream LIBERO/software/asset notices when using it.

## 2. Actual AI experiments

The paper evaluates six VLA policies zero-shot: OpenVLA-OFT, π0-fast, π0.5, GR00T-N1.6, SmolVLA, and UniVLA. Fine-tuning experiments use π0.5 as the strongest zero-shot baseline. Task success rate (SR) and preference satisfaction (SA) are deliberately reported separately; failed episodes contribute zero to SA.

Selected published results:
- Zero-shot π0.5: no-preference SR 97.6%; all-preference SR/SA 66.67/37.92%; motion SR/SA 97.50/24.38%; skill 100.00/25.00%; user-profile SR/SA 19.12/19.12%.
- π0.5-LoRA: all-preference SR/SA 84.96/82.48%.
- π0.5-Mix-LoRA: no-preference SR 91.00%; ComprePref SR/SA 72.83/70.07%, compared with 44.00/42.64% for preference-only π0.5-LoRA. Mixed training is not uniformly better: motion preference SR/SA is 66.88/66.06%, below the non-mixed fine-tuning result.
- Fine-tuned results are reported as mean ± standard deviation over 10 evaluation runs with fixed checkpoints; these are evaluation-run repeats, not ten independently trained model seeds.

## 3. Split and leakage audit

The project page describes three generalization settings: in-domain, task-or-layout, and preference-level. The benchmark distinguishes task completion from preference satisfaction and documents task/layout and preference-level generalization questions.

The public project page and card snapshot inspected here do **not** expose a single global, machine-readable train/validation/test manifest with a complete per-episode assignment and pinned immutable HF commit. The card's `manifest.json` source-HDF5 SHA-256 lineage is useful for conversion provenance but is not, by itself, a split manifest. Do not claim a fully auditable fixed split from that hash manifest alone.

Recommended reproduction discipline:
1. Keep all episodes from the same mission/task/layout and its paired preference/no-preference variants in a single split whenever evaluating unseen task/layout generalization.
2. For preference-level generalization, group by preference identity and task family; do not split near-identical generated trajectories or prompt rewrites across train and test.
3. Treat paired variants and multiple trajectories generated from the same base LIBERO layout/seed as correlated units.
4. Report SR and SA separately; do not collapse preference adherence into task success.
5. Pin the HF commit and LeRobot code version, and verify manifest hashes before conversion/training.

The dataset is generated procedurally: VLM-assisted minimal scene edits/plans, a library of heuristic skills seeded by human demonstrations, and OMPL planning over randomized initial states. This is valuable controlled simulation supervision, but it is not equivalent to 40.8K human teleoperated physical-robot demonstrations. Results do not establish real-robot transfer.

## 4. Reproducibility and access

The official project page states that it releases per-mission LeRobot datasets, BDDL scenes and mission files, preference metrics, generation/evaluation code, policy servers, rollout client, and reproduction scripts for tables/figures. Current HF export is reported as 263 GB, so access is technically public but full retrieval is substantial. The HF card's reported episode count and the project page's 40.8K rollout count remain unresolved as described above.

## 5. Inclusion decision

**Include as D500 / P290.** It meets the requested AI-experiment threshold (six tested VLA policies plus controlled π0.5 fine-tuning, quantified SR/SA and ten evaluation runs), has a directly accessible official dataset card, a stated CC BY 4.0 dataset license, substantial structured data, and reproducibility assets. Keep explicit caveats for simulation-only evidence, the 20,661 vs 40.8K count discrepancy, and the absence of a publicly verified global split manifest/immutable revision in the evidence inspected.

No raw data were downloaded, transformed, or mirrored in this run. No local file hashes were computed. No data subset is redistributed by this PR.
