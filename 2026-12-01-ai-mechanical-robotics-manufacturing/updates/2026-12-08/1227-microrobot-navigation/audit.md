# D238 / P225 — Microrobot navigation dataset and paper audit

Checked: 2026-12-08 (Asia/Shanghai)

## Primary sources
- Nature Machine Intelligence, *Minute-scale training for microrobot navigation*: https://doi.org/10.1038/s42256-026-01305-w
- Publisher full text: https://www.nature.com/articles/s42256-026-01305-w
- arXiv history: https://arxiv.org/abs/2608.00854 (v1 2026-08-01; v2 2026-08-09)
- Zenodo dataset v1: https://zenodo.org/records/21719761
- CUHK institutional publication record: https://research.cuhk.edu.hk/en/publications/minute-scale-training-for-microrobot-navigation/

## Dataset facts
Zenodo v1 was published 2026-07-31 under DOI 10.5281/zenodo.21719761. The record identifies one ZIP, `vascular_env_2d_sim.zip`, 42.9 MB, platform MD5 `f449bbed96801c37ad689024df824984`, CC BY 4.0. The description says the source Figshare collection contained 43,133 samples pairing an artificial vascular channel with a simulated microswarm. The released derivative removes the microswarms and deduplicates the channels, leaving 14,753 unique vascular channel instances. These are simulated geometries, not patient-derived vascular scans or physical trajectories.

Metadata discrepancy: the Zenodo file table says 42.9 MB, while the same record's Data volume field says 1.8 GB. We preserve both values and do not infer which represents the downloadable v1 payload without byte-level retrieval.

## AI experiment
The paper reports a fully vectorized simulator, PPO-based actor-critic navigation policies and a task-shaping-regularization (TSR) reward. It reports >10,000 parallel artificial vascular environments, about 190,000 transitions/s, training in under 10 minutes, at least 33.7% reduction in action variation and at least 2.1% increase in obstacle clearance across evaluated scenarios. It also reports zero-shot transfer across microrobot types and scenarios. The Nature page describes long-horizon real-world repeated trials: 15 independent trials per trajectory in circular and channel environments. Simulation throughput and physical robot transfer are kept separate.

## Split/leakage audit
No fixed train/validation/test manifest was verified in the publisher or Zenodo record. Because initial and target positions are randomly sampled within each environment, splitting individual episodes or start-goal pairs can leak the same vascular geometry across train/test. Recommended protocol: group by unique channel/environment ID; additionally hold out topology families (branch count, channel width profile, open-sided/curved geometry) for stronger OOD evaluation.

## Download/extraction status
The Zenodo page and direct file URL are accessible as web evidence, but the current execution container could not resolve zenodo.org (DNS failure). No ZIP bytes were downloaded, extracted or cleaned; no local SHA-256 was computed. The platform MD5 above is quoted from Zenodo, not independently recomputed.

## Scope decision
D238 is a simulation-geometry dataset with a verifiable downstream AI experiment and open CC BY 4.0 access. It is useful for navigation-policy training and geometric OOD research, but must not be described as real-world vascular measurement data.
