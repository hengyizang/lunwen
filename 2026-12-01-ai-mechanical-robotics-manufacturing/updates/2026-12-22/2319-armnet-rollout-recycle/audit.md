# Audit — ArmnetBench v0.1 rollout corpus

## What is new in this batch
The arXiv note submitted 2026-11-02 documents the release of all 3,718 labelled episodes from ArmnetBench v0.1. The original benchmark is an earlier project; this note and the v1.0 Hugging Face data cards provide the specific public release audited here.

## Counts and denominators
- 3,718 total episodes ≈26 hours.
- 600 teleoperated reference demonstrations (50 × 12 tasks).
- 3,118 policy rollouts: 724 successful, 106 suboptimal, 2,288 failures.
- Single-arm release: 2,499 episodes, 8 tasks, 1,127,881 frames, ~15.7 h.
- Bimanual release: 1,219 episodes, 4 tasks, 743,964 frames, ~10.3 h.
- Combined frames: 1,871,845. Three cameras per cell at 20 fps.
- Seven policies: ACT, Diffusion Policy, SmolVLA, π0, π0.5, GR00T N1.7, MolmoAct 2.

## Outcome counts by policy
| Policy | Rollouts | Success | Suboptimal | Failure |
|---|---:|---:|---:|---:|
| π0.5 | 359 | 171 | 14 | 174 |
| π0 | 359 | 126 | 19 | 214 |
| GR00T N1.7 | 360 | 106 | 13 | 241 |
| Diffusion Policy | 360 | 96 | 11 | 253 |
| ACT | 480 | 70 | 14 | 396 |
| MolmoAct 2 | 720 | 92 | 15 | 613 |
| SmolVLA | 480 | 63 | 20 | 397 |

Do not rank policies by raw success counts: rollout counts differ, and repeat sessions are not uniform. The overall 73.4% failure rate refers to policy rollouts only, not all 3,718 episodes.

## Reproducibility risks
1. No formal train/validation/test manifest is supplied for downstream reuse; the release combines common training demonstrations and policy evaluation rollouts.
2. Per-task policy training uses the same 50 demos, so downstream split should hold out whole episodes and preferably whole policy identities/tasks.
3. Labels are from a single operator. Only 106 suboptimal cases (3.4% of rollouts), so three-class learning is highly imbalanced.
4. Successful/suboptimal rollouts are truncated at completion; failures run until operator stop. Duration and idle-tail length leak outcome labels. Length-match or clip inputs.
5. The original leaderboard subset (2,518 rollouts) is not explicitly marked in metadata; only extra MolmoAct 2 sessions are separable by policy_repo_id.
6. Initial object positions were not recorded; three cells were co-located in one room; object wear and camera issues varied by policy. Policy identity may be inferred from camera artifacts.
7. RoboMeter format creates three rows per episode (one per camera); split by episode, never by row.
8. A rollout failure's next.done denotes operator stop, not necessarily an environment terminal state. Be careful when treating it as an offline-RL terminal signal.

## Licensing and payload
Both official dataset cards declare Apache-2.0 and version v1.0. Single-arm payload is 60.6 GB; bimanual payload 43.3 GB. Do not mirror the full payload. No small sample was downloaded in this run; no local extraction, cleaning or SHA-256 performed. Use the official sample tag only after verifying exact files and hashes.

## Scope
This is real-robot data, but it is low-cost SO-101 tabletop manipulation, not industrial factory deployment. It is valuable for failure-aware imitation, reward modelling, offline RL and policy evaluation, not evidence of production-line generalization.
