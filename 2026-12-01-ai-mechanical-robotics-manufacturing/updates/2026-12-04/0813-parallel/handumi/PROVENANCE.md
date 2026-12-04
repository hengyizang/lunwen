# HandUMI provenance

- Paper: <https://arxiv.org/abs/2611.22146> (v1, 2026-11-17); author project page: <https://murobotics.ai/research/handumi>.
- Raw and PiPER datasets are fixed at the two revisions listed in `snapshot_summary.json` and licensed CC BY 4.0.
- ACT is Apache-2.0; the pi0.5 checkpoint is under the Gemma license. The four licenses are not collapsed into one.
- The batch retains official cards, schemas, training configs and file inventories; large video/trajectory/weight bodies remain at Hugging Face.
- The 90/10 split is episode-level with seed 42, but the paper says holdouts can share recording sessions. Real evaluation is 20 unassisted trials per model on one towel-folding setup.
