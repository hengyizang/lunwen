# Robotics benchmark refresh — 2026-12-28 17:19 Asia/Shanghai

## Decision summary
- AgentDexBench: new candidate-only audit. It has a concrete AI experiment and detailed simulation protocol, but no downloadable source/data archive, immutable release, or dataset-specific redistribution licence was verified. No P/D ID and no mirroring.
- CurrentDojo: substantive official project-page update since the earlier candidate audit in PR #397. This dated addendum preserves the prior candidate status.
- HumanoidDojo: duplicate found in existing PRs #206, #235, #291 and #334; no new record.

## A. AgentDexBench
Official research page: https://collinear.ai/blog/agentdexbench
Authors: Ali Lasemi, Rob Hendry, Guga Gogia. Page date: 2026-12-03. No DOI or peer-reviewed paper identifier verified; treat as a benchmark release page, not a journal paper.

### Experiment
- 25 kitchen tasks in MolmoSpaces' MuJoCo version of iTHOR FloorPlan18, MuJoCo 4.0.1.
- 123 loose objects, 428 bodies, 4,841 geometries; rigid-body scene.
- Robot has one 5-joint arm, 20-actuator Shadow Dexterous Hand, sliding/turning base and two-axis neck: 30 position targets.
- Agent observes two 1280×960 head-camera images; no depth or joint-angle feedback. It sets every joint target; classical position servos generate torque.
- Four agents: GPT-6.2 Astra in Codex, Claude Fable 5.2 in Claude Code, Mistral Large 4, Tencent Hy4.
- GPT-6.2 Astra: 14/100 passes; Claude Fable 5.2: 8/100; Mistral Large 4: 0/250; Tencent Hy4: 0/250.
- Authors explicitly say Astra/Fable confidence intervals overlap (about 9–22% and 4–15%); 14% vs 8% is not a conclusive difference.
- One run is one attempt, up to one simulated hour. Score equally averages pass rates across 25 tasks.
- Hidden verifier checks scene damage every 10 ms. Any non-target item falling >3 cm, landing on floor, tilting >45°, becoming displaced, or tomato squeeze above 6 N fails the run. Placement also requires rest, release and upright tolerance; door/drawer must be closed and hand released.
- 21/25 tasks have passing reference solutions, but these are operator/script solutions, not learned-policy demonstrations.

### Reproducibility and validity
- The authors report same-machine bitwise replay, but 4 of 13 reference solutions failed on at least one other CPU class (one case had conflicting records). Contact-rich simulator results are therefore hardware-class sensitive.
- Convex-hull collision decomposition approximates geometry; authors note friction creep and a mug slipping after 7.5 s despite a six-finger hold.
- Liquids, cloth and deformable food are excluded. No real-robot transfer experiment yet; it is listed as future work.
- No train/test split applies to the four-agent benchmark runs. Do not interpret the 21 passing reference solutions as a training split.

### Access and licence
The official page provides task details, counts, verifier rules and videos, but this audit did not verify a downloadable official source/data package, immutable version, SHA-256 manifest, or dataset-specific redistribution licence. Do not infer rights from the underlying MolmoSpaces/iTHOR assets. No data downloaded, checksums computed or files mirrored.

## B. CurrentDojo dated update (existing candidate; PR #397)
Official project page now reports a December 21, 2026 model update, in addition to the December 12 paper/model release.
- GPT-6.3 Astra: fixed-base bimanual 57.5% task success; mobile bimanual 75%; dexterous hands 86.7%; G1 humanoid 66.7%.
- GPT-6.3 Astra overall: mean progress 85.3/100 and full success 67.8% across 18 equally weighted tasks.
- Claude Opus 5.6 on dexterous hands: mean progress 86.7/100; full success 80%.
- Project page summary: 18 real-world tasks, 30 atomic skills, 6 capabilities, 9 models overall and >1,000 scored physical trials.
These newer project-page model snapshots/results are not results in arXiv v1. Keep them separate from the original GPT-6.2 Astra / Claude Fable 5.2 / Gemini 4 Neon comparisons. The arXiv v1 metadata says first submitted 2026-12-12 while the PDF title page says Dec 7; preserve this discrepancy. No trial-log archive, immutable data version or data-specific redistribution licence was verified, so candidate-only status remains.
Existing audit: https://github.com/hengyizang/lunwen/pull/397

## C. HumanoidDojo duplicate check
- arXiv:2612.11989, first submitted 2026-12-07.
- Official dataset v1.0: 2,800 demonstrations, 56 tasks, 164 stages, 6 environments; HF reports 6.33M parquet rows; Apache-2.0.
- Scene assets are a separate HF resource (5.02 GB; apache-2.0-with-third-party-assets).
- Existing PRs #206, #235, #291, #334 already cover it; no new record.
- Paper fine-tunes separate policy instances on demonstrations from all tasks for 40,000 steps and evaluates 20 episodes/task. No held-out-task generalization split is reported. Tac reuses tasks/trajectories from Main and Dex, so suites are not disjoint. Real tasks have no one-to-one simulation counterparts.

## Repository handling
Candidate/update audit only. No P/D IDs, no core-index change, no data redistribution, no checksum claim. GitHub used only for duplicate checks and delivery, not scientific fact sourcing.
