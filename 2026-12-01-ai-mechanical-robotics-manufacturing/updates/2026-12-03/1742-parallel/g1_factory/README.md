# G1 Factory benchmark evidence package

## Decision

**Include as a high-quality robotics / smart-manufacturing increment.** The public dataset is tied to real closed-loop VLA experiments, has explicit version and Apache-2.0 terms, exposes complete numerical trajectories and videos, and has public baseline weights/configuration. The newer GR00T 2 report is old data paired with a new model/report and must be dated separately.

## Dataset identity and scale

- Official dataset: `nvidia/G1-Factory-Benchmark`, v1.0.
- First official commit: 2026-10-20 (`c0964348…`). Current fixed revision: `1c5b2fb…`, 2026-11-09; the later commit updates documentation rather than trajectory objects.
- Nine industrial humanoid loco-manipulation tasks, 100 teleoperated simulation demonstrations per task.
- Metadata audit: 900 episodes, 399,896 frames at 50 Hz, 7,997.92 seconds (2 h 13 m 17.92 s).
- Fixed main revision contains 1,800 LFS payloads: 900 Parquet trajectories and 900 videos, 1,301,623,364 logical bytes. This matches the official card's approximately 1.30 GB.
- License: Apache-2.0 for the dataset. Public policy weights use the separate NVIDIA Open Model License.

`raw/representative_episode_0000.parquet` is one **complete original numerical episode**, not a hand-picked row sample: 228,769 bytes, 331 × 16, episode 0, timestamps 0–6.6 s. SHA-256 `889b258dc423ad96be4072182ddfff4816df04fd94ce5cba61a1922da83a51ab` matches both the original main-branch LFS pointer and the Hugging Face conversion object. Video is intentionally omitted.

## Actual AI experiments

- Public GR00T N1.7 checkpoint: 3.144B-parameter VLA, fine-tuned for 20,000 steps on all 900 demonstrations (global batch 32, seed 42). It is evaluated for 100 closed-loop simulator episodes per task and reaches 69.4% mean success over 900 episodes.
- NVIDIA's 2026-11-09 GR00T 2 report trains on the same 100 demonstrations per task and evaluates the same nine-task protocol: 84.7% versus 69.4% for GR00T N1.7. The report is new; the dataset is not.
- An independently packaged NVIDIA DSRL steering actor gives a more explicit paired holdout on PushButton: frozen base 184/300 (61.3%) versus DSRL 246/300 (82.0%). Fixed seeds 5050–5199 and 6000–6149 were not used for training or checkpoint choice. This evaluator differs from the nine-task table, so 61.3% must not be substituted for 42%.

## Split and leakage limits

- The public release has **train only**; no demonstration validation/test split exists.
- Closed-loop evaluation uses fresh simulator resets, but the same nine task definitions, assets and simulator family seen during fine-tuning. This is in-distribution task evaluation, not unseen-task, unseen-layout or real-robot evidence.
- The GR00T N1.7/2 nine-task table does not publish evaluation seeds, repeat runs or confidence intervals. Model selection/test-as-validation cannot be ruled out.
- The fixed DSRL 300-episode bank is stronger, but it covers only PushButton and the same simulator family.
- Everything is simulation. No physical Unitree G1 trial is part of this dataset benchmark.

## Reproducibility boundary

The package preserves every small per-task metadata file, the public model cards, training configs, upstream weight checksum lists and one complete original episode. Full videos, the remaining trajectories and multi-gigabyte model weights stay at fixed official endpoints. GR00T N1.7 and DSRL weights/configs are public; GR00T 2 weights were still described as early access/coming soon on 2026-12-03, so its 84.7% result is evidence from the official report but not independently runnable from this release.

Run `python audit_g1.py` and `sha256sum -c SHA256SUMS` to reproduce the local structural checks.
