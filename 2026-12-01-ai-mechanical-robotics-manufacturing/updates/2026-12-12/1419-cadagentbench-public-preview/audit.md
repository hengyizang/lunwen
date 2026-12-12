# CADAgentBench public-preview release audit — 2026-12-12 14:19 Shanghai

## Inclusion decision
Add P263 (paper/benchmark) and D475 (strictly the currently downloadable 5-task preview, not the full 200-task public benchmark). This resolves the 08:19 screening hold: that earlier pass had not verified an actual licensed task artifact. The official project page links to the official GitHub evaluation harness and Hugging Face dataset card, which now explicitly state licenses and expose five task packages.

## Paper identity and date
- Jiale Liu, Guanguan Ke, Shaokun Zhang, Xinchen Zhang, Huazheng Wang, Qingyun Wu.
- *CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*.
- arXiv:2612.06015v1, submitted 2026-12-03 16:26:33 UTC; v1 verified.
- DOI: 10.48550/arXiv.2612.06015 (arXiv-issued DOI; arXiv record marks registration pending; not a journal DOI).
- Manuscript license CC BY 4.0; distinct from task/code/solver licenses.

## Benchmark and actual AI experiments
- Construction: screened from approximately 450,000 industrial CAD parts, textbooks and engineering standards; 601 verified containerized environments; 200 public tasks (100 reconstruction, 100 structural design) and 401 private tasks.
- 11 LLM-agent configurations; one trial per task in the paper protocol, not repeated-seed estimates.
- Gemini 4 Argon overall 75.0%; GPT-6.1 Sol 73.0%.
- Reconstruction: Gemini 4 Argon solves 89.0%.
- Design feasibility: GPT-6.1 Sol 70.0%; DeepSeek V4.1 Flash 48.0%, despite only 20.0% reconstruction solved.
- Hidden-load safeguard: GPT-6.1 Sol visible-only feasibility 98.0% falls to 70.0% under isolated final judging with unseen 10% overload/directional shifts.
- Dense drawing failure: GPT-6.1 Sol and Claude Opus 5.5 solve only 32.3% and 29.0% of sheets with 50+ dimensions, versus >93% on sparse drawings.
- These are agent+harness results, not model-only rankings. Harnesses differ (Antigravity, Codex, Claude Code, Terminus-2).

## Data release, scope, version and license
- Official dataset card: https://huggingface.co/datasets/Leoxx/CADAgentBench
- Official project: https://cadagentbench.github.io/
- Official evaluation code: https://github.com/cadagentbench/cadagentbench
- HF currently exposes one train split with 5 rows/tasks: 3 reconstruction and 2 design. Total reported file size 11.6 MB. This is a preview subset from the paper's 200 public tasks; official code README says the full set will be uploaded once finalized. Do not represent 5 rows as the complete benchmark.
- HF card displays CC BY 4.0 for tasks. Official code repository states evaluation code Apache-2.0; bundled CalculiX solver GPL-2.0.
- Dataset first-publication date and immutable HF commit/revision were not exposed by the accessible card; recorded as unverified. The paper date is not substituted for dataset release date.
- Task packages include task TOML/instructions, CAD workspace/drawings or STEP geometry, in-loop checker, offline verifier and reference solution. Requires Linux x86-64, Docker, Python >=3.12, git-lfs; recommended 32 GB RAM for FEM tasks. Base images about 10 GB. Reconstruction timeout 60 min; design 120 min.

## Split, leakage and verifier integrity
- Preview HF split is labelled train, not an official held-out test. It must not be used to report a new test score.
- Paper benchmark: 200 public tasks plus 401 private tasks. Agent sandbox excludes reference solids and held-out load perturbations; final offline verifier runs separately. Paper documents 459 adversarial geometry counterexamples that fail the verifier.
- Each task embeds a canary GUID; official dataset card says evaluation tasks must not be used for model training. Evaluation only.
- Preserve task IDs as indivisible units. Do not split a task's drawing, STEP files, solver inputs, reference geometry or verifier across train/test.
- Reconstruction solved threshold: Mass and Visual scores both >=0.95 and solid not mirrored. Design feasible requires all visible and held-out constraints; reward is reference mass / submitted mass when feasible, else zero.

## Extraction and integrity
- The preview is small (11.6 MB) and CC BY 4.0, suitable for a local attributed research mirror. Runtime retrieval was attempted but blocked by DNS resolution failure. No bytes downloaded, extracted or cleaned; no local SHA-256 computed. No dataset files are mirrored in this commit.
- A future download must record exact HF commit SHA, file manifest, byte count and per-file SHA-256 before extraction.

## Parallel work and tool limitations
- No independent subagents or dedicated Exa endpoint were available; no parallel-agent execution is claimed. Evidence is from arXiv full text, official project site, official HF dataset card and official GitHub README.
- Existing repository records were consulted only for deduplication/index integrity, not as research evidence.
