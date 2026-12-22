# AIRoA MoMa 5k — detailed evidence audit

## 1. Publication identity and dates
- Title: *AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training*.
- Authors: Ryosuke Takanami, Petr Khrapchenkov, Jumpei Arima, Takuya Okubo, Genki Sano, Akinobu Mizutani, Tomohiro Motoda, Kensuke Chiyoma, Masafumi Takahashi, Akihito Goto, Yue-Hua Wu, Hakaru Tamukoh, Hiroshi Bito, Yukiyasu Domae, Yusuke Iwasawa, Yutaka Matsuo, Tetsuya Ogata, Kei Ota, Tatsuya Matsushima.
- arXiv: 2611.40310v1; first submitted 2026-11-30 02:53 UTC (not the same as the public dataset's earlier/later release history).
- DOI: 10.48550/arXiv.2611.40310 (arXiv-issued DOI; no journal DOI established in this audit).
- Public dataset identifier: `airoa-moma-5k`; current dataset card describes a LeRobot v3.0 packed artifact, while the companion bucket exposes the earlier per-episode v2.1 layout. Treat these as format/version variants of the same public corpus, not separate datasets.

## 2. Actual AI experiment
- Base model: π0.5 VLA (PaliGemma/Gemma-2B language backbone; 300M-parameter action expert).
- Continual pre-training objective: flow matching; 250,000 updates; global batch 2,048; 64 NVIDIA H200 GPUs. Language backbone frozen; action expert and action head updated; LoRA rank 16 on head/hand vision encoders. 75 tasks sampled uniformly.
- Crucial corpus distinction: CPT used the **internal training collection**, 4,046,550 PA episodes / 15,952 h, not the public 1,184,259-episode / 5,025-h release.
- Real-robot downstream validation: fine-tuned CPT checkpoint on five tasks (one/two bottles, box, microwave, mug), each decomposed into 2–4 primitive actions. PA-level outcomes: 60/70 successes (85.7%). Direct fine-tuning of public π0.5 baseline: 35/42 (83.3%). These are not a controlled comparison because the two runs used different fine-tuning budgets (50k vs 200k updates) and different trials per PA (5 vs 3).
- The paper explicitly says each PA was tested independently from a designated initial state; this is **PA-level**, not complete short-horizon-task success. Long-horizon household rollouts are qualitative examples.
- The model-side result supports the platform's training recipe, but not a claim that the public 5k artifact itself generated the CPT checkpoint.

## 3. Public dataset scope, version and size
- Public release: 1,184,259 successful primitive-action episodes; 180,905,084 frames; 5,025.1 h at 10 Hz.
- Source hardware: 44 physical Toyota Human Support Robots (HSRs), five sites; collection period April 2025–January 2026 per the current dataset card.
- 75 curated tasks; 93 short-horizon-task templates; 531 defined / 358 observed PA labels; 425,518 reconstructed SHT instances; 1,985 distinct PA sequences.
- Modalities: head and hand RGB (640×480), 8-D joint state, 11-D relative action including planar base increments, end-effector pose, six-axis wrist wrench history (100-sample window), servo telemetry (position, velocity, effort/torque, current, temperature).
- Public corpus is success-only. Failed executions remain in the internal/raw pool. The public artifact is later than the frozen training collection and is curated more strictly.
- Only 2.6% of reconstructed public SHT executions contain the complete PA chain. The dataset has a long-tailed task/site distribution; the two largest sites account for 91.3% of PA episodes (60.7% + 30.6%).

## 4. License and access
- The public dataset is gated by AIRoA Public Dataset Terms of Use; the Japanese `LICENSE.ja.md` is identified as authoritative.
- Dataset card summarizes: research/development use only; no commercial resale; no redistribution of the dataset, derivative datasets or derivative models to third parties. Do not mirror or repackage it.
- The converter `rebake` is separately Apache-2.0; that software license does not override the dataset terms.
- The paper is hosted on arXiv under arXiv's perpetual non-exclusive distribution license; that is not a dataset license.
- Access requires accepting the dataset terms. No raw data or derivatives were downloaded in this batch.

## 5. Reproducibility and split/leakage audit
- The public dataset card marks the release as **train only**; no predefined held-out test split is provided.
- Each episode includes execution UUID, PA position in the chain, task/template, site, robot and success label. This enables users to construct execution-, task-, site- or robot-held-out protocols.
- Do not randomly split frames or PA episodes from the same SHT execution across partitions: adjacent PAs share the same task context and may share scene/objects/conditions. Group by execution UUID first; for transfer claims, additionally hold out site/robot and/or task templates.
- Success-only curation introduces selection bias and removes failure recovery evidence. Do not infer failure-robustness from this public subset.
- The public corpus shares the 75-task/93-template taxonomy with the internal training collection and includes recordings after the internal collection was frozen. Exact per-episode overlap is not established by the paper; avoid claiming fully independent task-domain evaluation.
- 4,608 episodes have a padded wrist-wrench history (one sample repeated to fill the 100-sample window); treat this as a signal-quality flag in any tactile/force learning.
- Base motion is represented as relative increments, not absolute odometry; absolute pose reconstruction should not be claimed from these fields alone.

## 6. Formal admission decision
**Candidate-only, no P/D identifier.** It is a high-value open-access-to-research dataset with an actual associated VLA experiment and public checkpoint/code, but the strongest reported CPT experiment uses a separate internal corpus, while the public data is train-only and non-redistributable. Formal inclusion requires a future paper or official benchmark that directly trains/evaluates on the public artifact with auditable held-out splits, or an explicit author clarification linking the released public episodes to a reproducible training/evaluation result.
