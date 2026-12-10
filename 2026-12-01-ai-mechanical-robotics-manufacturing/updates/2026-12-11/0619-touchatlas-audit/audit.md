# TouchAtlas / Touch in the Loop — eligibility audit
Date checked: 2026-12-11 (Asia/Shanghai)

## Decision
New high-priority candidate, **not admitted to the formal paper/dataset master CSVs in this batch**. The paper has verifiable AI experiments and a first-party dataset endpoint, but the dataset's exact license, immutable release/version, downloadable file inventory and byte-level integrity were not verified. Do not infer a license from the arXiv preprint license or from a Hugging Face listing.

## Paper
Moyang Liu et al., “Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation,” arXiv:2612.13532v1, first submitted 2026-12-08 17:13 UTC. arXiv-issued DOI: 10.48550/arXiv.2612.13532 (registration pending as stated by the arXiv mirror record).
- Paper: https://arxiv.org/abs/2612.13532
- Author project page: https://bl9cksheep.github.io/touch-in-the-loop/ (not retrievable by this web session)
- TouchAtlas HF dataset endpoint discovered from the paper-associated Hugging Face hub metadata: https://huggingface.co/datasets/bl9cksheep/TouchAtlas

## Dataset facts and access boundary
Paper reports TouchAtlas with 32,081 multimodal trajectories, 105 tasks and 26 contact behaviors. It deliberately retains success, recovery, partial-success and failure outcomes. Modalities and exact per-episode schema, total bytes, split manifest, and data version were not independently confirmed in this run.
Hugging Face hub metadata surfaced the dataset repo name and an observed commit identifier `bd0f668a70aaf5b08ff9f553f647404afa366d06`, with a metadata observation timestamp 2026-12-09 08:21:06. This is an observed repository revision, **not an author-declared semantic dataset version or first-release date**. The surfaced hub record did not provide a verifiable license string or file manifest. Dataset endpoint should be treated as a lead, not proof that every raw modality is downloadable without conditions.

## Actual AI experiments reported by the paper
TouchCompass is a hierarchical visuo-tactile world-action model:
- slow WAM jointly predicts future visual observations, tactile signals and actions;
- fast tactile module corrects the action chunk currently executing;
- intermediate Interaction State aggregates live tactile observations and corrections and conditions denoising of the next action chunk.

The paper abstract reports average score 73.75 on real-robot tasks, 23 points above the strongest baseline; TouchAtlas pretraining raises it to 79.75. A secondary detailed paper digest reports eight physical tasks with 20 trials per method/task, baseline N0-TWAM 50.75 and TouchCompass 73.75; only three of eight task-wise differences remain significant after Holm correction. Treat the overall score as a task-score composite, not a binary success rate. The same digest reports gear assembly 85 vs 50 for TouchCompass vs N0-TWAM, and score 80 after TouchAtlas pretraining.
- Primary abstract: https://arxiv.org/abs/2612.13532
- Supplementary result summary (secondary, used only to identify audit questions): https://peasant98.github.io/digest/2612.13532/

## Split / leakage / reproducibility audit
- The paper-associated dataset metadata does not expose a fixed train/validation/test split in the evidence retrieved here.
- 32,081 trajectories are not necessarily independent physical trials, objects or sessions. A reproducible split should group by collection session/episode, task family, object instance and scene; keep recovery/failure trajectories with their source interaction group.
- The paper's real-robot evaluation uses a separate downstream pool and eight tasks; exact split mapping between TouchAtlas pretraining and downstream training/evaluation must be read from the full paper and released configs before reproducing.
- Exact 20 trials per task/method and task scoring protocol require full-paper table/appendix verification; the secondary digest reports partial-credit scoring for cucumber peeling, vase wiping and brush writing.
- No raw subset was downloaded, transformed or redistributed. No SHA-256 was computed. No claim of local reproducibility or successful dataset download is made.

## Decision for this batch
Do not assign P/D identifiers and do not add a formal CSV row until first-party data files, license, file inventory, dataset revision, and split/config artifacts can be checked. Track as a high-priority robotics/tactile candidate.
