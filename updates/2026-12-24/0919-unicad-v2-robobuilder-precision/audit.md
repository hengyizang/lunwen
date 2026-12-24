# Candidate audit — UniCAD v2 and RoboBuilder precision assembly
**Batch:** 2026-12-24 09:19 Asia/Shanghai  
**Status:** candidate-only; no P/D identifiers; no core-index change.

## 1. UniCAD v2 — substantive paper revision, data still not released
- Paper: Haopeng Sun, Sheng Jin, Wentao Liu, Chen Qian, *UniCAD: A Unified Benchmark and Universal Model for Multi-Modal Multi-Task CAD*.
- arXiv DOI: 10.48550/arXiv.2606.05058. First public v1: 2026-06-03; inspected revision v2: 2026-12-10.
- v2 expands the described task suite to point-cloud-to-CAD, text/image/sketch-to-CAD, CAD QA and CAD assembly, with BRep and assembly supervision. Paper-reported corpus: 1,602,618 CAD models. It is assembled from DeepCAD (178,238), Text2CAD (~170k models with ~660k descriptions), CAD-Recode (1m synthetic CAD programs), and Fusion360 Gallery (8,251 assemblies / 154,468 parts); these component counts must not be added as unique disjoint examples.
- Model: UniCAD-MLLM, three-stage geometry-text alignment, LoRA multitask SFT, and geometry-guided GRPO. Metrics include Chamfer distance (CD), volumetric IoU, QA accuracy, mating-entity pair accuracy and assembly pose CD.
- Reported examples: single-view reconstruction CD 0.16 / IoU 90.9%; zero-shot Fusion360 point-cloud IoU 86.1% and multi-view image IoU 82.7%; multimodal text+sketch IoU 89.6%; CAD QA 93%; assembly mating-pair accuracy 87%, assembly CD 0.0364 (paper table/HTML). The paper also reports 500 QA pairs with >92% human agreement.
- Split provenance: authors state they retain original DeepCAD, Text2CAD and Fusion360 Gallery test splits for generation and assembly evaluation. Cross-dataset Fusion360 evaluation uses 1,512 models. This is more informative than a random split, but overlapping source lineages and near-duplicate CAD geometry across derived modalities remain a leakage risk; the paper does not establish a single global deduplicated split across all four source datasets.
- Reproducibility: v2 gives three-stage training details (Stage I 15 epochs; Stage II 3 epochs, LoRA r=16, effective batch 64; Stage III 10,000 GRPO steps, effective batch 32, G=8). However, a downloadable immutable UniCAD data release, exact artifact manifest and dataset-specific licence were not located. The arXiv manuscript licence is CC BY 4.0 and is not a licence for the source CAD files or derived dataset.
- Gate: **not admitted** until authors publish accessible data artifacts, versioned manifest and clear rights for the compiled/derived data. Preserve as a high-priority candidate.

## 2. RoboBuilder — precision assembly benchmark (distinct from agentic robot co-design RoboBuilder)
- Paper: Vineet Bhat et al., *RoboBuilder: A Precision Assembly Benchmark for Robot Foundation Models*.
- arXiv: 2611.41336 v1, first public 2026-11-30; DOI 10.48550/arXiv.2611.41336 (arXiv-issued DOI; registration status may be pending). This is **not** the separate paper *RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop* already audited elsewhere.
- 295 tasks: 280 short-horizon single-step placement tasks and 15 long-horizon multi-step assemblies (2–9 steps), Franka robot, up to four cameras. Assets are derived from mechanical assembly literature; target poses are specified in language or CAD diagrams.
- Evaluation: centroid positional success at 1/2/5/10 mm and 3D IoU. GPT-6 Astra language-goal baseline reports 48.2% at 10 mm and 1.8% at 1 mm; CAD goal improves 1/2 mm to 4.6%/14.3%; Codex harness with language goal yields 5.7%/15.7%. Long-horizon CAD + harness reaches within 10 mm on only 1 of 15 assemblies. Authors report qualitative physical validation on two 3D-printed assemblies.
- Data/reproducibility: authors say benchmark tasks and metrics will be released; no downloadable benchmark artifact, immutable version, dataset licence or executable evaluation package was verified in this run. Paper itself has arXiv DOI, but no separate dataset DOI.
- Gate: **candidate-only**. Strong actual AI evaluation, but data release and reuse rights are not yet satisfied.

## 3. FINEST status check — no new admission
- FINEST (arXiv:2612.04960v1, first submitted 2026-12-03) remains a 10-task simulation benchmark with 7,500 successful trajectories / 5,032,287 trajectory steps, five policy families (ACT, DP, π0.5, ViTacFormer, RDP), three training seeds and 100 rollouts per seed. Real robot evaluation uses Flexiv Rizon 4s on Triangle, Type-C and Peg-Gear; exploratory demonstrations + wrist F/T achieve 66.7% mean success over 20 trials per task/configuration.
- Author project page still labels Dataset “Coming soon”; code/docs are linked separately. No immutable dataset release or dataset-specific licence was found. Prior audits already exist (PRs #282, #233, #269, #203); this section is a status cross-check only, not a new item.

## Decision
No new formal paper/dataset IDs and no core-index edit. No raw data were downloaded, extracted, mirrored or checksummed. Candidate audit only; do not treat manuscript licences as dataset licences.
