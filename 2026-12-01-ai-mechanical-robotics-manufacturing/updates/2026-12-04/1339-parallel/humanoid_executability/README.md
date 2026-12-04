# D195 / P188 · Humanoid motion executability audit

## Source and version

- Paper: *Plausible Is Not Executable: What Text-to-Motion Metrics Miss on a Simulated Humanoid Robot*.
- arXiv `2612.00551`: v1 submitted 2026-11-30; current v2 revised 2026-12-02.
- Paper DOI: `10.48550/arXiv.2612.00551` (arXiv/DataCite identifier, not a journal DOI).
- Official ancillary ZIP: <https://arxiv.org/src/2612.00551v2/anc/supplementary_material.zip>.
- Retrieved 2026-12-04. ZIP size `19,132,823` bytes; SHA-256 `dbd1a928565206be0a985f9f420fe06909d4706a4b223b6fd7b2b9dc1cf85e48`.
- The arXiv record is CC BY 4.0. The ancillary root contains an MIT `LICENSE`; third-party trackers, checkpoints and registered motion resources retain separate terms and are not redistributed here.

## Actual AI experiment

The authors generated 7,920 motions from four text-to-motion configurations (MDM-50, MDM-1000, MotionDiffuse and MoMask), retargeted them to a simulated Unitree G1, and evaluated each with two independently trained tracking controllers (ProtoMotions and GMT). The released `per_motion.csv` has 7,920 unique motion IDs and 51 fields, including both controller verdicts, fall/height checks, physical-plausibility metrics and intensity descriptors.

Our clean-room rerun of the official `scripts/from_csv.py` completed all 50 consistency checks. It reproduced:

- tracker agreement `0.920960`, Cohen's kappa `0.822502`;
- longest-flight AUROC `0.851197` (ProtoMotions) and `0.807149` (GMT);
- ProtoMotions success by flight band: `91.33%`, `94.24%`, `72.99%`, `22.94%`;
- skating within-flight-band AUROC only `0.515597` / `0.539353`;
- all 7,920 motions and every checked value matched `fig_data.json` and `numbers.tex`.

## Split, unit and leakage audit

- The primary analysis is descriptive evaluation of fixed generated outputs rather than a train/test prediction task.
- For the learned metric-gain and best-of-N predictors, the released code uses five-fold grouped cross-validation with whole `prompt_set:prompt_id` groups held out; the logistic analysis uses five repeats.
- There are 495 prompt-set prompt groups, four generators and four samples per generator/prompt. The independent uncertainty unit is therefore the prompt group, not each of 7,920 motions.
- We found 476 unique prompt texts: 19 exact texts occur in both prompt sets and are deliberately treated as different groups because the grouping key prefixes `prompt_set`. Identical semantics can therefore appear on opposite CV sides. The predictor uses motion features rather than prompt embeddings, so this is a correlation/leakage risk rather than direct text memorization.
- Every generator uses a single sampling seed (`seed=0`). Results do not quantify seed-to-seed generator variability.
- The study uses one simulated robot and two pretrained controllers. GMT was trained on AMASS; the paper notes possible overlap with the 194 BMLmovi real-motion controls. No physical-robot execution is reported.

## Files delivered

- `audit/archive_inventory.csv`: all 234 official ZIP members with size, compressed size and CRC.
- `audit/per_motion_stratified_64.csv`: deterministic representative subset, two rows from each prompt-set × generator × flight-band stratum.
- `audit/cross_set_duplicate_prompts.csv`: the 19 exact prompt texts repeated across both prompt sets.
- `audit/audit_summary.json`: recomputed counts, success rates, agreement, independent-unit and leakage boundary.
- `official/`: the package-level MIT license, official README, official lightweight checker and its immutable comparison files.
- `build_audit.py`: rebuilds this batch's inventory, representative subset and audit summary from the official ZIP.

The full 19.1 MB ancillary ZIP and its 4.17 MB complete per-motion table remain at arXiv; this repository stores only the documented representative subset and small reproducibility files.

