# 2027-01-02 06:19 CST — WorkBenchMark, DualRes and ECM scope check

## Decision
No new P/D identifiers. Two high-value candidates were audited, but neither currently satisfies every formal registration requirement: WorkBenchMark's dataset and code licence fields are explicitly still unconfirmed; DualRes is a new model paper over previously published datasets and no author-hosted code/model release was verified in this run. This update also clarifies the distinction between the official ECM leaderboard and an individual participant's self-run result.

## A. WorkBenchMark — candidate, not yet formal registration

Paper: Wenbo Ma, Daniel Swoboda, Matteo Tschesche, Till Hofmann, “WorkBenchMark: A LEGO-Based Assembly Benchmark with an Assembly-by-Disassembly Baseline for the Smart Manufacturing League,” arXiv:2606.19358, v1 first posted 2026-06-02; oral presentation at RoboCup Symposium 2026 / RoboCup 2026 proceedings. The arXiv identifier is not a journal DOI; no separate proceedings DOI was confirmed in this audit.

Author project page: https://workbenchmark.github.io/
Paper: https://arxiv.org/abs/2606.19358
Task data repository: https://github.com/WorkBenchMark/dataset

### Task data and version
- 400 procedurally generated LEGO Duplo assembly tasks, 100 in each of four complexity tiers.
- 40 tasks reserved for real-robot experiments (10 per tier).
- Each task specifies target brick type, colour, 3D position (metres) and Euler orientation; hidden initial brick layout is stored separately for evaluation.
- Public task repository contains benchmark_tasks/ and ground_truth/ directories; README warns solvers not to read ground_truth during solving.
- The project page links to a Zenodo record, but this audit did not independently resolve its DOI/version or inspect the complete deposit manifest.
- The public repository README has no LICENSE file; project page says dataset planned CC BY 4.0 and code planned MIT, both “to be confirmed”. Do not infer an effective licence from the word “open”.
- No files were downloaded, copied or redistributed; no SHA-256 was computed.

### Actual AI/system experiment
The Assembly-by-Disassembly pipeline combines open-vocabulary perception (GroundingDINO, SAM, FoundationPose), constraint-based assembly sequencing, voxel feasibility checks and collision-aware MoveIt 2 execution. The authors compare against zero-shot and fine-tuned VLA baselines across all four tiers. The project page reports 77.5% overall success for the planning-based pipeline, versus 42.5% fine-tuned VLA and 38.3% zero-shot VLA. The paper describes 400 simulation tasks and a 40-task real-robot subset; the public project page currently documents a separate simulation and real-robot track, but its page text does not provide a complete per-tier real-robot results table. Do not conflate simulation aggregate scores with physical-robot success.

### Reproducibility / leakage risks
- Simulation uses MuJoCo + LIBERO conventions, Franka Emika Panda, parallel gripper, external and wrist RGB-D views; reference runs report one RTX 4000 Ada.
- Four-tier reporting is required; initial-state files are setup/evaluator information and must not be used as solver inputs. Ground-truth initial layout leakage would invalidate perception evaluation.
- Task files and hidden ground-truth files are separated in the public dataset repo, which is useful, but evaluation code and exact commit/release should be frozen before a formal benchmark run.
- Because the effective licence and Zenodo immutable version were not confirmed, this remains a candidate and no P/D registration is made.

## B. DualRes — new fault-diagnosis paper using existing public data

Mainak Mallick and Seung-Kyum Choi, “When Labels Are Scarce: An Oscillatory State Space Model for Vibration Diagnosis,” arXiv:2609.27411v1, first posted 2026-09-23. No journal DOI was identified; arXiv DOI, if cited, is 10.48550/arXiv.2609.27411 and is not a journal DOI.

### Method and experiments
- DualRes is a 39,528-parameter encoder with aligned short-/long-resolution STFT views and selective oscillatory memory.
- Supervised evaluation covers six bearing datasets (Paderborn, CWRU, KAIST, UORED-VAFCLS, HUST and University of Ottawa), a main eight-class MCC5 gearbox benchmark, plus a separate PHM2009 gearbox configuration-recognition pilot.
- Primary MCC5 support: three recordings per class, four disjoint 0.512-s windows per recording = 6.144 labelled seconds/class; eight classes; evaluation uses the opposite circulation mode, with severity composition also changing.
- Models are trained directly on the labelled support without pretraining. Scores are based on recording-level predictions, not treating windows as independent test replicates.
- At the primary MCC5 budget, three-seed DualRes macro-F1 is 44.26 ± 7.38 versus MiniRocket 28.19 ± 0.15; a broader nine-method comparison at seed 41 finds DualRes best at six of seven label budgets.
- Encoder is 39,528 parameters (40,048 including gearbox head); measured on RTX A4000, MCC5 native-record median latency 196.65 ms vs MambaSL 283.85 ms; checkpoint 0.164 MiB vs 4.065 MiB.
- Bearing results are mixed by dataset; e.g. HUST macro-F1 is low, and Ottawa scores 100% in the reported small benchmark. These do not establish universal machine transfer.

### Data and validity boundary
- This is a new model/evaluation protocol, not a new raw-data release. The six bearing datasets and MCC5/PHM2009 are pre-existing sources; their original dataset dates, licences and revisions must remain separately attributed.
- The paper gives frozen recording-level split rules and source manifests, and explicitly warns against window-level leakage. It also acknowledges repeated development on the same public datasets limits independent confirmation.
- No author-hosted implementation, pretrained checkpoint or consolidated raw-data archive was verified here. No raw data were downloaded or redistributed.
- Candidate is useful for a reproducible follow-up benchmark, but no new D identifier is assigned.

## C. ECM 2027 leaderboard — scope clarification
The official National Robotics Programme challenge page remains the authority for the public leaderboard. It explicitly says the simulation leaderboard was updated 2027-01-02 and lists 142 teams; the top five displayed teams each have 260/260 points and 20/20 episodes. The onsite real-world finals are scheduled for 2027-03-20. Official page: https://nrp.gov.sg/SGEAIchallenge/

A separately surfaced individual participant project page reports a SmolVLA experiment scoring 5/13 in two self-run 60-second simulator runs, trained on 600 demonstrations. That author page explicitly says these are not the organisers' official evaluation. It is therefore not a contradiction of the official leaderboard and must not be presented as an official team score or used to revise the official top-five ranking. Source: https://seihwan-jung.github.io/research-ecm2027.html

## D. Registration and data handling
- New P/D identifiers: 0.
- Core index changes: 0.
- Raw data downloaded/extracted/cleaned: none.
- SHA-256 computed: none.
- Candidate status: WorkBenchMark (licence/immutable deposit unresolved); DualRes (model paper on existing datasets; no verified code release).
