# 2027-01-01 11:19 — HandsOn v1.2 and Bench2Dex Tactile 2.0 audit

## Executive disposition

- **HandsOn (existing D225 / P211): substantive protocol update, no new dataset or paper ID.** Official release v1.2 was published 2026-12-31. It changes T17 task-language semantics and Comb03 contact checking. The old paper scores are not rescored; controlled regression diagnostics show T17 success counts changed slightly under corrected instructions. New runs must use the v1.2 tag and `handson-eval-v1.2`.
- **Bench2Dex: high-quality new dataset/benchmark candidate, not assigned a D/P ID in this addendum.** The paper is arXiv:2609.15726v1 (first public 2026-09-14; arXiv DOI 10.48550/arXiv.2609.15726). ModelScope lists a Tactile 2.0 release updated 2026-12-11, 397.96 GB, Apache-2.0. The benchmark paper has real AI-policy comparisons and a reproducible simulator protocol. However, the Tactile 2.0 dataset card is sparse; exact episode/file counts and the mapping from the v2.0 data package to the paper's ~1.3K demonstration corpus need a file-manifest audit before main-list indexing.

## 1. HandsOn v1.2 — existing D225 / P211

### Version and publication dates
- Paper first public: 2026-10-19, arXiv:2610.26765v1, DOI 10.48550/arXiv.2610.26765.
- ICLR 2027 acceptance announcement: 2026-12-16.
- v1.2 release tag: 2026-12-31; package version 1.2.0.
- Evaluation protocol: `handson-eval-v1.2`; use a fresh run directory and clean checkout at tag `v1.2`.

### Exact changes
- T17: corrects canonical instruction, 32 training paraphrases, eight held-out paraphrases, and visible latch threshold. Right hand depresses near lever to >=25° for five consecutive control steps; left hand pushes door after release; door must reach >=45° and hold.
- Comb03: checker now registers either hand against both block and lid. The required handoff and right-hand lid pickup sequence is unchanged.
- Historical leaderboard scores/ranks/submission files are unchanged and were not rescored.

### Regression diagnostics in v1.2 release notes
Matched public seeds, same checkpoint compared with itself, native PhysX:
| Task/checkpoint | Original | Corrected |
|---|---:|---:|
| T17 π0.5 step 120k | 70/100 | 67/100 |
| T17 OpenWAM step 70k | 73/100 | 71/100 |
| Comb03 π0.5 step 120k | 0/25 | 0/25 |
| Comb03 OpenWAM step 70k | 0/23 | 0/23 |

For T17, the first action chunk changed in every matched pair; correction did not reliably improve success. For Comb03, tested checkpoints failed at initial block pickup, so those trials cannot estimate the gain for policies that reach the lid. The authors explicitly state that a complete successful policy rollout from handoff through closure has not been verified.

### Existing dataset scope and split (unchanged)
- 18,000 PhysX/Wuji1 demonstrations, 6,053,555 timesteps at 30 Hz, 15,178 train and 2,822 validation episodes; train/validation are collection-session separated.
- Separate Newton raw releases must not be added to the PhysX LeRobot corpus: 10,000 trajectories each for Wuji Hand 2 and Sharpa Wave W02.
- Existing data license: MIT for dataset/reader, with third-party assets retaining their own notices.
- Core-50 and Transfer-16 are different evaluation tracks; trained policy and prompted VLM budgets are not directly comparable.

### Leakage/reproducibility notes
Keep all frames and derived annotations from one source episode/session in one split. The v1.2 tag and protocol name are material: do not mix v1/v1.1/v1.2 results in a single leaderboard row. Reproduce historical submissions with their recorded evaluator commit, not current v1.2. The v1.2 release notes are regression diagnostics, not a rescore of the historical leaderboard.

## 2. Bench2Dex — new candidate

### Paper
- Title: *Bench2Dex: Benchmarking Visuo-Tactile Bimanual Dexterous Manipulation Across Dexterous Hands*.
- Authors: Zhenjie Yang et al.
- First public: 2026-09-14, arXiv:2609.15726v1.
- DOI: 10.48550/arXiv.2609.15726 (arXiv DOI; no journal/conference DOI verified in this audit).
- 26 bimanual long-horizon tasks, 12 dexterous hand embodiments, about 1.3K human-teleoperated demonstration trajectories.
- Eight synchronized modalities include RGB, depth, joint/object state, action, shared simulated visuo-tactile representation, 2D/3D boxes and occupancy grids.
- Tactile images are simulated ray-cast contact-distance maps, quantized to 8-bit values. They are not real tactile sensor force readings and are not asserted to reproduce a specific sensor.

### Actual AI experiment
ACT and Diffusion Policy are trained from scratch; π0.5 and GR00T N1.5 are fine-tuned from public checkpoints. Each of 26 task–embodiment settings is evaluated with 50 rollouts in each of four channels (None, Equivariance-only, Invariance-only, Full): 26 × 4 policies × 4 channels × 50 = 20,800 episodes.

Equal-weight four-channel mean success:
- GR00T N1.5: 28.3%
- π0.5: 20.3%
- ACT: 18.0%
- Diffusion Policy: 7.1%

Under Full combined shift, GR00T recorded 258/1,300 (19.8%) and π0.5 256/1,300 (19.7%). The two-success difference is not a meaningful robust separation by itself. The benchmark uses executable terminal predicates with 0.5 s default dwell; transient contacts do not count as success. Each table entry is 50 rollouts, and per-episode resolved seeds/generalization parameters are retained.

### Training and reproducibility
- π0.5: pretrained public pi05_base; fine-tunes non-LoRA PaliGemma-2B VLM backbone and Gemma-300M action expert; 2,000 steps, global batch 256, AdamW.
- GR00T N1.5: full-parameter fine-tuning; 20,000 steps, global batch 64, single H100; four synchronized RGB views, proprioception and task prompt.
- ACT: from scratch, ResNet-18 multi-view encoder and Transformer cVAE; up to 6,000 epochs on RTX 4090.
- Evaluation uses deterministic task-partitioned episode seeds; 50 rollouts per policy/channel/task-embodiment setting.
- Generalization axes distinguish nuisance changes (background, texture, lighting, distractors, camera pose) from task-relevant geometry changes (object pose, table height).
- These are simulator results. The paper cautions simulated tactile observations do not replace real tactile sensing. Cross-embodiment benchmark coverage does not establish real-hardware transfer.

### Data release and license audit
- Official project page announces Tactile 2.0 release in 2026-12; official ModelScope card shows `Bench2Dex/Bench2Dex_tactile2.0`, 397.96 GB, updated 2026-12-11, Apache License 2.0.
- Official project GitHub code is MIT.
- Exact v2.0 file inventory, episode count, immutable dataset revision, and whether the 397.96 GB includes all assets/checkpoints are not established by the sparse ModelScope card in this pass. Do not infer the paper's 1.3K trajectory count equals the complete v2.0 package size or episode count.
- Tactile 2.0 announcement says coverage and patch alignment improved across all 12 hands. This is a release update, not a new model experiment; no new v2.0-specific AI score was found.
- Keep simulated tactile values separate from measured physical tactile data. Dataset licensing does not automatically relicense upstream robot/asset dependencies unless their notices say so.

## 3. CNCGEN status recheck (no new update)
The official Hugging Face card still describes preview-0.1 only: 20 fixed, non-random synthetic examples; 55 objects/operations/toolpath records; no real CNC records; no paper-aligned split; not a statistically representative sample. Preview data CC BY 4.0; two utilities MIT; upstream source notices retained. The README says full ~50k synthetic flows and 800 held-out real CNC records are not included. The repository commit history still shows the preview release on 2026-09-30 and README update on 2026-11-19; no later full-data release was found in this check. Do not claim new CNCGEN data extraction or a full release.

## Sources (primary / publisher / author release)
1. HandsOn official v1.2 release notes: https://github.com/TsinghuaC3I/HandsOn/blob/main/docs/releases/v1.2.md
2. HandsOn official repository and dataset/reproducibility notes: https://github.com/TsinghuaC3I/HandsOn
3. HandsOn paper: https://arxiv.org/abs/2610.26765
4. Bench2Dex paper: https://arxiv.org/abs/2609.15726
5. Bench2Dex author project page: https://bench2dex.github.io/
6. Bench2Dex Tactile 2.0 official ModelScope data card: https://www.modelscope.cn/datasets/Bench2Dex/Bench2Dex_tactile2.0
7. CNCGEN official dataset card: https://huggingface.co/datasets/jimmy-zhou/CNCGEN

## Work actually completed / not completed
- Completed: current public web search; primary paper and author release checks; existing index dedup check via connected GitHub; this audit text.
- Not completed: Exa API call; independent sub-agent execution; downloading or extracting Bench2Dex Tactile 2.0 (397.96 GB); downloading/extracting CNCGEN preview; local SHA-256 generation; independent model reproduction.
- No third-party binary data is redistributed in this addendum.
