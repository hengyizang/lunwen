# Research audit — 2026-12-11 20:19 Asia/Shanghai

## Scope and evidence rule
This audit is based on publisher, arXiv and Zenodo primary records. Existing GitHub/local project materials were not used to discover or substantiate the research.

## Candidate A — VP100 dry face milling: new AI/decision paper on an older open dataset

**Paper:** Danilo S. Oliveira et al., “Credibility-gated small-data decision support for dry face milling of VP100 mold steel”, *The International Journal of Advanced Manufacturing Technology*, Version of Record published 2026-12-06. DOI: [10.1007/s00170-026-19524-1](https://doi.org/10.1007/s00170-026-19524-1).

**Dataset version:** Zenodo [10.5281/zenodo.23956432](https://doi.org/10.5281/zenodo.23956432), v3, published 2026-11-04; CC BY 4.0; 2.3 MB in this version. The same dataset concept was first deposited 2026-05-20 as v1 (10.5281/zenodo.20316513), 6.6 MB for that version. Do not treat the dataset as newly collected in December: the 2026 paper explicitly states that the underlying MRV, roughness and force observations originated in a companion study. The new contribution is the credibility-gated decision analysis and updated reproducibility workflow.

**Scale / experimental unit:** 96 replicate-level observations; 32 tool–process × factorial-parameter candidates; 4 discrete coating/tool conditions × 8 two-level factorial settings × 3 replicates. Additional confirmatory data: 9 observations (3 candidates × 3 replicates). Tool-life MRV, roughness and force responses have different acquisition stages; do not imply all are simultaneous signals.

**AI/optimization experiments:** local surrogates per tool-process condition and response: GPR Matérn-ARD, RBF-SVR, Random Forest (500 trees), compared with reduced/full OLS and Ridge. Inputs cutting speed, feed per tooth and axial depth; targets MRV, Rq and Fx. Leave-one-factorial-combination-out: for each condition, hold out all 3 replicates of one combination; train on 21 observations from the other 7 combinations. Scaling and fitting performed inside training fold. NSGA-II and MOPSO each run 30 seeds; Sobol map uses 8,192 points. The final recommendation is restricted to observed candidates, not surrogate-generated continuous points.

**Critical qualification:** model selection and performance assessment reuse the same LOGO results, so selected-model scores are comparative estimates, not an independent final test. The paper explicitly says Rq surrogates were not decision-support eligible; Fx support stronger, MRV conditional. Confirmatory 9 observations were kept outside model fitting/ranking and used only as within-domain repeatability checks, not cross-machine external validation. Candidate C3-A/C3-E near tie: top-rank frequencies 0.518 and 0.415; not evidence of statistical superiority.

**Reproducibility:** Zenodo v3 includes README, requirements, scripts.zip, master CSV and confirmatory CSV; scripts can regenerate intermediate models/results. File sizes: scripts 120.2 kB, master CSV 67.2 kB, confirmatory CSV 8.0 kB; complete v3 record 2.3 MB. Zenodo page lists MD5 checksums, but no SHA-256 was computed in this run. No data files were downloaded or mirrored.

**Decision:** high-quality formal-paper candidate; old dataset + new paper must remain separately dated. Do not create a new dataset identity if the older v1/v3 record is already represented. Before main-index registration, resolve the existing dataset ID in the canonical dataset registry and check DOI/record deduplication. Article published 6 Dec; dataset v3 4 Nov; original v1 20 May.

## Candidate B — NS-CAPP: industrial drawing to explainable machining plan

**Paper:** Matheus Herman Bernardim Andrade et al., “A Neuro-Symbolic Computer-Aided Process Planning (NS-CAPP) framework for explainable and self-configurable machining process planning”, published 2026-12-01, DOI [10.1007/s00170-026-19607-z](https://doi.org/10.1007/s00170-026-19607-z).

**Actual AI experiments:** fine-tuned Qwen-VL over 780 real industrial part drawings; 117 test parts. F1 0.89, valid JSON 96.6%; symbolic process-selection accuracy 86.3%; four planners rated 77.8% routes technically acceptable. Fine-tuned Qwen-VL compared with base and proprietary VLMs. Frozen ontology/rules/prompts used for reported evaluation.

**Data and reproducibility:** 780 PDF drawing-derived raster/JSON pairs, but publisher says study data are available from corresponding author on reasonable request. No openly downloadable raw data, fixed public version or independent dataset license verified. Thus this is a strong research lead but **not eligible for the open-data main list**. Generalization restricted to one partner facility and rectangular/cylindrical parts; expert panel of four from the same company, no inter-rater agreement statistics.

## Candidate C — FINEST submillimeter robotic insertion

**Preprint:** arXiv:2612.04960v1, first submitted 2026-12-03. [arXiv](https://arxiv.org/abs/2612.04960); [project/validation](https://awilekong.github.io/FINEST/validation.html).

**Actual experiments:** simulation benchmark with >5,000 demonstrations across 10 task configurations; ACT, Diffusion Policy, π0.5, RDP and ViTacFormer. Demonstrations include direct insertion and force-aware exploratory probing. Clearance levels 2, 1, 0.5, 0.1, 0.05, 0.01 mm. Reported force feedback and exploratory demonstration ablations; direct vs exploratory with F/T success 21.3% vs 63.0% in the paper overview; real robot tests on gear, triangle and Type-C assembly.

**Reproducibility/release caveat:** the project's validation page explicitly separates code/CI checks from publishing datasets, trained weights and performance tables. The paper/project evidence reviewed here does not establish a publicly downloadable frozen dataset release with a dataset license and immutable version. Treat as benchmark/software candidate, not a public raw-data main-list item until that release is verified.

## Candidate D — MT-HOI: motion-tactile hand-object interaction

**Preprint:** arXiv:2612.07365v1, first submitted 2026-12-04. About 100 hours, 43 million frames, 1,800 episodes, 454 tasks, 219 objects; egocentric video, bimanual tactile gloves and optical motion capture, with frame-level human contact labels.

**Important negative result from audit:** no reproducible AI baseline table, metric values, split manifest or public data download/license was verified in the paper/project material. It is a large promising data collection, but presently not a qualifying AI experiment/data release for the main list. Do not mistake proposed downstream tasks for completed model experiments.

## Priority
1. VP100 v3: resolve registry identity and then add paper as a new paper using an older open dataset; this is the only candidate in this audit with verified open data + actual ML experiments + reproducibility package.
2. NS-CAPP: request-access industrial dataset; track for release.
3. FINEST: track code and dataset/weights publication separately.
4. MT-HOI: wait for actual baseline/split/download/license release.

No dataset archives were downloaded, extracted, redistributed or hashed in this run. No SHA-256 is claimed.
