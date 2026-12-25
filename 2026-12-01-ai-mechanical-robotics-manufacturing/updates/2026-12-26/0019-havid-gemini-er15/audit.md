# Candidate audit — Gemini Robotics-ER 1.5 on HA-ViD industrial manual assembly

**Audit date:** 2026-12-26 (Asia/Shanghai)  
**Status:** candidate-only; no new P/D identifier assigned; no core-index edit.

## Research record

Nicolò Sabetta, Silvia Colabianchi, Francesco Costantino, Samuel Kernan Freire, Evangelos Niforatos, “Evaluating Vision–Language Models Capabilities for Object, Tool, and Action Recognition in Industrial Manual Assembly Process: The Case of Gemini Robotics-ER 1.5,” *IEEE Access* 14 (2026), 166819–166848. DOI: [10.1109/ACCESS.2026.3747249](https://doi.org/10.1109/ACCESS.2026.3747249).

The publisher PDF states received 2026-10-15, accepted 2026-10-21, publication date 2026-10-26, current version 2026-11-03. This is a new paper using an older dataset, not a new HA-ViD data release.

## Actual AI experiment

- Model: Gemini Robotics-ER 1.5, API identifier `gemini-robotics-er-1.5-preview`; zero-shot, temperature 0, no task-specific fine-tuning or in-context examples. API calls were made in January 2026.
- Dataset slice: four assembly procedures, each performed by a different operator; three synchronized camera views per procedure. 12 viewpoint-specific videos, 6,082 temporal frames, 18,246 frame-view inputs per frame-level phase.
- Closed-set labels: 10 action types, 3 tool categories, 15 object types.
- Phase 1: separate prompts for action/tool/object. Phase 2: one unified prompt for all three. Same frame set used in both phases.
- Global weighted F1 (separate → unified): action 14.98% → 16.57%; tool 57.78% → 77.24%; object 13.91% → 18.51%.
- Global macro-F1: action 10.50% → 11.26%; tool 24.63% → 34.39%; object 9.47% → 8.79%.
- Phase 3: 12 videos × three prompts (correct procedure, deliberately incorrect procedure, free description) = 36 video responses. Correct-reference prompt represented at least partially a mean 68.0% of annotated phases; all 12 incorrect procedures were rejected, but individual discrepancies were not all identified.

The prompt comparison used paired moving-block bootstrap (10,000 replicates; block lengths selected from autocorrelation decay). The authors explicitly state that the only independent units are four procedure–operator pairs; operator and procedure effects cannot be separated. The video-level results therefore have a very small independent-unit count and are exploratory.

## Original dataset and access

HA-ViD: Hao Zheng, Regina Lee, Yuqian Lu, “HA-ViD: A Human Assembly Video Dataset for Comprehensive Assembly Knowledge Understanding,” arXiv:2307.05721 (first submitted 2023-07-09); NeurIPS 2023 Datasets and Benchmarks Track, DOI 10.52202/075280-2930.

Official project page: https://iai-hrc.github.io/ha-vid  
Official dataset description and download instructions: https://github.com/iai-hrc/ha-vid

Original corpus: 3,222 multi-view/multimodal videos, 86.9 hours, >1.5 million frames; 96K temporal labels and ~2M spatial labels. Three Azure Kinect RGB-D views (left, front, top); 30 participants; Generic Assembly Box with 35 standard/non-standard parts. Temporal annotations manually cover 609 videos; spatial labels cover >144K frames. The repository says raw RGB/depth/skeleton data and annotations are distributed via Dropbox after an access request; this is not an anonymous direct-download archive.

Dataset licence: CC BY-NC 4.0 (official HA-ViD project page and supplementary datasheet). Non-commercial only; no redistribution of any video or derived representative subset in this audit.

## Reproducibility and leakage assessment

- The paper uses only four of the available procedures and a single API model; it is not a broad multi-model benchmark.
- The 18,246 frame-view inputs are correlated observations, not 18,246 independent experimental units. The authors use block bootstrap for the prompt comparison and acknowledge only four independent procedure–operator units.
- Phase 1/2 process frames independently, but temporal dependence remains because frames come from the same four videos. A generalization claim requires procedure/operator-level holdout, not frame-random splitting.
- The authors compare to supervised baselines from the original HA-ViD paper only qualitatively because training regime, protocol and evaluated data differ.
- Unified prompting materially helps tool recognition but not robust object recognition; small and visually similar components remain difficult.
- Correct-procedure coverage is not equivalent to autonomous compliance verification. Rejection of a deliberately altered procedure does not show that every discrepancy was localized.
- API model identifier and date are given, but the API model is a preview service; exact reproducibility may be affected by provider-side model changes. Prompt templates are in supplementary material.

## Decision

Retain as a **new AI application paper / candidate audit**, not as a new dataset version. It has a verifiable real AI experiment and accessible official dataset access route, but HA-ViD is an older, non-commercial dataset requiring an access request. No raw files were downloaded, extracted, cleaned, redistributed or hashed. No formal P/D identifier is assigned because this is an application paper over an already-existing dataset, and the corpus itself has no new release in this paper.
