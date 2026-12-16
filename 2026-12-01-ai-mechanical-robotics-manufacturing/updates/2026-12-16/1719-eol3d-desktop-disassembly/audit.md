# P293 / D501 — EoL3D end-of-life desktop disassembly dataset audit

Audit date: 2026-12-16 (Asia/Shanghai)
Status: qualified research/evaluation resource; **not redistributable and not cleared for training models intended for release**.
Paper: Chang Liu et al., “A Dataset and Benchmark for End-of-Life Desktop Disassembly”, arXiv:2611.41449v1, first submitted 2026-11-30 15:49:34 UTC. arXiv DOI: https://doi.org/10.48550/arXiv.2611.41449 (archive DOI, not a journal DOI).
Dataset public announcement: 2026-11-20 on the authors’ official project site. The HF dataset repository retains the earlier name E3D-Desktop-Disassembly. Data capture occurred at Texas A&M in May–June 2025; capture date is not release date.

## Scope and scale (units kept distinct)
- 66 end-of-life desktop computers, 2,748 disassembly steps in the project summary; the capture description states 2,814 logged steps, 2,800 with scanner images. Do not conflate these counts.
- 84,225 scanner-view part/frame mask annotations; 3,217 parts; 24 classes.
- Four fixed views after steps: structured-light scanner, two OAK-D Pro cameras and Intel RealSense. Scanner images 1600×1600; point clouds in millimetres.
- 2,800 labelled point clouds, 3,257,957,635 points, 58.6 GB.
- 184,263 rule-generated QA items; fixed eval_v3 contains 5,347 items and 8,551 images.
- 3,179 paired operator clips, 11.1 h.
- 1,808 teleoperated single-component robot-removal episodes: 1,092 fixture and 716 motherboard; 519 GB.
- Total HF repository approximately 1.14 TB. Relevant smaller subsets: scanner annotations + detection kit 9.5 GB; QA pack 31.8 GB; point clouds 58.6 GB. Sizes are decimal GB.

## Actual AI experiments and benchmark evidence
Official project benchmark reports:
1. Detection / instance segmentation: SAM 3 fine-tuned mask AP 54.7 / box AP 59.3 on held-out desktops; RF-DETR-Seg mask AP 49.6; Mask R-CNN R50-FPN v2 44.9; YOLO26m-seg 43.4; zero-shot SAM 3 mask AP 3.8.
2. VLM reasoning: Qwen3-VL-8B, InternVL3.5-8B, GPT-6 Astra and Claude Opus 5.5 tested on 663 questions from 12 held-out desktops. Fine-tuned Qwen/InternVL reach 98.1/100.0 on target-removal plan, but only 49.0/47.1 on constrained removal plans; these are per-task scores, not a single overall accuracy.
3. Monocular depth: UniDepth V2 zero-shot MAE 0.398 m before scale alignment; after per-image median scale alignment δ<1.05 is 98.7%. This is not scale-free metric-depth recovery: the per-image scale correction uses reference information.
4. Real-robot disassembly: π0.5 trained on demonstrations succeeds in 83/350 fixture trials (23.7%) and 5/100 motherboard trials (5.0%); OpenVLA-OFT is 0/350 on fixture. These are physical robot rollouts, distinct from the 66 manual disassembly sequences.

## Split, leakage and validity
- Desktop-disjoint split: 54 train / 12 test desktops. The detection kit expands this to 48/6/12 desktops for train/validation/test, with 2,051/257/492 scanner images and 12,930 test instances. Split by desktop is the key leakage control; random frame splitting would leak the same physical computer and persistent component identities.
- QA eval_v3: 5,347 items (scan 1,097; oak1 137; oak2 66; multi 4,047), fixed seed 0, no desktop above 20% of a task. The project separately reports 663 questions on 12 held-out desktops for the current VLM table; do not silently equate this with all the 5,347 eval_v3 items.
- QA is generated from the same annotation database and disassembly logs. Gold QA consistency checks are reported, but generated rule-based answers are not equivalent to independent human judgments for every question.
- Robot demonstrations are a separate acquisition of single-part removal, not continuous full-PC disassembly. Fixture and motherboard conditions differ substantially; results do not establish full-chassis autonomous teardown.
- Scanner annotations exist only on the scanner view; the other camera views are raw. Depth test uses five desktops and per-image scale alignment; avoid claiming independent absolute-scale generalization.

## Access, version and rights
Official dataset: https://huggingface.co/datasets/ChangChrisLiu/EoL3D-Desktop-Disassembly
Official project: https://eol3d.github.io/
Official guide: https://eol3d.github.io/guide.html
Official paper: https://arxiv.org/abs/2611.41449

Project page says online 2026-11-20. Dataset card states public HF repository; no account/token required according to the official guide. However, the dataset is explicitly a **pre-release**. The dataset card and project guide state it is for inspection and research evaluation; users must not redistribute copies or train models for release without permission. A formal dataset licence is still forthcoming. Therefore:
- Do not mirror any images, point clouds, video, annotations or derived dataset to this repository.
- Do not include any sample subset, even if small, until written permission or the tagged release licence explicitly permits it.
- The paper’s arXiv distribution terms and the code’s MIT licence do not license the dataset.
- Benchmark code is MIT; that does not extend to data.

## Reproducibility
Official guide gives folder-level download commands, loaders, COCO split builder/scorer, VLM export/scorer and depth reference/scorer. Detection baselines include YOLO segmentation and Mask R-CNN. Full VLM runs need Python 3.11+ and model inference infrastructure. Robot policy training/evaluation requires the raw teleoperation archives and the specified robot/simulator setup. Each robot archive has a catalogue SHA-256, but no files were downloaded in this audit, so no local checksum is claimed.

## Decision
Add P293 / D501 as a research/evaluation dataset record with a restrictive pre-release rights warning. Do not redistribute data. No local extraction, cleaning, model rerun or SHA-256 was performed. The 2025 collection date, 2026-11-20 dataset announcement and 2026-11-30 arXiv v1 date are explicitly separated.
