# RoboEscape cross-direction candidate audit

## Decision

**Recommend inclusion as a robotics benchmark dataset plus one paper record.** It is a genuine 2026-12-01 first release with accessible raw benchmark artifacts, a declared CC BY 4.0 licence, 100 physically verified Isaac Sim levels, and 560 released scored model attempts. It is not a real-robot dataset and it is not a training/test split benchmark; the unit is one frozen level–model attempt.

## Primary sources and dates

- Paper: Kaining Ying et al., *RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents*, arXiv `2612.02012v1`, submitted **2026-12-01 15:16:58 UTC**: <https://arxiv.org/abs/2612.02012v1>.
- Author project page: <https://fudancvl.github.io/robotics/roboescape/>.
- Official data release: <https://huggingface.co/FudanCVL/RoboEscape>.
- Repository history records the initial commit and release-plan card at **2026-12-01 03:33**. There is no semantic dataset version.
- Audited snapshot: full revision `09e972677244e83b437f7c4c903a3b011c831b60`, verified on 2026-12-03. The top-level browser reports **36.5 GB** and 44 commits; the current revision added the final Pro observation archive. Main is mutable, so the full revision must be recorded.
- The arXiv-issued DOI `10.48550/arXiv.2612.02012` was still marked pending registration on the official abstract page; use the versioned arXiv identifier as the primary identifier until registration is confirmed.

## Data, scale and licence

- 100 frozen levels: 20 each in Basic, Easy, Medium, Hard and Pro; one to twelve rooms, 21 mechanism families, 61 symbolic atoms and 55 atoms with physical templates.
- Every admitted level is solved by a symbolic planner and physically executed by a reference controller in Isaac Sim 5.1.
- 560 scored attempts from 11 models. Every model plays the same 20 Basic levels; GPT-6.2 Sol, GPT-6.2 Astra, DeepSeek-V4.1-Flash and LongCat-2.5 play all 100 levels; Claude Opus 5.5 also plays the 20 Easy levels.
- Each attempt retains simulator verdict, protocol, metrics, robot actions, contacts, transcript/harness stream, shell log, returned observations and workspace where present. Videos, derived shell images and server logs are excluded.
- The release card declares levels and episodes **CC BY 4.0** and texture assets CC0. It also explicitly warns that model outputs remain subject to model-provider terms; do not describe all 36.5 GB as unconditionally redistributable under CC BY alone.

The large release is not mirrored. This candidate retains the fixed-revision README, the 100-level index and the 560-attempt index, which are small CC BY 4.0 source artifacts.

## Actual AI experiment

Eleven vision-language/foundation models control a PandaOmron mobile manipulator through three RGB cameras, proprioception, six motor tools and a sandboxed shell. Success is the simulator's physical verdict: the entire base must exit, the confirmation button must be pressed, transitions must be valid and maximum base tilt must not exceed 20 degrees.

The paper reports:

- best Basic escape rate: **60%**;
- best 80-level multi-room escape rate: GPT-6.2 Sol **15/80 = 18.75%** (rounded to 19% in the table);
- GPT-6.2 Astra: 13/80 = 16.25%;
- DeepSeek-V4.1-Flash and LongCat-2.5: 0/80.

The released index independently reproduces those success counts. `audit_roboescape.py` also confirms exactly 560 unique `(tier, level, model)` cells, 100 indexed levels, 11 models and no duplicate scored cells.

## Evaluation-unit and leakage audit

1. **No training/test split is claimed.** These are fixed benchmark rollouts. The 100 levels are evaluation units, and each model receives one attempt per assigned level.
2. **No stochastic replication or confidence interval.** A single attempt per level–model cell mixes model capability with rollout variance and provider/network behavior.
3. **Unequal coverage.** Only four models receive all 100 levels; most receive only the 20 Basic levels. Cross-model comparison over all tiers is therefore unavailable.
4. **Harness and reasoning are confounded with model.** Codex, Claude Code and Antigravity manage context differently. Qwen is self-hosted; other models use APIs. The paper correctly says scores describe each model under its model–harness–reasoning combination.
5. **One setting changes within a model.** DeepSeek-V4.1-Flash uses medium reasoning on its earliest 15 multi-room attempts and server-default high thereafter.
6. **GPT-specific calibration.** The robot-call budget formula was calibrated on 25 successful GPT-6.2 Sol pilot attempts. Every scored model receives the same per-level budget, but benchmark design was tuned using one evaluated model family.
7. **Frozen-level generalisation only.** Procedural generation is available, yet reported scores use one 100-level set and do not measure unseen generated levels or real robots.
8. **Simulation-only physics.** Physical verification means successful controller execution in Isaac Sim, not a hardware trial.
9. **Mutable repository.** The official `main` accumulated 44 commits. Reproduction must pin the full revision; the short hashes shown for individual folders are not a semantic version.

## Local audit files

- `raw/README.md`: official fixed-revision release card.
- `raw/levels_index.json`: 100-level official index.
- `raw/episodes_index.jsonl`: 560-attempt official index.
- `audit_roboescape.py`: independent structural and result audit.
- `derived/audit_summary.json`: counts, tier/model coverage, escape counts, harness mapping and hashes.
- `SHA256SUMS`: local delivery hashes.

## Suggested core wording

> RoboEscape (fixed HF revision `09e972677244e83b437f7c4c903a3b011c831b60`, first released 2026-12-01, 36.5 GB) provides 100 planner- and Isaac-Sim-verified escape-room levels and 560 released attempts from 11 models. The best Basic and multi-room escape rates are 60% and 15/80 (18.75%). Each level–model cell has one rollout; only four models cover all 100 levels, harness/reasoning settings differ by model, DeepSeek changes reasoning setting after 15 multi-room attempts, and the call budget was calibrated on GPT-6.2 Sol pilots. CC BY 4.0 covers levels/episodes, while model outputs also remain subject to provider terms.
