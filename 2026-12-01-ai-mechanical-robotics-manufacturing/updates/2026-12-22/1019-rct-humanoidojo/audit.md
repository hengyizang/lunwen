# Robotics research audit — 2026-12-22 10:19 Asia/Shanghai

## P313 — RCT: A Robot-Collected Touch–Vision–Language Dataset for Tactile Generalization

- Authors: Jingbo He, Michael Färber, Roberto Calandra (TU Dresden / ScaDS.AI / LASR Lab).
- First public paper version: arXiv v1, 2026-06-30; DOI 10.48550/arXiv.2606.31694. The project page describes the paper as under review at CoRL 2026; do not present that as an accepted proceedings DOI.
- Dataset release date: 2026-07-02, independently corroborated by the authors' CITATION.cff. No separate Figshare version string or dataset DOI was exposed by the public landing page; record the dataset as the author-published release, not as a numbered v1.
- Official paper: https://arxiv.org/abs/2606.31694
- Author project page / full benchmark protocol: https://faerber-lab.github.io/RCT/
- Dataset: https://figshare.com/s/a5ed417ba6602ccad0f6
- Reproduction code and split/evaluation tools: https://github.com/faerber-lab/RCT

### Physical data and scale
A robot arm presses 122 industrial reference materials (7 categories) using three DIGIT vision-based tactile sensors. The release contains 29,279 tactile frames in 1,832 contact sequences; each press is sampled at approximately 0.10 mm indentation increments (typically 15–17 frames), with per-frame normal force. It also includes one 2048×1536 photograph per material, material-level tactile descriptors over a 54-term vocabulary (two human annotators plus a Gemma-3-27B VLM source), metadata and fixed split files. Dataset licence: CC BY 4.0. Code licence: Apache-2.0. No raw files were downloaded or redistributed in this batch; no local checksum is claimed.

### Actual AI experiments
The work evaluates tactile-to-text and tactile-to-vision representation/retrieval using the TVL-derived encoder and an RCT-trained encoder, with multi-positive material-level retrieval and held-out-material/category/sequence/position/sensor protocols. On a representative held-out-sequence split, tactile→text Recall@1 falls from 80.0% under frame-random overlap to 62.3% when contact sequences are disjoint; training directly under the held-out-sequence protocol reports 62.44%. Held-out-material K=20 averages 25.1±6.1% across three draws. Held-out sensor-instance results are 21.51% tactile→text and 13.00% tactile→vision; held-out material is 20.35% and 18.87%, respectively. Uniform5 sampling (7,055 frames) reaches 68.18% tactile→text R@1 and 78.29% tactile→vision R@1, versus 62.44% and 70.95% with 22,576 full-press frames. Frozen RCT embeddings achieve a 49.8% seven-class category probe on held-out materials, versus 34.2% for the released TVL encoder and 37.8% random initialization.

### Split / leakage / reproducibility audit
The independent unit is a physical robot press/contact sequence, not an individual frame: adjacent frames differ by only 0.10 mm and are near duplicates. The authors show the public TVL/HCT split has all 279/279 test contact sequences represented in training; raw-pixel nearest-neighbour recovers sequence identity at 98.3%. Therefore legacy frame-random scores are not valid evidence of unseen-contact generalization. RCT provides split files and scripts for held-out material K=2/5/20, category, position, sensor, contact sequence, and frame-random control. For novel-material claims, material-disjoint split is the primary protocol; report multiple held-out draws because K=20 has ±6.1 percentage-point variation across diverse draws. One early material-ID formatting mismatch in annotator labels is corrected in the released metadata. No independent physical test facility or cross-robot deployment experiment is claimed; this is a tactile representation dataset/benchmark, not an end-to-end manipulation policy benchmark.

## P314 — HumanoidDojo: whole-body humanoid loco-manipulation benchmark

- Authors: Erxin Guo et al. (29 authors).
- First public version: arXiv v1 submitted 2026-12-07; DOI 10.48550/arXiv.2612.11989 (arXiv-issued DOI pending registration at the time of inspection).
- Paper: https://arxiv.org/abs/2612.11989
- Full text: https://arxiv.org/html/2612.11989v1
- Project / benchmark: https://humanoiddojo.github.io/
- Public demonstration dataset v1.0: https://huggingface.co/datasets/HumanoidLab/HumanoidDojo
- Dataset licence: Apache-2.0; benchmark source code MIT. Scene assets have a separate Apache-2.0-with-third-party-assets record and must not be conflated with the demonstration dataset.

### Dataset and experimental scope
The paper describes 2,800 expert demonstrations, 50 per task, across 56 tasks / 164 verifiable stages / six environments, with four evaluation settings: 40 Main tasks, four 20-DoF Wuji-hand dexterity tasks, eight tactile tasks, and four real Unitree G1 tasks. The current Hugging Face v1.0 dataset card exposes 6,327,228 Parquet rows, approximately 22.3 GB, in one train split. These are converted frame/trajectory rows, not 6.3 million independent demonstrations. The paper's main simulated set is approximately 2,000 trajectories across 40 tasks; dexterity demonstrations add 200 trajectories, with tactile tasks reusing selected trajectories. The dataset card's 2,800 demonstrations and paper's setting-specific subsets should be reconciled before counting unique demonstrations across all task variants.

### Actual AI evaluation
Six policies (π0.5, Fast-WAM, GR00T N1.7, Ψ0, XR-1, Xiaomi-Robotics-1) are fine-tuned for 40,000 steps, batch size 128 except Xiaomi-Robotics-1 batch 64, and evaluated with SONIC low-level control. Each task has 20 evaluation episodes. On the 40-task Main benchmark, Xiaomi-Robotics-1 achieves the highest average success rate 30.8%, Fast-WAM 27.0%, π0.5 21.5%; the six-policy average falls from 28.9% on basic tasks to 3.6% on coupled long-horizon tasks. On four real Unitree G1 tasks, π0.5, Xiaomi-Robotics-1 and XR-1 each average 20% success; Ψ0 10%; GR00T N1.7 0%. Tactile maps are simulated contact-depth geometry, not measured force: tactile input raises average success 8.1→9.6% for Dex3-1 tasks but lowers 17.9→11.9% for Wuji-hand tasks. These results argue against assuming tactile input always helps.

### Split / leakage / reproducibility audit
The benchmark evaluates 20 episodes per task and uses weighted stage-wise progress as well as binary task success. The paper jointly fine-tunes each policy on demonstrations from all tasks within each setting; it is therefore a benchmark adaptation protocol, not a strict unseen-task zero-shot test. Main tasks include 40 tasks; held-out task transfer should not be inferred unless the exact split is stated. Episode-level independence and random initial states are described, but the dataset card exposes one train split rather than a separate fixed test partition; evaluation episodes are generated/reset in the benchmark runtime. Keep task, environment, episode and scene asset versions fixed. Simulated tactile depth maps are derived from MuJoCo contact geometry and should not be described as physical force sensors. Real-world tasks have no one-to-one simulated counterparts, so their results measure physical task performance, not sim-to-real transfer. Current benchmark release is public; dataset version v1.0 is explicit, but a precise first-public timestamp for the HF snapshot was not established in this audit, so the repository snapshot date is recorded as 2026-12-22 rather than guessed.

## Screening / deduplication
- TouchWAM arXiv:2612.09653 and its 1,229-hour dataset collection are already registered as P252/D465–D468; PR #240 is an open release-coverage addendum. This run does not create duplicate TouchWAM IDs or repeat its data.
- Dataset as Policy / SharpaDex is already registered in the existing repository (P246/D460 and PR #214); no duplicate.
- RCT had no matching prior PR found in the repository search and is added as P313/D512.
- HumanoidDojo had no matching prior PR found in the repository search and is added as P314/D513.
- No separate Exa tool or independent sub-agent execution was available in this run; no parallel-agent work is claimed.
