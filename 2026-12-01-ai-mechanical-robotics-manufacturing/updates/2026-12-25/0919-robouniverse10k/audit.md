# RoboUniverse-10K — AI × Robotics benchmark audit

**Batch:** 2026-12-25 09:19 Asia/Shanghai  
**Status:** New research/data candidate; metadata audit only. No environment archive mirrored.

## Primary identity and chronology

- Paper: Jinkun Liu et al., *RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments*.
- arXiv: [2611.31002](https://arxiv.org/abs/2611.31002), first submitted **2026-11-23**. The paper PDF itself is dated November 23, 2026. No journal/conference DOI verified; do not substitute the arXiv identifier for a publisher DOI.
- Dataset: [Einsia/RoboUniverse-10K](https://huggingface.co/datasets/Einsia/RoboUniverse-10K), current HF dataset page reports 10,807 catalog rows and 18.6 GB. The repository tree showed one initial release commit `0775b48`; record that as the observed release snapshot, not as a semantic version.
- Dataset first-publication date is not independently stated on the HF card. Keep it distinct from the paper's 2026-11-23 submission date.
- The HF page reports a single `catalog` split with 10.8k rows. Each row has case ID, robot type, archive path, byte count, and SHA-256.

## Dataset scope and experimental unit

- 10,807 distinct Harbor-compatible Isaac Sim tasks/environments.
- 4,132 single-arm Franka tasks and 6,675 dual-arm AgileX Piper tasks.
- 8 families: Pick & Place 1,375; Assembly 1,801; Deformable 877; Composite 79; Co-Transport 3,460; Co-Assembly 1,409; Co-Deformable 500; Staged Coordination 1,306.
- Official held-out file: `splits/heldout500.csv`, 500 tasks (200 Franka, 300 AgileX); paper divides 10,307 train tasks and 500 held-out evaluation tasks.
- Each archive packages task instruction, scene/runtime, agent client, reference controller and verifier. The harness isolates the evaluated agent from privileged state and grading logic. **Do not expose reference solutions or verifier code to an evaluated agent.**
- The HF page reports total repository size 18.6 GB. This is a task-environment corpus, not a conventional raw sensor dataset with frame count or hours. Do not call 10,807 catalog rows trajectories or robot trials.

## Actual AI experiments

1. **Zero-shot benchmark:** 11 models (7 closed-source and 4 open-source) evaluated on 500 held-out tasks. Each task permits one attempt, no reset, no intermediate score query; task-specific action budget 250–4,000 steps (median 3,000); independent verifier determines success.
   - GPT-6.2 Astra: 85.8%; Claude Opus 5.5: 76.8%; GPT-6 Astra: 54.6%; GPT-6.1 Sol: 49.4%.
   - Open-source baselines: DeepSeek-V4.1-Flash 10.0%, Tencent-HY4 9.2%, GLM-5.3-Flash 2.6%.
   - Results are agent+harness outcomes, not a clean comparison of base model weights alone: GPT-series use native Codex harness; others use Claude Code. Reasoning effort also differs.
2. **Post-training:** authors collected approximately 17,000 multi-turn trajectories / 0.79B tokens using GPT-6 Astra, then full-parameter SFT of Qwen3.6-35B-A3B. On the same held-out benchmark, base model 0.8% -> RoboUniverse-35B-A3B 21.2% overall (single-arm 2.0 -> 40.5%; dual-arm 0.0 -> 8.3%). Training uses AdamW, peak LR 1e-5, global batch 64, max context 256k; about 1,500 equivalent H100 GPU hours.
3. **Real-robot transfer:** paper reports a physical Franka arm completing a whiteboard drawing task not in training. This is a qualitative single-task demonstration, not a broad real-robot success-rate benchmark.

## Leakage, validity and reproducibility audit

- Strong design feature: 500 task-level held-out tasks; execution and verifier are isolated; single attempt and hidden intermediate scores reduce reward leakage.
- The paper describes five-level hierarchical deduplication (embodiment, taxonomy, concrete task, layout, trajectory). Still independently check near-duplicate source demonstrations and asset overlap before claiming strict source-video OOD.
- Dataset archives contain reference controller and verifier. The HF card explicitly warns not to expose them to evaluated agents. Evaluation must mount only the agent-visible task/runtime subset and keep `solution/` and `tests/` privileged.
- Model scores are not directly comparable across harnesses, inference/reasoning settings, and possibly model tool-use defaults. Preserve the paper's agent-harness pairing.
- Single attempt per task means reported percentage is one outcome per held-out task, not repeated stochastic trials or confidence intervals. No multi-seed uncertainty estimate is claimed here.
- 500 held-out tasks are split across two robot configurations; report per-embodiment and per-family results, not only aggregate.
- Underlying source videos originate from multiple upstream datasets (including DROID, BridgeData V2, BC-Z, RT-1, RoboDesk, RoboCOIN, GM100, RoboDojo, ViFailback, MM-30 and RoboMIND2). Their original rights/terms do not become Apache-2.0 merely because the generated environment repository has an Apache-2.0 LICENSE.
- The environment repository's LICENSE is Apache-2.0; `THIRD_PARTY.md` and each upstream asset/source license remain controlling for third-party content. Do not mirror assets or generated derivatives unless each dependency's terms allow it.
- Reproduction requires Isaac Sim and the Harbor-compatible evaluator, robot assets, and exact task split. The public paper/HF page expose the split and per-task archive hashes. Capture exact commit/revision and asset versions in any independent run.

## Access, license and redistribution decision

- Official data page: https://huggingface.co/datasets/Einsia/RoboUniverse-10K
- Current HF page: 18.6 GB; catalog 10,807 rows. Repository tree includes `LICENSE`, `NOTICE`, `THIRD_PARTY.md`, `asset-verification.json`, `catalog.csv`, `splits/`, and task archives.
- Main repository LICENSE is Apache-2.0 for the licensed work; third-party assets retain their separate terms. This is **not** blanket clearance to repackage every underlying robot asset or source-derived item.
- No original environment archive was downloaded, extracted, cleaned, or copied into this repository. No local SHA-256 was generated. HF's catalog contains publisher-supplied per-archive SHA-256 values; these are not represented as locally verified checksums.
- Recommended treatment: link to the official dataset and preserve its split/catalog references; only mirror an individual task after reviewing its dependency/asset manifest and applicable upstream terms.

## Index decision

Candidate qualifies for the robotics benchmark register because it has a fixed task-level held-out split, accessible environment packages, explicit license/third-party notice, and actual AI benchmark/post-training results. Add as a candidate entry, not a conventional real-world raw-motion dataset. No P/D number assigned in this audit to avoid collision with existing concurrent index PRs; core index change is deferred to an ordered merge/rebase pass.
