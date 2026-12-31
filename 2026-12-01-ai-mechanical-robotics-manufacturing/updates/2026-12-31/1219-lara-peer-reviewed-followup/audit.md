# 2026-12-31 12:19 — LARA peer-reviewed publication and reproducibility follow-up

## Why this is a material update
The Nature Communications early-access article is now the primary peer-reviewed source for LARA, rather than relying only on the arXiv v2 / author summary. The publication date is 2026-12-12 (received 2026-04-24; accepted 2026-10-21). DOI: 10.1038/s41467-026-79488-4. This is an evidence correction/addendum to the existing LARA candidate in the 2026-12-30 audit, not a new independent project or dataset.

## Primary experiment details
- Production setting: Neuromeka Pohang electric-motor manufacturing line.
- Workflow: motor grasp/orientation, deformable three-phase cable insertion, soldering, and worker-aware safety monitoring.
- Architecture: hybrid FSM/task scheduler and pre-taught deterministic motions, learned visual-servoing and imitation-learning subtask controllers, plus neural 3D safety monitor. It is not a single end-to-end VLA policy.
- Task-controller comparison: each method was evaluated on the same hardware with 150 trials per subtask. Cable insertion and soldering trials were distributed evenly across three PCB holes (50 per hole); cable insertion also used five cable variants per hole. The authors report >99% for their proposed controllers across all three subtasks. Conventional geometry/depth-based control achieved about 65% on insertion and soldering. Naive ACT-style imitation learning removed the structured image-processing pipeline; the VLA baseline fine-tuned pi0.5 on full-resolution RGB. The paper reports both learning baselines below the proposed controller and conventional baseline for insertion in this limited-data setting.
- Training data budget: motor grasping 8 min 11 sec / 8 episodes; cable insertion 19 min 18 sec initial plus 16 sec DAgger / 185 total episodes; soldering 3 min 19 sec initial plus 38 sec DAgger / 50 total episodes. These are small task-specific collections, not a public large-scale dataset.
- Factory run: approximately 5 h 10 min; 108 motors; 324 insertion/solder operations; two premature insertion-termination failures; 99.4% operation success. Average nominal cycle time 159 s vs approximately 141 s human takt time. All produced motors passed routine tensile and electrical QC tests.
- Blind solder-quality preference study: 50 participants; robot-soldered joints received 78% of total votes. This is a participant-level preference test, not an independent industrial QC metric.
- Safety: neural 3D occupancy monitor enabled speed reduction/pause as workers approached; deployment was without physical fencing. Do not interpret this single deployment as a general safety certification.

## Data, code, and licensing
- The Nature article is CC BY 4.0.
- Supplementary Data 1 contains source data underlying Figure 5: individual human/robot cycle-time measurements and participant-level blind Top-2 preference results.
- The model weights and training datasets are explicitly not publicly available, attributed by the authors to the dedicated hardware setup and limited standalone utility.
- Reusable imitation-learning modules (data collection, training, deployment, DAgger and FSM example) are released in https://github.com/neuromeka-robotics/neuromeka-il under Apache-2.0. This does not make the withheld LARA training datasets or model weights public.
- Reproducibility boundary: public code supports adaptation of the learning controllers, but exact reproduction of the reported factory results is not possible from public training data alone. The task-controller trial counts are per-subtask evaluations on one hardware/workcell; no held-out second factory or independently collected cross-site test is reported.

## Main-list decision
Retain LARA as a high-value peer-reviewed real-factory study/candidate, but do not promote it to the formal data-backed main list: the core training datasets and model weights are not publicly accessible. Do not assign a D identifier, do not mirror the withheld data, and do not infer a dataset license from the article's CC BY license.

## Relation to existing records
- This is a follow-up to the LARA portion of updates/2026-12-30/1619-lara-prism-audit/.
- PRISM is already represented by P254/D471 and has a separate experiment/data-license follow-up in PR #460. No duplicate P/D identifier or duplicate PRISM entry is created here.
- No core README index change is warranted because LARA remains a candidate rather than a qualifying open-data main-list entry.
- No raw training data was downloaded, extracted, cleaned, mirrored, or checksummed in this run.
