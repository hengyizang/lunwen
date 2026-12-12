# 2026-12-13 02:19 Shanghai — HumanoidDojo / Fraunhofer TinyML / HuGEM audit

## Admission decisions

### P266 / D478 — HumanoidDojo (admit)

**Research:** Guo et al., *HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks*, arXiv:2612.11989 v1, first submitted 2026-12-07; official project site states published 2026-12-09. arXiv DOI is an arXiv-issued identifier, not a journal DOI: https://doi.org/10.48550/arXiv.2612.11989.

**Primary sources:** paper https://arxiv.org/abs/2612.11989 ; project https://humanoiddojo.github.io/ ; official v1.0 docs https://humanoiddojo.github.io/docs/ ; demonstration dataset https://huggingface.co/datasets/HumanoidLab/HumanoidDojo ; scene data https://huggingface.co/datasets/HumanoidLab/HumanoidDojo-Scenes (linked from project docs).

**Dataset/version/access:** project/docs identify HumanoidDojo v1.0, published 2026-12-09. Official Hugging Face demonstration repository exposes a train split with 6.33 million rows and fields including observation.state, action, timestamp, frame_index, episode_index and task_index. The HF dataset page labels the dataset Apache-2.0. Project documentation describes 2,800 whole-body teleoperation demonstrations (50 episodes/task) across 56 tasks and 164 verifiable simulation stages: Main 40 tasks/2,000 demos; Dex 4 tasks/200 demos; Tac 8 tasks; Real 4 tasks/200 demos. Do not confuse 6.33M time-series rows with episodes or demonstrations.

**AI experiment:** official project/paper benchmark seven policies: Xiaomi-Robotics-1, Fast-WAM, pi0.5, XR-1, Psi0, GR00T N1.7, and agentic GPT-6-Astra; the task suite combines MuJoCo 3.3.1 physics with synchronized Isaac Sim 5.1 rendering. Main has 40 tasks across apartment, office, retail and industry; Dex adds 4 whole-body dexterous tasks with a 20-DoF Wuji hand; Tac adds 8 tactile tasks; Real adds 4 physical Unitree G1 tasks. Official evaluation reports binary success and stage-weighted progress. The paper abstract and official project pages establish actual policy benchmarking, but this audit does not copy third-party summary percentages as primary-source-verified results.

**Split / leakage audit:** the HF dataset viewer exposes one train split; do not treat that as a train/test split. Evaluation is separately defined by the official benchmark protocol. The docs instruct users not to resample or alter the frozen training/validation split; exact split manifests and hashes must be verified at download time. Episode-level grouping is essential: frames/rows from one demonstration must never cross partitions. Task/scene/environment holdouts are needed for stronger OOD claims. The 50-demo-per-task design and one Unitree G1/SONIC controller limit embodiment and controller generalization.

**Reproducibility:** official docs provide Conda setup, data download and verification commands, pinned runtime/scenes, policy-specific training/evaluation commands, manifest hash checks, and explicit warnings that default 40,000-update adapters do not reproduce the paper's multi-task recipes. Training requires Linux x86_64 and NVIDIA GPUs; Isaac rendering requires RTX-capable hardware. Dataset license shown by HF: Apache-2.0. Model weights and third-party model resources may have separate access/terms; do not infer their license from the dataset license.

### P267 / D479 — Fraunhofer Smart Vibration Sensor / milling tool condition monitoring (admit with narrow-scope warning)

**Research:** Liebermann, Lehmann, Mayer, Schneider and Bindu Gowri, *Smart Sensor for continuous condition monitoring and predictive maintenance of a milling machine*, 2026 Fraunhofer IIS conference presentation/paper. Publisher/institution-hosted PDF: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/28dbb8b2-b732-4032-885a-635f2729e55e/content.

**Dataset:** *Smart Vibration Sensor Dataset for On-Device Tool Condition Classification in Milling Machines*, Fraunhofer Fordatis record https://fordatis.fraunhofer.de/handle/fordatis/517 ; DOI https://doi.org/10.24406/fordatis/480 ; deposited September 2026 (full metadata says available 2026-09-30); no explicit numbered version is stated. Files: mems_sensor_data.parquet (59.16 MB) and dataset_start_script.py (5.85 kB). Rights URI in the full metadata is CC BY 4.0. This is a public repository download entry, but this run's direct binary download attempt failed; no local extraction or checksum is claimed.

**Physical system/data:** Arduino Nano 33 BLE Sense Rev2, BMI270 MEMS accelerometer, nRF52840 Arm Cortex-M4F; triaxial vibration at up to 1,600 samples/s, magnetically mounted to spindle housing. Dataset record describes sharp and visibly worn end mills under nine process configurations. The associated conference paper's model-development experiment specifically reports face milling of a flat steel workpiece, 10 mm six-edge end mill, 3,500 rpm, 600 mm/min, 60% radial and 2 mm axial depth, approximately 106 seconds active data per tool condition. Do not assume the paper's single described process setting validates all nine configurations in the broader repository record.

**AI experiment:** frequency-domain pipeline uses 512-sample frames, 50% overlap, Hanning window and 64 FFT magnitude bins from the z-axis spectrum. Fully connected Keras network: 64 inputs, two hidden layers, one output, Adam, binary cross entropy, 40 epochs; 75:25 sample split. 663 training samples per label and 166 test samples per label; confusion matrix TP sharp=156, FN=10, FP=0, TN worn=166 (97% accuracy over 332 test windows). TFLite 8-bit quantization retained reported test accuracy; firmware ran on the Arduino sensor. In machine deployment, paper reports two incorrect sharp-tool classifications and no worn-tool misses during the described run.

**Leakage / validity warning:** overlapping windows from the same short tool-condition runs were randomly split 75:25 at sample level, not separated by independent machining run, tool, workpiece, or session. Adjacent windows can be near-duplicates, so 97% is not a credible estimate of cross-run or cross-machine generalization. Paper itself states only a few experiments were conducted and results are limited to the tested setup; it explicitly does not claim generalization to other materials, parameters or machines. The nine-configuration dataset record and narrower model paper experiment must remain separate statements.

**Reproducibility:** dataset record includes Parquet and a start script; paper gives preprocessing, network topology, optimizer, epochs, split ratio and embedded quantization path, but does not provide a frozen group-split manifest, seeds, model weights, or a full independent-run evaluation protocol. Rights: CC BY 4.0 per Fordatis metadata. No binary was downloaded in this run; no extracted subset or SHA-256 is claimed.

### HuGEM — candidate only, no P/D number

**Research:** Choi et al., *HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions*, arXiv:2612.05026 v1, submitted 2026-12-03. Paper: https://arxiv.org/abs/2612.05026 ; stated dataset hub: https://k-humanoid.ai ; project page: https://scholarchoi-yjchoi.github.io/HuGEM/.

**Scale/experiment:** 33,365 real-world demonstrations, 76.5 hours, four task families, Unitree G1 with BrainCo Revo 2 hands; 26 joint states/actions at 60 Hz and four 640x480 RGB views at 30 Hz; LeRobotDataset v3.0. Four policies initialized from GR00T N1.7 3B compare goal-only, execution-only, mixed 1x and mixed 2x language supervision. Same 33,365 trajectories for first three; mixed 2x uses 66,730 trajectory-instruction pairs and twice the optimizer steps. Real-robot cross-granularity benchmark: 40 configurations per task suite with up to three attempts; execution controllability test: 12 configurations x two instructions. Mixed-1x achieves 85.0% goal-level TSR / 82.5% execution-level TSR; execution-only reaches 80.0% execution TSR. On controllability, execution-only TSR/IFR=91.7/91.7%, mixed-1x=95.8/62.5%, mixed-2x=100/50%. These are task success and instruction-following metrics, not interchangeable.

**Bias/leakage:** 60.6% of demonstrations begin with right-hand grasp; all Task 4 demos begin right-handed. The authors observe right-hand bias in mixed policies. Benchmark uses a single robot and only four predefined tabletop task families; one GR00T N1.7 family and seed 42. The same demonstrations are paired with multiple instruction granularities, so paired variants are not independent data. Split should be episode/configuration/session grouped, not individual frames.

**Access/rights gate:** paper states public release via K-Humanoid Hub, but this run could not verify an unrestricted direct raw-data download, immutable data revision, or license from the primary data portal. Do not infer a license from secondary summaries or the code repository. Keep candidate-only until primary hub terms and access are confirmed.

## Cross-checks / non-claims

- No existing GitHub or local corpus was used to choose or substantiate these research items; it was consulted only to avoid duplicate identifiers and preserve delivery history.
- No independent subagents were actually launched in this run.
- No dedicated Exa endpoint was available; search used web academic indexing and primary arXiv, Fraunhofer, project, and Hugging Face pages.
- No raw dataset archive was successfully downloaded, extracted, cleaned, or re-hosted in this run. Therefore no SHA-256 is reported.
- No future journal issue date was substituted for first-publication date.
