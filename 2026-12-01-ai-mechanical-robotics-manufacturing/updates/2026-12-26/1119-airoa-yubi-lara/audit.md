# Robotics / manufacturing research audit — 2026-12-26 11:19 Asia/Shanghai

## A. AIRoA-0 / YUBI 16K: high-priority restricted-access dataset

**Technical report:** Yueh-Hua Wu et al., *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*, arXiv:2611.03815, first posted 2026-11-02; AIRoA report dated November 2026.  
**Official release announcement:** 2026-11-06 (model), 2026-12-14 (dataset collection release).  
**Project/report:** https://a-0.airoa.io/  
**Paper:** https://arxiv.org/abs/2611.03815  
**Dataset collection:** https://huggingface.co/collections/airoa-org/yubi-a0-16k

### Dataset facts
- 16,151 recorded hours; about 10.65 million subtask segments (mean ~5.5 s); about 1.74 billion timesteps at 30 Hz.
- Two wrist cameras; bimanual gripper pose/opening-width actions; task- and subtask-level language instructions.
- LeRobot format; five collection parts.
- Collection method is handheld YUBI grippers; no robot teleoperation data in pretraining corpus.
- The Hugging Face collection part 1/5 reports 3,089,390 episodes, 711,515,437 frames, 6,588.1 hours, 5,377 tasks, two 480x640 RGB views, 78 features, LeRobot v3.0, 25.2 TB total for that part. This is part-level metadata, not the full five-part total.

### Actual AI experiments
- AIRoA-0 pretrained on this corpus, then post-trained on task demonstrations.
- Ten bimanual evaluation tasks on a Franka at a site where no pretraining data was recorded; mean success 78%, compared with 14–27% for four VLA baselines post-trained on the same task demonstrations. Each task score averages 15 trials, with partial credit for partial completion.
- Demonstrations also shown on TX-G2, OpenArm and UR.
- Scaling experiment: pretraining data fraction 6.25%–100%; same 100k-step checkpoint and same 16 post-training task sets; held-out action loss decreases with more pretraining data.

### Access, licence, reproducibility and caveats
- AIRoA announcement says commercial and research use is available, but actual HF dataset terms require login and acceptance of Dataset Terms of Use and Data Sharing Provisions; the individual conditions prevail.
- Terms summary on the HF dataset card permits commercial/non-commercial use by the agreeing entity, but prohibits redistribution of the dataset or derivatives without prior written AIRoA approval. Do not mirror files into this repository.
- Five parts require separate access requests; part 1 is 25.2 TB, so full local reproduction is exceptionally resource intensive.
- Hardware/data collection design and collection software are described as open source; model weights and post-training recipe are linked from the official project page.
- Held-out task demonstrations are not sampled by pretraining runs in the scaling/post-training comparison. Cross-site evaluation is meaningful, but the 10 task test set is still small and partly credited.
- No SHA-256 was computed; no data downloaded; retain official gated access only.

## B. Learning-Augmented Robotic Automation (LARA): major real factory deployment, not yet a raw-data dataset entry

**Nature Communications early accepted article:** https://www.nature.com/articles/s41467-026-79488-4  
**DOI:** 10.1038/s41467-026-79488-4  
**Online publication:** 2026-12-12. Received 2026-04-24; accepted 2026-10-21. Earlier preprint: arXiv:2604.22235, 2026-04-24. The Nature page explicitly describes this as an early citable accepted version, not necessarily final Version of Record.

### System and real-world evaluation
- Hybrid architecture retains conventional task scheduler/pre-taught motions and adds learned visual-servoing and imitation-learning task controllers plus a neural 3D safety monitor.
- Electric-motor production line; deformable cable insertion and soldering.
- Less than 20 minutes of real-world data per task.
- Continuous deployment 5 h 10 min, 108 motors, 324 cable insertion/solder operations; two operation failures, 99.4% per-operation success; products passed routine tensile and electrical QC.
- Project page reports >99% subtask controller success across three sub-tasks and a 50-person blind top-2 solder-joint preference test.
- Supplementary Data 1 (XLSX), supplementary information, videos and transparent peer review are provided by Nature.

### Data status
- The paper is CC BY 4.0.
- Supplementary Data 1 is an experimental supplementary file, not a clearly released raw training/demo corpus. No separately downloadable full controller training dataset, immutable dataset version, or full retraining package was confirmed.
- Therefore classify as a high-value real-world deployment paper / supplementary experimental evidence, not a formal open raw-dataset entry.
- Key reproducibility limitation: less than 20 min/task is reported, but exact full data release and independent end-to-end replication resources are not established by the public supplementary listing.

## C. Correction to reducer-parts candidate already tracked in PR #380

Do not create another dataset identifier or duplicate PR. The PLOS article's supplementary files clarify that:
- S1 contains training/validation/test images, YOLO annotations, fixed split manifests, augmentation provenance, annotation conversion records, and cross-split duplicate/near-duplicate screening.
- S3 contains 600 original images, 10 reducer-part categories, nine lighting/object-arrangement combinations, without offline augmentation.
- S4 includes epoch-wise results/configuration; S5 includes source code and training configurations.
- Article publication date is 2026-12-03; DOI 10.1371/journal.pone.0363830.
- SEW-YOLOv8: five-seed mean mAP@0.5 92.18% ± 0.56%; independent test mAP@0.5 92.6%; 200 physical grasp trials, 94% vs 84% baseline success.
- Article states Zenodo DOI 10.5281/zenodo.24032239. The dataset-specific Zenodo licence/version/hash metadata could not be independently fetched in this run, so keep the existing candidate status and do not mirror until that metadata is confirmed.

## Sources (publisher / authors / data provider)
1. AIRoA release 2026-12-14: https://airoa.org/updates/20261214/925/
2. AIRoA technical report: https://a-0.airoa.io/
3. arXiv: https://arxiv.org/abs/2611.03815
4. Hugging Face collection: https://huggingface.co/collections/airoa-org/yubi-a0-16k
5. HF part 1 terms/metadata: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-01-6k6
6. Nature Communications LARA: https://www.nature.com/articles/s41467-026-79488-4
7. LARA author project page: https://lee-robotics.github.io/projects/solder/
8. LARA earlier preprint: https://arxiv.org/abs/2604.22235
9. PLOS reducer article: https://pmc.ncbi.nlm.nih.gov/articles/PMC13833112/
10. Zenodo DOI cited by PLOS: https://doi.org/10.5281/zenodo.24032239

No data files copied, no P/D identifiers assigned, no core index modified.