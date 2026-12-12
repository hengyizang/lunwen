# 2026-12-12 08:19 Shanghai — FINEST / CADAgentBench / circular battery dataset audit

## Decision
No new P/D identifiers were added. The three strongest candidates were screened against the required conjunction: actual AI experiment, accessible original data/artifacts, explicit data license, version/date, scale/unit, and reproducibility.

## Candidate A — FINEST (robotic precision insertion)
- Paper: *FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback*, arXiv:2612.04960v1, first posted 2026-12-03.
- Official project page: https://awilekong.github.io/FINEST-Paper/
- Official docs: https://awilekong.github.io/FINEST/
- Paper: https://arxiv.org/abs/2612.04960
- Actual experiments: ACT, Diffusion Policy, π0.5, ViTacFormer, Reactive Diffusion Policy. Ten insertion tasks; 7,500 successful simulation demonstrations, 5,032,287 trajectory steps. Five policies: direct-demo macro success 10.3–15.5%, exploratory-demo 68.1–77.7%; three seeds, 100 demonstrations per task/regime, 100 evaluation rollouts per seed. Real robot Flexiv Rizon 4s: three tasks, 20 trials per task/condition; direct/no-F/T average 16.7%, exploratory+F/T 66.7%.
- Protocol caveat: paper evaluations isolate insertion-only, starting with part already grasped; do not interpret as full grasp-to-assembly benchmark. Clearance sweep is per-task specialist training, not zero-shot clearance transfer.
- Data access: project page explicitly labels Dataset “Coming soon”; 7,500 trajectories are described but a downloadable archive is not currently linked. Code/docs are public, but code availability is not equivalent to raw demonstration corpus access.
- License: no explicit license for demonstration data found on official paper/docs pages during this audit. Do not mirror or redistribute.
- Decision: high-priority watchlist, not formal D entry yet.

## Candidate B — CADAgentBench (AI × mechanical design)
- Paper: *CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*, arXiv:2612.06015v1, first posted 2026-12-03; DOI 10.48550/arXiv.2612.06015.
- Paper: https://arxiv.org/abs/2612.06015
- Project: https://cadagentbench.github.io/
- 601 verified containerized environments; 200 public tasks (100 reconstruction + 100 structural design); 401 private tasks. Eleven frontier LLM agents. Best overall 75.0%. Uses interactive CAD/3D rendering/in-loop FEM and isolated rule-based final verifier.
- Important anti-leakage feature: reference solids and held-out load cases excluded from agent sandbox; offline verifier. Across 100 public design tasks there are 310 held-out load cases; top feasibility drops from 98.0% visible-only to 70.0% final judge. This is a meaningful hidden-test design.
- Benchmark caveat: results are model-plus-harness configurations, not pure model-only comparisons. The paper itself identifies overfitting to visible in-loop checks.
- Data/license: 200 tasks are stated to be public, but the paper/project pages checked here do not establish a clear license for the benchmark task assets or a verified downloadable task package. The paper's arXiv CC BY status must not be misrepresented as licensing all benchmark assets.
- Decision: high-priority watchlist; no formal P/D entry until task artifact download and its license are verified.

## Candidate C — circular lithium-ion battery production digital-twin dataset (AI × smart manufacturing)
- Data descriptor: https://www.nature.com/articles/s41597-026-08539-8
- DOI: 10.1038/s41597-026-08539-8; online publication 2026-12-11.
- Separate original data record: https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi:10.57745/KD7JAA
- Dataset version 1.0, DOI 10.57745/KD7JAA; data publication 2026-09-10 (earlier than the paper). FlexSim 25.2.0; 10,000 observations, 16 variables; original ZIP 5.4 MB and archival TAB ZIP 5.7 MB; public access; Etalab Open License 2.0.
- Data are 10,000 discrete-event simulation production scenarios; input factors include anode/cathode reuse and waste, cell reject/repair/scrap; outputs include yield, waste, repair/recycling and slurry reuse metrics.
- Critical eligibility issue: this is a Data Descriptor and the checked article describes dataset construction, not a reported trained AI model/benchmark with held-out predictive metrics. Do not infer AI experiments from the word “benchmark” in its title.
- Decision: raw dataset is openly accessible and legally reusable with attribution, but does not meet the user's actual-AI-experiment criterion; do not create D entry in the AI evidence main list.

## Other screening
- GD-HDD harmonic-drive dataset: publisher confirms real-world synchronized vibration, servo and metrology data; 12 operating conditions, 7 common faults, 3 dual compound faults, 1 triple compound fault. Data license shown by the maintainer is CC BY-NC 4.0, but the present review did not verify a paper-level, reproducible AI benchmark result with a fully specified split. Keep candidate; non-commercial restriction noted.
- RoboBuilder: arXiv:2611.41336 first posted 2026-11-30; 295 tasks (280 short + 15 long), real Franka evaluation. It already appears in the existing paper index, so no duplicate.
- Open Industrial IoT Datasets: arXiv:2612.16578 first posted 2026-12-10, DOI 10.1016/j.iot.2026.102189. Six plant-level IIoT datasets and 24h cycles, but no directly verified trained AI benchmark with performance metrics in the checked abstract; not added.

## Operational integrity
- Existing repository CSVs were read only to detect prior identifiers/duplicates and determine whether a core-index change was justified.
- No original dataset bytes were downloaded in this run; no extraction, cleaning, mirroring, or SHA-256 claim is made.
- No independent subagents or dedicated Exa endpoint were available in this run; no claim of parallel-agent execution is made.
- Core papers.csv, datasets.csv and README.md were not modified because no candidate passed every inclusion gate.
