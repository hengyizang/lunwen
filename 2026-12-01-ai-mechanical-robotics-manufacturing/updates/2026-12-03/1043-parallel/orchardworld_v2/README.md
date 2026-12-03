# OrchardWorld-Sim v2 candidate audit

## Qualification

This is a strong **AI × robotics** increment. The publisher describes a physics-grounded digital orchard in which a 15.4M-parameter action-conditioned latent-dynamics model predicts harvest success, detachment, branch contact, damage, visibility and execution time. The released data and checkpoints are intended to reproduce model ranking and closed-loop planning experiments.

The official record reports **20,394 valid decisions from 4,880 randomized trees**. On detector-only versus latent-dynamics features, detachment AUROC is 0.664 versus 0.778 and harvest-success AP is 0.245 versus 0.469. On 16 unseen procedural tree-generation seeds, the calibrated planner reports 55.6% harvest success and 39.7% branch contact over three closed-loop runs, versus 33.1% and 61.6% for detect-and-pick in one run. This comparison has unequal replicate counts and is simulation-only.

## Dates, versions, scale and license

- Zenodo concept record `23572537`; first concrete record `23572538` published **2026-10-22**.
- Current record `24647511`, rendered as **v2**, published/created/modified **2026-11-29**.
- v2 contains six files totaling **5,837,201,827 bytes**: a 3,957,841,920-byte dataset array tar, 1,677,885,440-byte checkpoint tar, 139,274,240-byte two-step counterfactual tar, 62,197,760-byte prediction tar, README and SHA manifest.
- License: **CC BY 4.0**. All observations are simulated with OrchardBench/NVIDIA Newton; there is no real-orchard validation.
- The v2 record is a substantive update: v1 contained only a 1.23GB rollout tar and a 1.30GB checkpoint tar; v2 adds the processed arrays, prediction dumps, two-step rollouts and replaces/expands the checkpoint package.

The official README distinguishes 21,943 logged decisions in `table.csv` from the **20,394 valid decisions** used in the reported AI experiments. These must not be treated as the same unit.

## Data actually retrieved and checked

The complete official `orchardworld_prediction_dumps.tar` was downloaded. Its MD5 matches Zenodo (`3e90c30ff7a4b2aac9eb98b9d1f7e59f`); local SHA-256 is `177e93be49de90467fdd7a38f5bcca670a87eca001f86bb6eac95e95975deefb`. It contains **288 loadable NPZ files** and no pickle object was required.

For compact redistribution this directory preserves 12 unmodified NPZ files: the full latent model seed 0, gradient-boosted model, no-action ablation and rule baseline on validation/test/counterfactual splits. Across all included models, the validation set has 2,156 unique indices and the test set 1,767 unique indices, with **zero val/test index overlap**. The counterfactual dump has 3,697 rows; its integer `idx` field is not assumed to share a global namespace with main-split rows because overlapping integers have different target tensors.

The prediction dumps do not expose procedural tree seeds. Therefore this audit cannot independently verify the publisher's claim that the closed-loop test used 16 unseen seeds. The 4GB processed-array archive or an explicit split manifest is required for that check. Likewise, the official description reports three planner runs versus one baseline run, so uncertainty and paired-seed significance cannot be reconstructed from the headline percentages alone.

## Reproduction files

- `audit.py` loads every preserved NPZ with `allow_pickle=False`, checks unique indices, consistent split membership and val/test disjointness.
- `audit.json` records scale and overlap results.
- `prediction_subset_inventory.csv` fixes byte sizes and SHA-256 values.
- `source_manifest.csv` records official files, platform hashes and what was actually retrieved.
- `raw/` preserves the two Zenodo API records, publisher README and SHA manifest.

Primary source: <https://zenodo.org/records/24647511>

