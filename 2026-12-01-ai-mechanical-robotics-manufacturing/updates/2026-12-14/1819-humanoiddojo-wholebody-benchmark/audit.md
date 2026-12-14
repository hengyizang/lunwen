# P281 / D493 — HumanoidDojo whole-body loco-manipulation benchmark

## Bibliographic identity and chronology
- Erxin Guo et al., “HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks.”
- arXiv:2612.11989v1; first submitted 2026-12-07 19:43:31 UTC. DOI: https://doi.org/10.48550/arXiv.2612.11989 (arXiv/DataCite identifier, not a journal DOI).
- The paper is a preprint; no peer-reviewed venue is claimed in this record.
- Dataset is separately identified by the authors as HumanoidDojo v1.0. The current Hugging Face dataset card does not state the first-publication date; do not infer that date from the paper date. Current inspected card snapshot is linked below; HF page reports 27 commits and its displayed verified README commit 3bab9ea, not a semantic dataset revision beyond v1.0.

## Dataset D493 — original demonstration trajectories
- Official source: https://huggingface.co/datasets/HumanoidLab/HumanoidDojo
- Version: v1.0, Apache-2.0 per official dataset card.
- 2,800 expert demonstration trajectories / episodes across 56 tasks and 6 environments; 164 verifiable stages.
- Suite breakdown: Main 40 tasks / 2,000 demos; Dex 4 tasks / 200 demos; Tac 8 tasks / 400 demos; Real 4 tasks / 200 demos.
- HF dataset viewer currently reports 6,327,228 Parquet rows and 22.3 GB total. Rows are per-frame observation/action records, not episodes; do not equate 6.33M rows with trajectories.
- Fields shown include observation.state, action, timestamp, frame_index, episode_index, index and task_index. The paper describes RGB, robot states and SONIC motion tokens; the full card also describes multimodal video/trajectory content.
- No raw files were downloaded, extracted, cleaned, redistributed or locally hashed in this run. The 22.3 GB package is too large to mirror casually; official source is retained.

## Actual AI experiments
- Six learned policy families are evaluated: Fast-WAM, GR00T N1.7, Ψ0, XR-1, π0.5 and Xiaomi-Robotics-1. A GPT-6-Astra tool-using agent is also evaluated on Main.
- Each policy is separately fine-tuned for 40,000 steps on demonstrations from all tasks in its setting (batch 128, except Xiaomi-Robotics-1 batch 64), using SONIC as low-level whole-body controller.
- Main: 40 tasks across apartment, office, retail and industrial scenes; 20 evaluation episodes per task. Xiaomi-Robotics-1 obtains 30.8% mean task success; Fast-WAM 27.0%; π0.5 21.5%; GPT-6-Astra agent 4.8%. Only 893/4,800 total policy-task episodes succeed across the six learned policies.
- Difficulty-stratified average success declines from 28.9% on Basic Loco-Manipulation to 18.4% on Extended and 3.6% on Coupled Loco-Manipulation.
- Dex: four whole-body tasks with the 20-DoF Wuji v1 hand; XR-1 leads with 31.3% average success, while fingertip pinch/placement task S04 yields only one success across all six policies.
- Tac: eight tasks with contact-depth TacMaps generated from MuJoCo contact geometry. Tactile input is not uniformly beneficial: mean success rises 8.1% to 9.6% for Dex3-1 tasks but falls 17.9% to 11.9% for Wuji-hand tasks.
- Real: four physical Unitree G1 tasks with ZED Mini head camera and SONIC whole-body control. Five models evaluated, 20 episodes per task; best average is 20.0% (π0.5, Xiaomi-Robotics-1 and XR-1), Ψ0 10.0%, GR00T N1.7 0%. Real tasks have no one-to-one simulation counterparts, so this is physical task evaluation, not matched sim-to-real transfer.

## Split, leakage and reproducibility assessment
- The HF card exposes one `train` split (6,327,228 rows); it does not expose a separate public test split. The paper’s evaluation protocol is closed-loop policy rollouts (20 episodes per task), distinct from a conventional held-out row split.
- Training uses demonstrations from all tasks in each evaluated setting, then evaluates on the same task suite. This is a seen-task adaptation benchmark, not evidence of zero-shot task generalization. Do not describe its policy scores as unseen-task performance.
- Rows from the same trajectory are temporally adjacent and share episode/task identifiers. Any downstream split must group by complete episode_index/trajectory; random frame-row splitting would leak near-duplicate states/actions. For stronger generalization, hold out task, scene, initial-state slot and/or environment explicitly.
- HumanoidDojo-Tac reuses Dex and Main demonstrations with derived TacMaps; keep the original episode identity attached to every tactile-derived record to prevent cross-suite leakage.
- The paper reports 20 rollouts per task but does not report multiple training seeds or confidence intervals in the inspected main protocol. Treat small score differences cautiously.
- Physical Real task evaluation is manually reset and safety-supervised; the authors state these four real tasks have no one-to-one simulated counterparts.

## Scope and admission
P281 is admitted as a new paper with a linked public, versioned data release D493. D493 is the demonstration dataset only. The separate HumanoidDojo-Scenes asset package is auxiliary and has its own Apache-2.0-with-third-party-assets licensing architecture; third-party asset terms remain in force and are not blanket relicensed. No scenes archive is mirrored here.
