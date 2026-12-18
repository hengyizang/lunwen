# P270 / D481 — DataForgeVLA audit

Audit date: 2026-12-13 (Asia/Shanghai)

## Admission decision
Admit as a small, openly licensed synthetic robotics dataset paired with a real-robot policy experiment. Do not describe it as a real-robot demonstration dataset: all 340 released episodes are generated videos with reconstructed pseudo-actions. The downstream policy was tested on a physical Unitree G1 + BrainCo hand.

## Paper identity and chronology
- Kurchev, Sergei; Kolomiets, Iaroslav; Maksimov, Filipp; Semenyakina, Elizaveta; Altamirano Cabrera, Miguel; Lykov, Artem; Tsetserukou, Dzmitry.
- “DataForgeVLA: Fully Synthetic Manipulation Demonstrations for Vision-Language-Action Training.”
- arXiv:2611.34287, v1 submitted 2026-11-25. DOI: https://doi.org/10.48550/arXiv.2611.34287 (arXiv DOI, not a journal DOI).
- Dataset access: https://huggingface.co/datasets/mws-physical-ai/dataforgevla-340
- Paper: https://arxiv.org/abs/2611.34287

## Data identity, version, size and licence
- Archive contains 340 generated episodes, 32,340 synchronized frames, eight object categories / task strings.
- 340 H.264 MP4 videos, 640×392 at 15 Hz; 340 Parquet trajectory files; episode lengths 97 or 65 frames.
- Full bilateral 46D kinematic export and a separate right-side 13D policy-training export. They are two representations of the same generated episodes and must not be counted as separate demonstrations.
- 300 episodes accepted by quality screening; 40 rejected episodes are retained with quality decisions. Policy experiment uses the 300 accepted episodes.
- Archive licence: MIT (per paper's dataset description and archive license file).
- Official split field is train episodes 0–339 only. There is no independent public test/validation split in the archive; do not randomly split frames and call it held-out generalization.
- Dataset first-release timestamp / immutable repository revision and per-file SHA-256 were not independently captured in this audit. No raw archive was downloaded or mirrored; no local checksum is claimed.

## Actual AI experiment
- Generation: Cosmos-3 edge-to-RGB transfer LoRA trained 1,000 steps on 105 real teleoperated seed episodes; Cosmos-3 video LoRA trained 2,500 steps on the same 105 seed episodes. Generated video is downsampled to 15 Hz and passed through RoboHaMeR, adapted from HaMeR ViT-H, to recover hand pose / actuator trajectories and retarget to the Unitree G1 model.
- RoboHaMeR held-out metrics reported: mean palm-depth error 3.57 mm; mean forward-kinematics keypoint error 0.734 mm over 11 physical BrainCo hand joints; actuator-command MAE 0.0094.
- Cosmos3-Nano quality gate evaluates one full clip plus four overlapping temporal segments; 300/340 (88.2%) passed all five binary judgements.
- Downstream: pretrained GR00T N1.6 fine-tuned 20,000 steps exclusively on the 300 accepted synthetic episodes; right-side 13D policy; predicts 16 future absolute joint targets. Real G1 Oreo-package pick-and-place: 16/20 successes (80%). Separate GR00T N1.6 policy trained 20,000 steps on 105 real teleoperated Oreo episodes: 18/20 (90%) under the same protocol.
- Trial: canonical initial pose with small joint perturbation; object randomized within 15 cm radius; grasp and release into target plate within 30 s; no retry or operator intervention.

## Validity, leakage and reproducibility cautions
1. 80% vs 90% is descriptive only: 20 trials per policy, two successes difference, training sets differ in size and task composition. No confidence interval or significance test establishes a performance gap.
2. The real-only policy's 105 seed episodes are also the source used to train the generation / action-extraction pipeline. The experiment compares synthetic-only policy fine-tuning against real-only policy fine-tuning, not an entirely independent source-data regime.
3. Only one object (Oreo package), one tabletop/camera/robot setup, and one task protocol are used for physical evaluation. The 340-episode synthetic archive is one train split, not a generalization benchmark.
4. The left side is absent from the evaluated 13D policy. A 26D bilateral representation exists in code but no 26D policy was evaluated in the reported real-robot trials.
5. Episode 0 has observation.state[t] == action[t] for every frame in the 46D export. This is a concrete schema anomaly requiring exclusion or interpretation before training. More generally, reconstructed actions are pseudo-labels, not robot controller logs.
6. The paper explicitly says full generation and action-extraction code plus execution configurations are not fully available, limiting independent reproduction of the entire pipeline.
7. No matched unfiltered-policy ablation isolates the quality filter's effect; no controlled ablation isolates scene recomposition or alternative synthesis methods.

## Coverage decision
Admit P270 and D481. The dataset is small, accessible, MIT-licensed, and directly paired with an evaluated real-robot policy. It is a robotics data-generation / VLA training resource, not physical sensor telemetry and not a broad real-world benchmark.

## Download / redistribution
No files were copied into this repository. Only official links and metadata are recorded. Any future sample extraction must retain MIT notice and attribution, record the exact source revision, file list, row/episode counts and computed SHA-256.

## Post-write official archive metadata correction
The official Hugging Face dataset page was opened after the audit file was drafted. It reports a complete archive size of 228 MB and publishes the archive SHA-256:
`08519b93c44e19e085ae22a68e0d4074158a6bca8b70c2ad15b5cdc73ba90c3d`.
This is a publisher-provided checksum, not a locally computed/verified checksum. The page states 13D export contains 32,000 state/action rows and 28,192 rows for the 300 accepted episodes. It also confirms the 46D and 13D representations are not interchangeable. The dataset viewer currently fails with a Parquet footer / split parsing error; this is a viewer ingestion issue, not proof that the downloadable archive is corrupt. Archive direct download was not completed in this run.
