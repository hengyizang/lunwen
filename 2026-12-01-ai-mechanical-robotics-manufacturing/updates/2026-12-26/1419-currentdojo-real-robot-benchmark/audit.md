# CurrentDojo — candidate audit (2026-12-26)

## Decision
Candidate-only benchmark record. Do not assign a P/D identifier or admit it to the open-data main list in this run: the paper documents substantial physical-robot AI evaluation, but this audit did not verify a downloadable raw benchmark package, immutable dataset version, or dataset-specific redistribution licence.

## Primary identity and dates
- Paper: *Tabletop Benchmarks Hide the Gap: Evaluating Frontier LLMs on Real Humanoids and Dexterous Hands*.
- arXiv: 2612.19531. The arXiv metadata says first submitted 2026-12-12; the PDF title page says December 7, 2026. Preserve this discrepancy; use the arXiv submission date as the archive's first-public date and do not infer an earlier public release from the title-page date.
- DOI: none verified in the inspected arXiv record.
- Official project: https://current-robotics.com/currentdojo/

## Physical evaluation
- 18 tasks, four robot embodiments, eight frontier LLMs, and more than 1,000 scored physical trials (paper abstract).
- Platforms: Unitree G1 whole-body humanoid (31 DoF); Tianji M6S with Wuji dexterous hands (54 DoF); fixed-base YAM bimanual robot (14 DoF); mobile YAM bimanual robot (17 DoF).
- Capabilities: instruction following, active perception, loco-manipulation, terrain traversal, dexterous manipulation, and tool use.
- Shared closed-loop harness returns camera observations, measured state and execution feedback. Scores use completion and milestone-based partial progress; equipment failures are excluded for some embodiments.
- Headline model contrasts in the paper: on tabletop fixed-base tasks Gemini 4 Neon reaches 64.4 mean progress versus GPT-6.2 Astra 56.5; rankings reverse on humanoid (Astra 87.3 vs Neon 36.3) and dexterous hands (Astra 78.3 vs Neon 45.0). These are progress scores, not directly interchangeable binary success rates.

## Data, access, licence
- The project page is linked from the paper, but the page did not expose readable contents during this audit.
- No official raw image/video/state/action archive, immutable release tag, dataset DOI, dataset-specific licence, checksum manifest, or complete task/split bundle was independently verified.
- Paper distribution terms do not establish rights to robot recordings or derived benchmark assets.
- Therefore do not download, mirror, redistribute, or claim a local checksum.

## Reproducibility and validity caveats
- The paper describes robot-specific command interfaces and safety guards; exact robot firmware, calibration, harness commit, full trial logs and complete trial manifests need to be preserved before independent replication.
- Task and trial are the relevant evaluation units; repeated trials on the same robot/task are not independent samples for broad population claims.
- Fresh conversations are used at trial start, but the harness retains recent observations and a running summary within each trial.
- Model ranking is embodiment-dependent; do not generalize tabletop scores to humanoid or high-DoF hand control.
- Partial-progress scoring, excluded equipment failures, provider reasoning settings and variable call budgets are potential comparison confounds.
- This is a real-robot benchmark paper, not a released supervised training dataset.

## Repository handling
- Candidate-only audit. No P/D ID, no core-index edit, no data mirror, no checksum claim.
- Existing research records and prior update batches are untouched.
