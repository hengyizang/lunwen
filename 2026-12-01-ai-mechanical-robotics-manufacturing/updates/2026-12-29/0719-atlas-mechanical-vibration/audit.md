# AI × Mechanical Engineering — 2026-12-29 07:19 (Asia/Shanghai)

## Scope and provenance

This batch was selected from publisher, author/maintainer and official dataset release pages. GitHub in the user's repository was consulted only after discovery for duplicate detection and delivery. No existing local or repository files were used as discovery evidence. No Exa-specific search endpoint or independent subagents were available in this run; ordinary web/academic search is not represented as Exa or multi-agent work.

## Candidate A — ATLAS-Mechanical Engineering v1.0.0

**Status: high-priority benchmark candidate; do not assign a permanent P/D identifier in this batch.**

- Official release: v1.0.0 announced 2026-12-21 in the project repository.
- Official benchmark page: https://joinhandshake.com/research/ai/atlas-mechanical-engineering/
- Code / task runner: https://github.com/Handshake-AI-Research/ATLAS-Mechanical-Engineering
- Dataset: https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering
- Data licence: Hugging Face dataset card states CC-BY-4.0. Runner repository code states Apache-2.0; third-party CAD/FEA/CFD tools retain their own licences.
- Dataset package: 10 public expert-written Harbor tasks, one per workflow; task files about 45 MB. Full benchmark contains 50 tasks, 40 currently private. Ten workflows: drawing-to-CAD, redesign, structural FEA, thermal FEA, external CFD, internal CFD, part-to-mold, mold review, DFM redesign, assembly/BOM.
- Experimental evidence: Handshake reports 16 model configurations, each task evaluated in three runs, across 50 tasks. Current leaderboard lists Gemini 4 Neon 60.6%, GPT-6.3 Astra 60.3%, Claude Opus 5.6 Max 59.3% (the live leaderboard is mutable; snapshot checked 2026-12-29). Earlier detailed results include 16 models; simulation/analysis is the hardest stage, no model averages above 52% in that domain. Expert reviewers judged only 6/50 reviewed outputs good enough to send downstream without revision, despite rubric averages.
- Grading: task-specific engineer-written rubric, weighted by criticality; Gandalf verifier uses GPT-5.6 Sol by default. Results are judge-dependent; repository warns scores from another judge are not comparable. Three runs per task; bootstrap CI over tasks.
- Reproducibility: Docker >=16 GiB, Harbor >=0.28, uv, model API and judge API; task data ~45 MB, environment images about 40 GB, long trials up to 12h. Public task runner, task pack and reference solution are available. 10 public tasks are reproducible; published 50-task leaderboard is not fully reproducible by outsiders because 40 tasks are private. Reference solutions are explicitly not for training.
- Split/leakage: this is a task benchmark, not a conventional train/val/test dataset. Public reference solutions and rubrics are oracle material and must not be used for agent training/tuning. The 40 private tasks are the contamination-resistant portion. Reported 50-task scores mix public and private tasks; do not claim the same score can be reproduced on only 10 public tasks.
- DOI: no DOI / peer-reviewed paper identified as of 2026-12-29; official project page says detailed research paper forthcoming. Treat v1.0.0 release date, not a paper publication date.
- Decision: retain as candidate-level benchmark record pending paper/technical report, immutable dataset snapshot and a clean reproducible evaluation on the 10 public tasks. The data licence is explicit, but the private/public split makes headline leaderboard results only partially reproducible. No raw task files copied.

## Candidate B — Benchmark Dataset of Vibrational Signals for AI Applications in Mechanical Systems

- Paper: Salazar-Zendeja et al., *Scientific Data* 13, Article 1923 (2026).
- DOI: https://doi.org/10.1038/s41597-026-07435-5
- Publisher page: https://www.nature.com/articles/s41597-026-07435-5
- First online publication: 2026-09-14. Version of record: 2026-12-22. Do not mislabel the version-of-record date as first publication.
- Dataset DOI cited by publisher: https://doi.org/10.5281/zenodo.18151812
- Dataset scale: 7,000 CSV files; 8 configurations C1–C8; 100 recordings per relevant configuration/state folder. Each file is a 5-second recording at 4,000 Hz, 20,000 time samples per axis and up to four synchronized ADXL355 3-axis accelerometers (3–12 columns). The modular rig covers belt, gear, chain and worm/turbine transmission modules; induced fault conditions and healthy conditions are included.
- Actual ML experiments: SVM (RBF, C=1), Random Forest (100 trees), K-Means and GMM using statistical features; CNN autoencoder features also tested. scikit-learn 1.5.2. SVM reported accuracy 13.42%; statistical-feature K-Means/GMM ARI 0.0732/0.0839 and NMI 0.2721/0.3014, roughly 21% accuracy; autoencoder-feature clustering degrades to roughly 9.5% accuracy. This is an important negative baseline: the dataset is not trivially separable by these features/models.
- Validation: supervised models use 5-fold stratified CV; per-axis detrending/standardization parameters are fit on training folds only. However, recordings are individual 5-second samples from multiple sessions, and the paper does not establish a session-/physical-component-held-out split. Stratification at file level can allow same rig, configuration, session or component characteristics across folds. Do not infer cross-machine generalization.
- Code: paper states scikit-learn implementations and no custom processing code; full experiment scripts/seeds are not described as a standalone release.
- Licence: the publisher page is open access, but the dataset-specific Zenodo licence could not be verified because the DOI landing page was inaccessible in this run. Article OA licence must not be assumed to apply to the data files.
- Decision: retain as a high-priority data candidate, not a redistributable dataset entry until Zenodo metadata/license, exact archive manifest and file checksums are verified. No data downloaded, extracted, cleaned, mirrored or checksummed.

## Previously discovered items — duplicate control

- CADAgentBench (arXiv:2612.06015) is already represented in the core index as P263/D475 and is not re-added.
- PySWBench (arXiv:2611.40526) already has candidate audit PR #414; this batch does not duplicate it.
- MechVQA already exists in earlier repository records; no new data version established here.

## Delivery limitations

No raw-data extraction was performed because ATLAS's small task package is explicitly a benchmark task bundle with reference/oracle material (not appropriate to redistribute into the user's research archive without a need), and the vibration dataset's dataset-specific licence could not be verified. No SHA-256 is claimed. The core README was not edited because many open, overlapping PRs and identifier collisions are present; this batch uses a dedicated audit folder only.
