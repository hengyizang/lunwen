# FORGE manufacturing QA benchmark — candidate audit

Audit date: 2026-12-24 (Asia/Shanghai)
Status: candidate-only; no P/D identifier assigned; no core-index edit.

## Research identity and dates

- Title: “FORGE: Fine-grained multimodal evaluation for manufacturing quality assurance”.
- Authors: Xiangru Jian et al. (16 authors; ACL Anthology is the bibliographic authority).
- First public preprint: arXiv:2604.07413, v1 submitted 2026-04-08. This is the first-public date, not the conference publication date.
- Peer-reviewed publication: Findings of ACL: EMNLP 2026, pages 18762–18839; Anthology ID 2026.findings-emnlp.888; DOI 10.18653/2026.findings-emnlp.888. ACL Anthology records October 2026.
- Publisher record: https://aclanthology.org/2026.findings-emnlp.888/
- Preprint: https://arxiv.org/abs/2604.07413
- Project / results: https://ai4manufacturing.github.io/forge-web/

## Actual AI experiments

The benchmark evaluates 18 closed- and open-source MLLMs across three discrete-manufacturing quality-assurance tasks and zero-shot, reference-conditioned, and in-context demonstration settings:

1. Workpiece verification: fine-grained part/model-number matching (image and three-view).
2. Structural surface inspection: normal/defect and defect type classification (crack, cut, deformation, dent).
3. Assembly verification: extra, mismatched, or missing component identification.

The project page reports 3,320 core evaluation cases, 14 workpiece categories and 90 model numbers. Counts by task/modality: WorkVeri 451 image + 496 three-view; SurfInsp 830 three-view; AssyVeri 857 image + 309 three-view + 377 missing-part cases. Do not add the separate grounding ablation cases to the 3,320 core-task count without confirming the counting convention.

Representative results from the author project page:
- WorkVeri image, GPT-5 with in-context demonstrations: 85.2% accuracy.
- WorkVeri three-view, Gemini-3-Flash with in-context demonstrations: 67.3%.
- SurfInsp, best listed result: Gemini-3-Flash with in-context demonstrations, 47.1%.
- AssyVeri image, Gemini-3-Flash with reference-conditioned prompting: 70.4%.
- Spatial grounding ablations report 86–98% on selected frontier-model settings, while the authors identify domain-specific knowledge rather than basic visual grounding as the primary bottleneck.

The paper additionally fine-tunes Qwen2.5-VL-3B-Instruct:
- WorkVeri three-view: train on CHS scenario, evaluate on held-out NUTS scenario; zero-shot accuracy 28.2%, after SFT 53.8% (+25.6 percentage points, +90.8% relative).
- AssyVeri image: train on MES and PES scenarios, evaluate on held-out CNC scenario; 24.0% to 30.5% (+6.5 points, +27.1% relative).
These are scenario/category-level OOD tests, not evidence of generalization to a new factory or production line.

## Dataset access, scope, licence

- Official HF dataset: https://huggingface.co/datasets/AI4Manufacturing/forge
- HF repository snapshot page reports approximately 11.5 GB and files for the task and grounding configurations. It is publicly browseable/downloadable; no access gate was shown in the inspected snapshot.
- HF front-matter metadata labels the dataset MIT. However, the current HF README is only a placeholder and does not supply a complete dataset card, explicit asset-by-asset provenance, or a clear independent rights statement for every underlying physical part image / point-cloud asset. Treat MIT as the repository metadata declaration, not as a completed rights audit.
- Code: https://github.com/AI4Manufacturing/FORGE
- No immutable semantic dataset release tag or DOI was established in this audit. The HF tree page inspected showed 16 commits at the captured revision; record the exact commit before any future download or reproduction.
- Data formats include Parquet with embedded images / rendered three-view inputs and labels. The public task configurations include task1_image, task1_three_view, task2_three_view, task3_image, task3_three_view, task3_missing_part_image and task3_missing_part_three_view, plus separate grounding ablations.

## Split and leakage / reproducibility assessment

- The paper reports scenario-based train/evaluation separation for its SFT transfer experiments (CHS→NUTS; MES+PES→CNC), which is materially stronger than random row splitting for those reported comparisons.
- The public HF dataset page exposes task configs as a train split and the current README is placeholder text; it does not provide a complete, independently verifiable train/validation/test manifest for the full 3,320-case evaluation. The paper's benchmark evaluation protocol and public training-data release must not be conflated.
- Before training or creating any new split, group by physical workpiece / assembly configuration / capture session / scenario, and deduplicate exact or near-duplicate images and derived multi-view renderings across groups. A single physical component or assembly represented in multiple views must remain in one partition.
- Surface-defect cases should be grouped by physical specimen and acquisition session; row-random splitting could leak the same specimen, defect or rendered geometry.
- The 90.8% relative gain is a reported result for one task-specific scenario split and one 3B model, not an average over all three tasks or all 18 MLLMs.
- The paper's MLLM leaderboard includes hosted models; exact provider versions, prompts and availability may change. Preserve the paper's settings and record API/model snapshot identifiers when reproducing.
- No raw data was downloaded, extracted, cleaned, mirrored, or checksummed in this run. No SHA-256 is claimed.

## Admission decision

Strong candidate for AI × intelligent manufacturing / industrial vision: actual MLLM comparisons, a public multimodal dataset, quantitative task results, and a scenario-held-out SFT experiment are documented. Keep candidate-only until:
1. dataset licence and third-party asset rights are clarified beyond the HF MIT metadata;
2. a stable immutable data revision and exact file manifest are pinned;
3. the complete benchmark split manifest / evaluation code is inspected and reconciled with the public HF train-only task configs.

No P/D number or core index entry is assigned because concurrent open PRs already reserve overlapping identifier ranges. This audit is stacked after PR #359 to preserve the 2026-12-24 batch and avoid changing another branch.
