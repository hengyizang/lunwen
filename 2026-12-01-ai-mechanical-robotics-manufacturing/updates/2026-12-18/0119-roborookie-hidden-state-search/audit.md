# P301 / D504 — RoboRookie hidden-state search benchmark audit

Audit date: 2026-12-18 (Asia/Shanghai)

## Identity and dates
- Paper: Kai Ye et al., *RoboRookie: Benchmarking Embodied Manipulation in Realistic Hidden-State Search Tasks*.
- arXiv: 2612.26252v1; first submitted 2026-12-16 09:52:50 UTC.
- No journal DOI or peer-reviewed publication verified at this audit; arXiv-issued DOI is 10.48550/arXiv.2612.26252.
- Author project release news says code/assets/harness/initial leaderboard were released 2026-12-12. Keep this resource release date separate from the paper's 2026-12-16 first-public date.

## Actual AI experiments
- Eval-only dual-arm tabletop manipulation benchmark; five tasks: Cabinet Gold, Valet Tokens, Foam Parcel, Fruit Basket, Cat Litter.
- Three tracks: RGB, RGB-D with visible-surface depth query, and privileged Oracle with exact target count/3D poses.
- Six multimodal models compared: GPT-6.3 Astra, GPT-6.2 Astra, Gemini 4 Neon, DeepSeek-V4.1-Flash, Qwen4-Max, Qwen4-35B-A3B.
- Official standard RGB leaderboard reports 60 episodes/model (5 tasks × 4 fixed seeds × 3 repeats). GPT-6.3 Astra SR 68.3%; GPT-6.2 Astra 51.7%; Gemini 4 Neon 38.3%; DeepSeek-V4.1-Flash 21.7%; Qwen4-Max 16.7%; Qwen4-35B-A3B 3.3%.
- The paper separately decomposes target-free K=0 vs target-present K>0, false-done vs timeout, completion, Pass^3/Pass@3 and time-weighted success. For target-present RGB, the leading reported model's TP-SR is 60.0%, not the headline overall SR.
- Benchmark is intentionally eval-only: no train/dev split, no task-specific training data. Evaluation is repeated over fixed seeds and three repeats; results are simulation rollouts, not physical robot production trials.

## Data and artifacts
- Evaluation rollouts: author-linked Hugging Face dataset `Elvinky/roborookie-eval-media`, MIT-labelled; 100,028 rows, 7.81 GB as displayed on 2026-12-18. Includes per-episode logs, ATIF trajectories, verifier summaries, transcripts and camera frames for RGB/RGB-D/Oracle model-track runs. The page links full 60-episode model-track artifacts.
- Scene/robot assets are a separate bundle `Elvinky/RoboRookie-Assets`, version v1.0, 1,246 canonical files / 877 MB. It is mixed-licensed: custom assets MIT, NVIDIA SimReady CC BY 4.0, PolyHaven CC0, ARX X5 robot assets adapted from RoboDojo/ARX with third-party terms to be checked. Do not mirror the whole bundle as if it had a single MIT licence.
- Code/harness: author repository states MIT. Dataset and code licences are distinct from the paper and from third-party assets.
- Dataset first-public date and immutable dataset commit/revision were not established from the dataset landing page; do not substitute the arXiv paper date. Record the observed size/row count as a dated snapshot, not a versioned release assertion.

## Reproducibility and leakage
- Author README gives Isaac Sim 5.1, cuRobo v2, `uv` setup, environment server, model client and Harbor 60-episode evaluation. Fixed seeds and repeats are stated.
- Evaluation logs make model outputs auditable, but hosted API model snapshots, pricing, runtime/provider configuration and leaderboard status can change. Pin model IDs and API dates in any replication.
- Since there is no train/test split, do not describe this as a supervised generalization benchmark. Treat the fixed seed/repeat evaluation set as a finite benchmark suite; avoid tuning prompts against the public episodes and then reporting them as unseen test results.
- The 3D/Oracle tracks are diagnostic upper bounds, not equivalent to RGB end-to-end deployment.
- Asset bundle has mixed upstream licences. No data copied or redistributed in this batch; no local SHA-256 is claimed.

## Admission decision
Admit P301 and D504 (evaluation-rollout archive) as separate paper and data records. Do not register the mixed asset bundle as a redistributable raw dataset; retain it as an official dependency with component-level licence notes.
