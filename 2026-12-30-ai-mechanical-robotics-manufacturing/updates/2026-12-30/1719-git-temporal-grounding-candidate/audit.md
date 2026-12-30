# Candidate audit — Grounded in Time (GiT)

Audit date: 2026-12-30 (Asia/Shanghai)

## Decision
Candidate only; do not allocate a permanent P/D identifier or add to the core index in this batch. Public data cards and experiments are visible, but the release is split across multiple HF artifacts and the provenance of the complete real/UMI corpus, immutable revision, and cross-source rights need a package-level check.

## Primary research record
- Paper: Yi Wang et al., “Grounded in Time: A Multi-Source Dataset and Benchmark for Temporal Grounding in Robotic Manipulation”
- arXiv: 2610.04255v1, first submitted 2026-10-03 03:25 UTC.
- arXiv DOI: 10.48550/arXiv.2610.04255 (archive DOI, not a journal DOI).
- Scope: history-dependent bimanual manipulation in biolaboratory, household, and industrial settings.
- 18 tasks; 4,680 episodes; 3.34M+ synchronized steps; 30.99+ hours.
- Pipeline counts: real robot 1,260 episodes / 639K+ steps / 5.91+ h; simulation 1,620 / 1,026.3K+ / 9.50+ h; UMI-style human demonstrations 1,800 / 1,681.5K+ / 15.57+ h.
- Hardware/data: dual PiperX manipulators for physical and simulation pipelines; UMI-style handheld grippers; three RGB views at 30 fps. Real and simulated streams include depth; no force/tactile sensing.
- Annotation: 180 subtask categories; Qwen3-VL-32B-assisted segmentation/refinement with human/agent verification.
- Task benchmark: nine tasks, three per domain; counterfactual A/B pairs share the same current starting scene and instruction/final history frame but differ in pre-episode history and required action.

## Actual AI experiments
- Baselines: pi0.5, RDT-1B, HAMLET on nine simulation tasks; pi0.5 also tested on selected real-robot tasks.
- Fine-tuning: source-matched demonstrations; 30,000 optimization steps; AdamW; effective batch 64; peak LR 2.5e-5; one A100 80 GB; BF16; action horizon 50.
- Simulation: 60 trials per model/task. Mean final task SR: RDT-1B 1.48%, pi0.5 2.22%, HAMLET 2.22%. PSR is a separate staged-progress score and must not be reported as final success.
- Real robot: six randomly selected tasks, ten trials per task, pi0.5 only; no explicit pre-episode historical input in the physical evaluation. This is not evidence of history-conditioned real-robot success.
- Leakage/split caution: both train and test include counterfactual pairs; verify pair-group separation and history-source/session grouping before independent re-evaluation. The paper reports split design but a full immutable split manifest was not verified in this audit.

## Public data and terms
- HF LeRobot simulation training artifact: https://huggingface.co/datasets/XGQ12345/GiTBench_sim_train_lerobotv3 — card states 9 tasks × 160 training episodes (1,440 episodes), 914,329 rows, 9.64 GB, Apache-2.0.
- HF HDF5 artifact: https://huggingface.co/datasets/XGQ12345/GiT_hdf5 — card states Apache-2.0; package-level content and complete corpus coverage need verification.
- These are component releases, not proof that all 4,680 episodes are contained in one downloadable artifact. Keep counts and licenses attached to each exact package; do not infer a blanket licence for third-party source recordings or every derived asset.
- No data was downloaded, mirrored, or checksummed in this audit.

## Reproducibility gaps / next checks
1. Resolve the author identity and institutional project page against the HF publisher account and each repository commit.
2. Capture immutable HF commit hashes, full file manifests, LFS/Xet object sizes and per-file hashes.
3. Reconcile the 4,680-episode paper total against all public packages and modality-specific coverage.
4. Verify license text in each package and any restrictions inherited from source human/UMI recordings.
5. Reproduce grouped splits at the episode, counterfactual-pair, participant/session, and acquisition-pipeline levels; avoid placing paired histories or near-identical scenes across train/test.
6. Do not promote the low reported final SRs into a claim of solved history-dependent manipulation; PSR is not task completion.

## Status
Candidate audit only. No permanent identifier, no core-index change, no data redistribution.
