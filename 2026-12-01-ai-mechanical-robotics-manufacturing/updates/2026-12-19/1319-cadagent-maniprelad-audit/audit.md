# 2026-12-19 — CADAgentBench / ManipRelaD / Industrial FIM eligibility audit

## Scope and decision

This batch records three newly surfaced research resources. None is promoted to the core dataset index in this batch: each fails at least one strict admission condition (complete publicly accessible benchmark/data package, clear data licence, or reproducible release of the claimed data).

## Candidate A — CADAgentBench

- Paper: Jiale Liu et al., *CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*, arXiv:2612.06015v1, submitted 2026-12-03. DOI: https://doi.org/10.48550/arXiv.2612.06015 (arXiv-issued DOI; registration was shown pending on the arXiv record at audit time).
- Official paper: https://arxiv.org/abs/2612.06015
- Official project/code: https://github.com/cadagentbench/cadagentbench
- Official task dataset: https://huggingface.co/datasets/Leoxx/CADAgentBench
- Experiment: 200 public tasks (100 drawing-to-CAD reconstruction, 100 structural design), 11 model+harness agents. Best overall reported success 75.0% (Gemini 4 Argon); GPT-6.1 Sol 73.0%. For Design, held-out load cases reduce the strongest feasibility from visible-check 98.0% to final 70.0%, demonstrating why hidden physical tests matter. Each task uses isolated Docker; design includes CalculiX FEM; final verifier runs in a separate container.
- Dataset provenance/scale: Reconstruction candidates derive from AutoMate (451,967 candidate parts screened; 601 verified pool across both tracks, 200 public tasks). Design tasks derive from published standards/rulebooks. Public benchmark is 200 task units; 401 verified tasks remain private.
- Release status: official repository README currently says the Hugging Face release contains only a 5-task preview (3 reconstruction, 2 design); full set of 200 is to be uploaded once finalized. Therefore the reported 200-task experiment is not yet fully reproducible from the currently available download.
- Licence: official repository states code Apache-2.0, tasks CC BY 4.0, bundled CalculiX solver GPL-2.0. Respect the distinct licences; do not apply code licence to task assets.
- Split/leakage: final judge keeps reference solids and held-out load cases outside the agent sandbox; 401 verified tasks are private. A benchmark canary is embedded and the authors request excluding it from training. The public 200 tasks are the public evaluation surface, not a safe train split.
- Decision: candidate / partial release only. No core D-number assigned until the full 200-task downloadable package and exact task manifest are verified. No dataset files mirrored.

## Candidate B — ManipRelaD

- Paper: Yucen Peng et al., *A Contact-Force-Informed Benchmark for Manipulation Relationship Detection in Cluttered Tabletop Scenes*, arXiv:2612.10335v2. First submitted 2026-12-07; v2 2026-12-08. DOI: https://doi.org/10.48550/arXiv.2612.10335.
- Official paper: https://arxiv.org/abs/2612.10335
- Data described: 3,036 simulated clutter scenes, 142 assets / 140 semantic categories; each scene has 1–30 objects and 10 camera views, total 30,360 RGB-D pairs, segmentation, 6D poses and contact-force-derived manipulation relationship graphs. Generated with NVIDIA Isaac Sim 5.1.0.
- Actual AI experiment: DFormerV2-S + Deformable DETR for RGB-D object detection; PointNet++ object point-cloud encoding; geometry-aware Transformer for directed relationship edges. Reported mAP@0.5 90.00%, OP 21.87%, OR 33.20%, F1 26.37%, SceneAcc 12.52%. Scene-level split approximately 80/10/10; all ten views of each scene stay in one split. Test subset 3,300 images (110 for each object count 1–30).
- Licence/access: paper describes the dataset but the paper record does not expose a verified direct downloadable dataset URL or a dataset-specific redistribution licence. The source object assets come from OmniObject3D and have separate upstream terms.
- Decision: promising benchmark, not admitted to core dataset index pending a verified author/institution download and explicit data licence. Do not infer that the paper's public availability means all 30,360 RGB-D pairs are downloadable.

## Candidate C — Industrial Foundation Model for Action Recognition

- Paper: Yuliya Vybornova et al., *Industrial Foundation Model for Action Recognition in Manufacturing and Maintenance Processes*, Technologies 2026, 14(12), 816. Published 2026-12-03. DOI: https://doi.org/10.3390/technologies14120816
- Publisher full text: https://www.mdpi.com/2227-7080/14/12/816
- Experiment: VideoMAE V2 adaptation; self-supervised pretraining on 3,009 unlabeled industrial videos (30 process types, 329 GB, >1,000,000 seconds / approx. 280 h); supervised post-training on 11 labelled datasets harmonized into 901 action classes; distillation from 1B-parameter FIM-G to FIM-B. Evaluation on eight target datasets. Linear probing: +8.9 percentage points balanced accuracy and +9.9 points macro-F1 over VideoMAE V2-B. Full fine-tuning: +5.2 points balanced accuracy.
- Data status: authors explicitly state datasets are not publicly redistributed due to storage requirements; code and model weights available from corresponding author upon reasonable request. The 3,009-video UIDS is sourced from YouTube and is not released as a curated archive. Third-party video terms also vary.
- Decision: paper-only research record; no public raw-data entry.

## Reproducibility / integrity notes

- Do not conflate task count, scene count, view/image count, and source CAD-part count.
- Do not treat the CADAgentBench 5-task preview as the full 200-task benchmark.
- For ManipRelaD, keep scene-level splits (not random RGB-D view splits) to prevent ten-view leakage.
- For Industrial FIM, distinguish the 3,009-video self-supervised corpus from the 11-source labelled post-training collection and eight downstream test datasets.
- No raw data was downloaded, extracted, cleaned, or redistributed in this batch; consequently no new SHA-256 is claimed.
- No P/D identifiers or core README/datasets.csv changes were made because none of these three candidates met all admission criteria.
