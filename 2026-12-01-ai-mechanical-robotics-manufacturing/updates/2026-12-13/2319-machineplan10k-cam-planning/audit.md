# MachinePlan-10K — AI/CAM benchmark audit

Audit date: 2026-12-13 (Asia/Shanghai)
Disposition: **add D478; do not create a paper ID**. This is a dataset plus an author-described hackathon evaluation, not yet a peer-reviewed paper release.

## Dataset identity and provenance
- Title: MachinePlan-10K: A BRep-Based Synthetic Dataset for Machining Process Planning with Tool-Aware Feature Sampling
- DOI: https://doi.org/10.5281/zenodo.21653081
- Zenodo record version: 1.0; published 2026-07-28, modified 2026-08-13. The record was initially embargoed for a hackathon and now exposes the archive.
- Authors/creators: Athul C. Dharmarajan (Purdue), Elena Arvanitis and Gaurav Ameta (Siemens Foundational Technologies).
- Size: one ZIP, 5.2 GB; 10,000 unique validated BRep parts. Associated content includes process plans, in-process workpiece (IPW) geometries, tool information, machining time and tool paths. Scope is planar 2.5-axis CNC milling; dimensions in mm; features are constrained by the NX CAM tool library.
- License: CC BY 4.0 on the Zenodo record. Dataset redistribution is permitted with attribution and license notice. Siemens Designcenter NX and any separately required software are not relicensed by the dataset CC license.
- Access: direct archive link is available from the official Zenodo record.

## AI experiment evidence (separate author report)
An author/team member's public account of the ASME IDETC/CIE 2026 Siemens hackathon reports that five methods were run through a common parser, common 8,000/2,000 train/test split, and organizer scorer, evaluated on held-out parts and an organizer test set from STEP geometry:
1. MixMash: BRep face-instance segmentation + autoregressive transformer with operation/tool pointers.
2. Latent diffusion-based process-plan model with a plan autoencoder, part-conditioned latent and count head.
3. DeepMS reimplementation: set transformer over BRep face tokens, non-autoregressive slot decoder.
4. MP-GFormer reimplementation: design/process graphs, graph attention, temporal encoding and cross-attention transformer decoder.
5. CAMCorrector is a geometry-rule-based non-learning comparator and must not be counted as an AI model.

The account does not publish numeric scores, per-tier metrics, model checkpoints, code, or a frozen split manifest. Therefore this is evidence that actual model experiments were executed on the released dataset, but not enough for independent reproduction of reported rankings. Do not invent an accuracy or claim peer-reviewed validation. The author says the methods and code stacks are intended for release with papers; that future release was not verified in this audit.

## Leakage and reproducibility risks
- The shared 8,000/2,000 split is stated at the part level, which is preferable to splitting faces/operations from the same part across train and test.
- Need verify whether geometrically near-duplicate parts or common feature templates cross the split; the dataset's deterministic NX generation can create correlated geometry families.
- Organizer test set is mentioned but its size and exact overlap with the 2,000 holdout are not specified in the author account.
- Reported work is limited to planar 2.5-axis machining; do not generalize to full 5-axis CAM. A separate 2.5+2/5-axis data-generation contribution is described as future work.
- No numeric benchmark results or confidence intervals were found in the public author report.
- No archive download, extraction, sample cleaning, or local SHA-256 verification was performed in this run. Zenodo page shows MD5 831ccc4bd0ee62759ec383556b8c95da; this is a server-side checksum, not a locally verified SHA-256.

## Source hierarchy
1. Zenodo record (dataset identity, version, file size, license): https://zenodo.org/records/21653081
2. Author/team member's public technical report (methods, shared split and scoring protocol): https://bankh.github.io/portfolio/portfolio-2026-asme-cie-hackathon-ramcam/
3. ASME event context and hackathon track described in the author report; no separate official numerical leaderboard located.

## Indexing decision
- Dataset ID: D478.
- Paper ID: none.
- Domain: AI × intelligent manufacturing / CNC process planning.
- Status: accessible licensed dataset with documented but incompletely published AI experiment evidence.
- Do not claim independent reproduction until the archive, split manifest, scorer, and method implementations are released and tested.
