# 2026-12-11 follow-up audit — duplicate bearing-LLM record and TouchAtlas candidate

## A. Duplicate-ID finding: the bearing-LLM paper is already indexed
The paper “Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing” (DOI 10.3390/info17121197; publisher date 2026-11-23) already occurs in the current main-branch papers.csv as both:
- P108, linked to D123
- P247, no dataset ID

These are the same DOI and same work, not two distinct papers. This run therefore does **not** create P257 and does not add another CSV row. The existing duplicate is recorded for later controlled index reconciliation; no historical row or dataset identifier was deleted or overwritten.

### Verified experimental details
- Main LLM backbone Qwen3-8B; additional Qwen3-14B and Granite 3.3 8B Instruct.
- NF4 4-bit quantization, greedy decoding, disabled thinking, one A100 40 GB.
- Five role agents share one LLM; deterministic signal tools, envelope-spectrum peak matching, CNN, verification/escalation rules.
- Frozen benchmark: 360 one-second test cases from 33 bearing identities across Paderborn and XJTU-SY.
- Abstract reports 0.673 location accuracy. In the paper this is the 220-case E1 figure; the 360-case aggregate is lower (0.5694), as the existing P108 row notes.
- Peak matcher and rules-only each 0.664; post-hoc single agent under the same rules 0.655. The paper attributes most diagnostic power to deterministic rules, not multi-agent collaboration.
- 79% of reports contained a statement contradicted by tool outputs; self-reported confidence AUROC 0.53.
- Whole-bearing split; test groups include seen conditions, unseen speed, real damage, and a different rig. Effective sample size is bearings, not 360 windows.
- Paderborn original source: 32 bearing states, CC BY-NC 4.0. XJTU-SY: 15 run-to-failure bearings, NLM rights metadata says CC BY 4.0. The paper uses 33 bearing identities, not the entire combined source inventory.
- Publisher Data Availability Statement links Zenodo archive DOI 10.5281/zenodo.24069799 (v1.3), including code, frozen prompts, manifest, split, run logs and analysis. The archive's own license/checksum was not independently verified here.

## B. New robot-learning candidate: TouchAtlas / TouchCompass
- Paper: “Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation”
- arXiv: 2612.13532v1, submitted 2026-12-08 17:13 UTC; this is the first public version date.
- Official paper: https://arxiv.org/abs/2612.13532
- Official project page: https://bl9cksheep.github.io/touch-in-the-loop/
- Official dataset card: https://huggingface.co/datasets/bl9cksheep/TouchAtlas
- Paper reports TouchAtlas: 32,081 multimodal trajectories, 105 tasks, 26 contact behaviors, preserving success, recovery, partial-success and failure outcomes.
- TouchCompass uses a multimodal mixture-of-transformers world-action model jointly predicting future vision, touch and action, a fast live-touch action correction module (CRAC), and a streaming interaction-state module (SIM).
- Official project page reports eight real-world tasks: TouchCompass average task score 73.75 vs strongest listed baseline N0-TWAM 50.75; with TouchAtlas pretraining 79.75. The tasks include gear assembly, cucumber peeling, vase wiping, fruit grasping, USB insertion, brush writing, bottle uprighting and snap-fit assembly.
- Additional reported evaluation includes contact/visual perturbations, unseen objects and position generalization; tactile prediction MAE improves from 0.03433 without SIM to 0.02602 for the full model.

### Release and licensing gate
The Hugging Face dataset card explicitly says the HF repository currently contains only a download pointer; the full release is on ModelScope. Access to the HF pointer requires sign-in and manual approval; actual data are ZIP archives of up to 50 independent episode-level Zarr stores, indexed by published_manifest.json. The card does not expose a clear dataset license in the retrieved public view. Consequently:
- The paper and real-robot AI experiments are verified.
- A gated route to the raw dataset is documented, but public anonymous download and a clear redistribution license are not verified.
- No formal D ID is created and no data are mirrored.
- Before inclusion in the formal open-data list, verify ModelScope release manifest, actual published episode count, exact revision, per-source provenance and license/terms. The paper's 32,081 trajectory count must not be assumed to equal the number already present in the first public data release.

## C. Manufacturing knowledge graph candidate rejected
Manufacturing Process Knowledge Graph-v1.0 (DOI 10.17632/dfpv963n4w.1, published 2026-10-25) is downloadable JSON, 608 entities, 16 relation types, 1,614 triples, CC BY 4.0. However, the dataset page describes intended downstream uses and does not provide an actual AI experiment/model benchmark with reported evaluation. It therefore does not meet the user's main-list criterion and is not assigned an ID.

## Decision
No new paper or dataset ID, no papers.csv change. This audit records the duplicate finding and the TouchAtlas candidate's actual experimental evidence and unresolved release/license gate. No binary data was downloaded, extracted, cleaned or hashed in this run.
