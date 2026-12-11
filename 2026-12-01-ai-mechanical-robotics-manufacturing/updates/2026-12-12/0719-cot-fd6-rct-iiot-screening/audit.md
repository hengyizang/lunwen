# 2026-12-12 07:19 — CoT-FD6 / RCT / IIoT screening

## Decision

- Added **P259**: CoT-FD6, a 2026-09-17 Springer article discovered in the current publisher-first search. No new dataset ID was created because the experimental inputs are (a) a study-generated synthetic motor-fault dataset whose archived package licence/file inventory could not be independently confirmed in this run, and (b) NASA C-MAPSS FD001, an existing public benchmark rather than a newly released dataset.
- RCT remains **not eligible for main dataset registration** despite the author page saying CC BY 4.0: the linked Figshare record explicitly says “This item is shared privately” (9.23 GB). The paper itself is a real benchmark study, but raw data is not publicly downloadable at the linked endpoint at audit time.
- Open Industrial IoT Datasets for Smart Manufacturing Systems (arXiv:2612.16578, submitted 2026-12-10) is a relevant six-dataset plant-level IIoT resource, but its abstract describes dataset validation and causal-pattern analysis, not a verifiable trained AI model benchmark. Keep as a candidate, not a main-list entry.
- GD-HDD harmonic-drive data remains a strong mechatronics candidate: IEEE early access 2026-06-25, 12 operating conditions, 7 common faults + 3 dual compound + 1 triple compound, synchronized vibration/servo/metrology. This pass did not independently verify a reproducible AI benchmark result, exact downloadable archive/size, and licence together; no new ID.
- DaP arXiv:2612.14378 was submitted 2026-12-09 and reports 80% real-robot success vs 18% coding agent without contact snippets and 0% same-data fine-tuned VLA, but it reuses SharpaDex already indexed (P246/D460); no duplicate registration.

## P259 evidence and protocol audit

Publisher: https://link.springer.com/article/10.1007/s00170-026-19043-z  
DOI: 10.1007/s00170-026-19043-z  
First online: 2026-09-17 (not inferred from issue date).  
Authors: Kahiomba Sonia Kiangala; Zenghui Wang.

Actual AI experiment:
- CoT-FD6: fixed OpenAI model snapshot gpt-4.1-mini-2025-04-14, temperature 0.70, top-p 1.0, max output 600 tokens; five independent structured traces per instance, modal aggregation.
- Training-only cosine analogue retrieval k=3; independent prototype verifier; disagreement triggers human review.
- Baselines: Logistic Regression, SVM-RBF, Random Forest, retrieval-only, prototype verifier.
- Synthetic task: 250 complete simulation runs (50 per each of five fault classes), 600 samples/run, 1,000 overlapping diagnostic windows; complete simulation-run-level 75/25 split before any windows are separated.
- NASA C-MAPSS FD001: 100 engine-unit run-to-failure trajectories, three operating variables and 21 sensor channels; 1,617 windows (1,306 healthy, 311 degraded), 50-cycle window / 10-cycle stride; group-wise engine-unit 75/25 split. Full test set 393 windows (316 healthy, 77 degraded); LLM comparisons use fixed stratified 100-window subsets and five independent repeated API runs.
- Main results: NASA LR/SVM/RF full-test accuracy 0.920/0.920/0.930; raw LLM 0.618±0.018 on common 100-window subset; retrieval-only 0.860; verifier 0.910; selective accepted-subset accuracy 0.900±0.008 at 0.660±0.020 coverage. Synthetic raw LLM accuracy and macro-F1 0.998±0.004, but this is a researcher-designed separable sandbox.
- No temporal-window leakage across synthetic runs or NASA engines; feature selection/scaling/retrieval/prototypes use training only. Important caveat: RUL used retrospectively to create labels (RUL≤30 degraded), not as model input.
- Reproducibility: Python 3.12, Colab, fixed LLM snapshot, prompts in appendix, five repeats, API call logs, notebooks and synthetic data-generation procedure stated public.
- Data access: paper says code/notebooks/synthetic generation/results are in https://github.com/sokikahio-max/CoT-FD6 and archived at https://doi.org/10.5281/zenodo.22061950; NASA FD001 is public at NASA Prognostics Data Repository. The Zenodo licence and downloadable file inventory were not independently confirmed during this pass; do not redistribute its files or assert a licence.
- Interpretation: framework is a diagnostic explanation/governance layer, not a superior classifier. No physical industrial equipment, prospective fault onset, maintenance engineer study, or safety validation.

## Non-admissions

1. RCT: 29,279 tactile frames, 122 materials, 7 categories, 1,832 contact sequences, 3 DIGIT sensors; author benchmark shows frame-random Recall@1 80.0%, sequence-overlap removed 62.3%, material+sequence holdout 20.4%; held-out material K=20 mean 25.1±6.1% over three draws. Critical finding: public TVL/HCT split has all 279/279 test contact sequences represented in training; raw-pixel NN recovers 98.3%. Official split files and code are advertised; CC BY 4.0 stated. But Figshare link https://figshare.com/s/a5ed417ba6602ccad0f6 says “This item is shared privately” (9.23 GB), so raw data access is blocked despite the author landing page's “Download” wording.
2. Open Industrial IoT Datasets for Smart Manufacturing Systems, arXiv:2612.16578 submitted 2026-12-10: six open plant-level IIoT datasets with time-aligned message generation, positions, states and production activities across 24h cycles, plus digital model and logging extensions. No actual AI model/baseline/metric verified in the paper abstract; not a main-list item yet.
3. GD-HDD: IEEE DOI 10.1109/TMECH.2026.3699839, early access 2026-06-25; 12 operating conditions, 7 common + 3 dual compound + 1 triple compound faults. Need verify full AI experiment, actual download, file size, and licence together before admission.
4. DaP: arXiv:2612.14378 v1 submitted 2026-12-09; 80% vs 18% vs 0% real-robot success across stated tasks, 50 autonomous runs used to create VLA demonstrations, then 9/10 success. Uses SharpaDex v1.0 already P246/D460; no duplicate dataset record.

## Tooling / execution honesty

No dedicated Exa endpoint was exposed in this run. Research used web search, arXiv, publisher full text, author pages and the official Figshare endpoint. No independent subagents were actually launched. No raw data archive was downloaded, extracted, cleaned or checksummed in this pass; no SHA-256 is claimed.
