# BEHAVIOR Humanoid — 2026-12-30 public release follow-up
Audit date: 2027-01-01 17:19 Asia/Shanghai

## Substantive update
The prior candidate audit (PR #473) followed the 2026-12-28 arXiv submission while release/licensing status was unresolved. The authors' official project page now records a 2026-12-30 release of code and dataset. This updates the same benchmark; it is not a new P/D record.

## Primary sources
- Paper, arXiv:2612.44088 v1, first submitted 2026-12-28: https://arxiv.org/abs/2612.44088
- Author project/release news: https://behavior-humanoid.stanford.edu/
- Full paper and evaluation details: https://arxiv.org/html/2612.44088
- Separate BEHAVIOR-1K 2026 Challenge demo release (NOT this dataset): https://huggingface.co/datasets/behavior-1k/2026-challenge-demos

## Benchmark and data
- 50 multi-stage tasks, five scenes, Unitree G1 simulation.
- 200 teleoperated demonstrations per task = 10,000 demonstrations, about 160.5 hours.
- MuJoCo physics + Isaac Sim rendering; SONIC whole-body controller supplies the action representation.
- Demonstrations store SONIC motion tokens, camera views, proprioception and task progress.
- Official project news explicitly says code and dataset were released/open-sourced on 2026-12-30.
- Critical boundary: this is NOT the BEHAVIOR-1K 2026 Challenge demo dataset (20,000 episodes, 100 tasks, 3.27 TB, MIT card). Do not transfer that separate dataset's MIT license to BEHAVIOR Humanoid.
- The BEHAVIOR Humanoid project page does not expose a dataset-specific license or immutable dataset revision in the inspected public text. Release/access is confirmed, but redistribution rights and exact version pin remain unverified. Candidate-only; no D ID or data mirror until verified.

## Actual AI experiments
Four visuomotor policies: ACT, GR00T N1.7, pi_0.5, Xiaomi-Robotics-1.
- Multi-task training: 2,000 demonstrations per scene (200 per task over 10 tasks).
- Evaluated 30 tasks across restaurant, office and supermarket; 20 randomized trials per policy per task.
- Average success: ACT 12.8%, GR00T N1.7 11.8%, pi_0.5 26.7%, Xiaomi-Robotics-1 32.2%.
- Single-task vs multi-task on a 15-task subset: pi_0.5 rises 16.3% to 31.7%; Xiaomi-Robotics-1 rises 14.3% to 33.3%.
- Held-out objects/textures and randomized lighting reduce performance for all evaluated policies.
- Sim-to-real: only collect_into_basket succeeds on physical G1 (GR00T 3/10, Xiaomi 2/10); throw_into_pedal_bin and put_into_drawer have zero complete successes in reported real trials (some cells have fewer than 10 trials).

## Protocol and leakage cautions
- Checkpoint selection uses the same 20 trials subsequently reported for each candidate checkpoint; this is not an untouched final test set and may bias selected results upward.
- Multi-task training uses 10 tasks per scene, 200 demos each. Data volume, diversity and training budgets vary, so the effect of diversity alone is not isolated.
- Evaluation covers 30/50 tasks, not the entire benchmark.
- Sim-to-real tests are small (up to 10 real trials per task); only one of three tasks transfers successfully.
- Future independent replication should separate checkpoint-selection trials from final test trials and group splits by task/scene/object identity.

## Reproducibility
The paper specifies 20 randomized simulation trials per task, a five-times-mean-demonstration simulated time limit, success as completion of all ordered sub-stages, and mean progress as a second metric. Pin the exact repository release and dataset revision when available; the 2026-12-30 announcement alone does not supply a visible immutable data revision or dataset license.

## Decision
Substantive release-state update to the existing BEHAVIOR Humanoid candidate from PR #473. No new P/D ID, no core-index change, no third-party data copied, and no local checksum claimed. Dataset license and immutable revision remain gating items for formal admission.
