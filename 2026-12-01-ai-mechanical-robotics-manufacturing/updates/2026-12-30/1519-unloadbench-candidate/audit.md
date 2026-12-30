# UnloadBench — candidate audit (2026-12-30, Shanghai)

## Bibliographic record
- Title: UnloadBench: A Closed-Loop, Ground-Truth-Free Benchmark for Robotic Truck Unloading and Depalletizing
- arXiv: 2612.02100v1; first public version dated 2026-12-01.
- Authors: Haohua Que, Yishan Wang, Haojia Gao, Mingkai Liu, Qian Zhang, Aolin You, Rong Zhao, Qi Wei, Hua Li, Fei Qiao.
- Primary full text: https://arxiv.org/abs/2612.02100
- This is a new benchmark paper, not a claim of physical deployment performance.

## Benchmark and data units
- 2 tasks (truck unloading and pallet depalletizing), 4 difficulty tiers, 5 robot configurations.
- Full frozen test: 1,000 scenes = 125 scenes per task-tier cell.
- Mini test: 160 scenes; development split: 160 frozen scenes.
- Training generation: 10^6 seeds (seeds are not episodes or independent real-world examples).
- Released training assets include 300,800 labeled depth frames, 33,000 photorealistic RGB-D frames, and 3,500 verified pick outcomes.
- Main paper compares synthetic scenes against commercial deployment evidence: 1,125 reviewed machine picks and 704 human picks. These are validation references, not all publicly redistributable raw recordings.
- Reported paper-wide runs: 6,060 episodes.

## AI/system experiments
The benchmark compares a privileged oracle, a perception-only reference stack, a VLM picker, end-to-end policies (π0.5 and ACT), and a dual world model that ranks candidate picks by predicted outcomes and downstream effects.
- Truck UBS: oracle 68; dual world model 39; reference stack 3.
- Pallet UBS: dual world model 74; reference stack 50.
- The paper emphasizes whole-job closed-loop metrics over single-pick scores.
- Episodes are voided for >5 mm penetration or tip-over; carton damage rules include >5 mm compression or >2.5 kN.

## Reproducibility and split/leakage review
- Frozen full test, mini, and dev scenes are explicitly released; the training split uses 10^6 seeds.
- Evaluation is closed-loop, with sensor streams, proprioception and manifest available to systems, but not ground truth; benchmark ledger verifies claims.
- Test scene seeds are disjoint from train/dev. However, scenes are generated from shared procedural mechanisms and commercial/photo-derived layouts; this is not equivalent to independent real-world site or carrier generalization.
- Photo-derived portions inherit SCD licensing and should not be mixed with unrestricted procedural assets.
- Deterministic episode execution is reported on one CPU model with one physics thread. Full-test compute is substantial (paper reports 9,292 CPU-hours and 1,265 GPU-hours for all reported episodes).

## Availability and licence
- Code: Apache-2.0.
- Data: CC BY 4.0 except SCD-derived photo layouts, scenes and rendered frames, which are CC BY-NC-SA 4.0.
- Partner deployment statistics and reviewed/human-pick frames are subject to partner agreement; do not assume all real-site raw data is public.
- Paper release statement says protocol, scene generator, robot plugins, frozen splits, baselines, episode records and training data are released.
- No files were downloaded or mirrored in this audit; no local checksum is claimed.

## Disposition
High-value candidate for AI × robotics × intelligent logistics/manufacturing. Keep as candidate pending direct verification of release archive contents and checksums. No formal P/D identifier and no core-index edit in this batch.
