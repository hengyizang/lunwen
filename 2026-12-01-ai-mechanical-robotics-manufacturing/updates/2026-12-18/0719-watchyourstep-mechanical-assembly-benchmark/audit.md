# WatchYourSTEP — mechanical assembly benchmark audit (candidate; not yet admitted)

**Review date:** 2026-12-18 (Asia/Shanghai)  
**Paper:** Maximilian Leutschafft and Angela Dai, *Can LLM Agents Design Real Machines? A Reference-Free Benchmark for Mechanical Assemblies*, arXiv:2612.26367 v1.  
**First public version:** 2026-12-16 11:06:54 UTC (arXiv submission history).  
**DOI:** 10.48550/arXiv.2612.26367.

## Why this matters
WatchYourSTEP tests whether generated mechanical assemblies are not merely geometrically plausible or functional in an idealized CAD model, but also satisfy engineering constraints relevant to real manufacture and assembly. The benchmark has 20 open-ended tasks (hydraulic pump through planetary drive; some assemblies exceed 280 bodies) and a deterministic, reference-free validator with 44 checks in 10 categories. Checks include analytical strength, kinematic sweep, screw theory, blocking/assembly graph, casting rules, contact graph, ISO/DIN requirements, manufacturability and conflicting constraints. The validator is deterministic and does not rely on an LLM judge.

## Verified AI experiment
The paper reports 1,480 runs across four models, two agent harnesses and six prompt/tool conditions. Function-category pass rates were 63–86%, while design-rule category pass rates were only 23–41%. An engineering-rule checklist raised design-rule pass rate from 42% to 73% for Claude Opus and from 32% to 44% for GPT-6 Astra. Increasing reasoning effort or adding geometric tools alone yielded little improvement. This is a strong mechanical-engineering evaluation, not a conventional supervised dataset experiment.

## Data / benchmark access
The author project page links the task package, task prompts/configurations and a public submission interface. The code repository README states that the 20 tasks include task.md, schematic figures and case.json; it also contains the parts catalogue, helper library, harness and prompt variants. The benchmark accepts one STEP assembly per task and validates it server-side. A reproducibility path is described (Python 3.11, uv, OpenCode; Claude Code/Codex harness alternatives).

**Important limitation:** the source repository has no root LICENSE file (GitHub contents lookup returned 404), and the README does not state a license for task files, CAD catalogue assets, helper code or prompts. Public visibility/download is not permission to redistribute. Therefore this is recorded as a candidate only; do not mirror, bundle or redistribute any task assets until the authors clarify licensing. The benchmark's remote validator is also a dependency; exact server-side validator version and full historical evaluation snapshot are not independently archived in this audit.

## Evaluation and leakage / reproducibility cautions
- Task count is 20; runs (1,480) are repeated agent attempts/conditions, not 1,480 independent machines or independent task designs.
- Tasks are open-ended and reference-free; there is no conventional train/test split. Comparisons should use matched task, model, harness and prompt/tool conditions, with repeated seeds/runs where available.
- A task checklist is an intervention in the prompt condition, not a new model architecture. Report it separately from model identity.
- Since evaluation occurs through a hosted validator, archive validator version, timestamp, task revision, harness commit, model identifier/version, prompts and each STEP submission to reproduce future comparisons.
- Passing CAD checks is not physical prototype validation; no claim of actual manufactured machine testing is made here.

## Admission decision
**Not admitted to the numbered main paper/dataset index in this run.** It meets the actual AI experiment and benchmark-access tests, but a verifiable redistribution/reuse license for the benchmark assets is missing. Reconsider after author clarification or a license file/release appears. No P/D identifier assigned; no dataset files downloaded or redistributed; no checksum claimed.
