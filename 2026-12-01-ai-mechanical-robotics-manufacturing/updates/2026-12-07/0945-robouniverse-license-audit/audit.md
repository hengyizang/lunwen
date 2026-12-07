# RoboUniverse-10K license and provenance correction

Date: 2026-12-07 (Asia/Shanghai)

## Scope
This is a material metadata correction to existing dataset D54, not a new dataset or paper record. Research facts below were rechecked against the authors' project page, full paper PDF, and official Hugging Face dataset page. GitHub was used only to identify the existing row and deliver this correction.

## Confirmed research facts
- Authors' paper is arXiv:2611.31002, dated 2026-11-23. It describes 10,807 simulation environments: 10,307 training tasks and 500 held-out zero-shot tasks; 4,132 Franka and 6,675 AgileX tasks.
- The task collection is reconstructed from real demonstrations across multiple upstream datasets, including DROID, BridgeData V2, BC-Z, RT-1, Berkeley Fanuc, Berkeley Cable Routing, RoboCook, Berkeley Autolab UR5, Columbia PushT, RoboTurk, CMU Stretch, RoboDesk, RoboCOIN, GM100, RoboDojo, ViFailback, MM-30 and RoboMIND2.
- The authors report 11 model evaluations; the strongest closed model in the paper is 85.8% on the 500-task benchmark. Qwen3.6-35B-A3B improves from 0.8% to 21.2% after SFT on about 17,000 multi-turn trajectories (0.79B tokens). These are simulation task-success results, not physical robot success rates.
- The 500-task set is held out from training trajectories and reviewed by 10 experts. It is sampled across embodiments/task families; source datasets overlap at the broader provenance level, so it is not an independent-source or real-world holdout.
- Authors explicitly acknowledge simplified reconstructed dynamics and limits for articulated appliance interactions and long-horizon workflows.

## License correction
The official author project page and paper identify the project resources but do not state a clear license for the complete environment archives. The official Hugging Face dataset page exposes 10.8k catalog rows and task archive metadata but does not show a dataset license field in the accessible page. The paper's open-source statement is not itself a license grant. Since the environments are reconstructed from numerous upstream datasets and the official dataset page warns that third-party assets retain their own terms, the full 10,807 environment bundle must not be treated as uniformly Apache-2.0 or freely redistributable without a per-asset rights audit.

## Delivery decision
- No data files or representative subset copied: bundled third-party asset rights are unresolved.
- Existing D54 retained; no duplicate D/P identifiers created.
- Corrected the D54 license and provenance caveat in datasets.csv.

## Primary evidence
1. Authors' project page: https://lab.einsia.ai/robo-universe/
2. Authors' full paper: https://lab.einsia.ai/robouniverse/paper.pdf (arXiv:2611.31002)
3. Official HF dataset page: https://huggingface.co/datasets/Einsia/RoboUniverse-10K
4. Official press release (release date 2026-11-25): https://www.prnewswire.com/news-releases/einsia-ai-open-source-robouniverse-10k-the-first-10k-scale-rl-environment-suite-for-agential-robotics-302950545.html

## Excluded candidate: KROVER-AID
The 2026-09-18 Springer paper (DOI 10.1007/s10791-026-10479-1) reports KROVER-AID using Jung et al.'s pre-existing 2025 vibration/current/torque/RPM motor dataset, not a newly released dataset. Its data availability statement says data are available upon request. It reports 6.5% accuracy / 5.8% F1 improvement in the abstract, but detailed section 3.3 reports ~97% accuracy and section 3.6 reports only 1.5–3 percentage-point accuracy and 1.2–2.8-point F1 improvements; the detailed results section later gives up to 98.8% / 98.3% on an ablation. The article also states no cross-dataset validation. Thus it is not a new dataset entry, and the result claims should be treated cautiously pending author clarification and full split/sample-level artifact access.
