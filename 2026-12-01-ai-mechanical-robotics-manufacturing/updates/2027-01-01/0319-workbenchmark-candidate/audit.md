# WorkBenchMark — candidate audit (2027-01-01 03:19 Asia/Shanghai)

## Decision
Candidate-only; do not assign a P/D identifier or add to the formal AI dataset index yet. The public task-specification repository and an actual AI/robotics evaluation are verifiable, but the benchmark page still says the dataset licence is only planned ("CC BY 4.0") and code licence is planned ("MIT"). It also labels the simulation-environment link as TBD. Resolve those points against an immutable release/Zenodo record before formal admission.

## Research identity and dates
- Title: *WorkBenchMark: A LEGO-Based Assembly Benchmark with an Assembly-by-Disassembly Baseline for the Smart Manufacturing League*
- Authors: Wenbo Ma, Daniel Swoboda, Matteo Tschesche, Till Hofmann (RWTH Aachen / FH Aachen).
- arXiv: 2606.19358.
- First public submission: 2026-06-02 (arXiv page).
- Conference context: RoboCup Symposium 2026, Incheon; paper page cites *RoboCup 2026: Robot World Cup XXIX*.
- DOI: no publisher DOI independently verified in this pass; do not infer one from the proceedings citation.

## Dataset / benchmark
- 400 procedurally specified LEGO Duplo assembly tasks, four complexity tiers (100 each).
- 40 tasks reserved for physical-robot experiments (10 per tier); current real-robot leaderboard reports tiers 1–3 only, with tier 4 marked future.
- Task specs are YAML: target brick identity/type/colour, 3D position (metres), Euler rotation (degrees). Public repository separates solver-visible `benchmark_tasks/` from evaluator-only `ground_truth/`; the latter contains initial brick layouts and must not be supplied to solver code.
- Two brick geometries and four colours are used throughout; complexity is primarily structural/planning complexity rather than broad parts diversity.
- Simulation description: MuJoCo + LIBERO conventions, Franka Panda, parallel gripper, fixed external and wrist RGB-D cameras, LEGO-compatible plates and contact model.
- Public task-spec source: https://github.com/WorkBenchMark/dataset
- Project / leaderboard: https://workbenchmark.github.io/
- Dataset page links a Zenodo DOI, but the link target / immutable record and asset inventory need independent confirmation before recording a DOI.

## Actual AI / robotics experiments
- Proposed system: Assembly-by-Disassembly (ABD) with voxel feasibility, grasp-reachability and press-stability checks; open-vocabulary perception uses GroundingDINO + SAM + FoundationPose; execution uses an eight-state machine and MoveIt 2.
- Simulation, 100 tasks per tier: structured pipeline success rates T1–T4 = 94%, 87%, 67%, 62%; macro average 77.5%.
- Fine-tuned VLA comparator (π₀.₅ fine-tuned on ABD demonstrations): 82%, 63%, 23%, 2%; overall 42.5%.
- Zero-shot comparator (Gemini 2.5 Flash → π₀.₅): 70%, 59%, 19%, 5%; overall 38.25%.
- Physical robot: 10 trials per tier; reported 90%, 90%, 70% for tiers 1–3 (overall 83.33% across those three tiers); tier 4 not yet physically validated.
- Metrics include task success, connection-level execution accuracy, planning time, wall time/manipulation time and stability violation. Timing is hardware/implementation dependent.

## Split / leakage / validity cautions
- The 400 tasks are organized by complexity tier, not a conventional train/validation/test split. The paper's evaluation runs all 100 tasks in each tier; do not describe this as a held-out generalization split unless a separate split protocol is documented.
- The solver must not read `ground_truth/` initial-block positions; those are evaluator-only. Using them would leak scene perception ground truth.
- Physical track is small (10 trials per tier); tier 4 has no physical validation in the current leaderboard.
- Same two brick types and four colours constrain object-domain diversity.
- Baseline is a modular planning/perception/control pipeline, not a learned end-to-end foundation policy. Its advantage over VLA baselines is meaningful for task-and-motion planning but should not be framed as a pure model-capacity comparison.
- The project page's stated benchmark environment and baseline code are not yet fully reproducible from the public instructions: simulation link is marked TBD.

## Licensing and access
- Task-specification repository is public.
- Project page currently says dataset/assets licence "planned CC BY 4.0" and code licence "planned MIT"; this is not a confirmed grant. Treat reuse/re-distribution as unresolved.
- No raw assets were copied into this repository. No checksum is claimed.
- Formal main-list admission is blocked pending confirmed licence, immutable dataset/asset version, resolvable Zenodo record, and accessible simulation/baseline release.

## Scope
Relevant to AI × robotics, AI × mechatronics and AI × smart manufacturing (robotic assembly, task-and-motion planning, open-vocabulary perception, physical feasibility). This is a candidate audit, not a formal dataset entry.
