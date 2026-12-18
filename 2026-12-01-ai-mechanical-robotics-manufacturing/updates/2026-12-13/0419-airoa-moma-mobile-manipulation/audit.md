# P269 / D480 — AIRoA MoMa 5k: fleet-scale real-robot mobile manipulation

Audit date: 2026-12-13 04:19 Asia/Shanghai
Decision: admit P269 and D480 as a restricted-access, non-redistributable research dataset. Do not mirror raw data or derived dataset fragments.

## Paper identity and dates
- Ryosuke Takanami et al., “AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training”.
- arXiv:2611.40310 v1; first submitted 2026-11-30. No journal/conference DOI verified in the primary record during this audit; cite the arXiv identifier rather than inventing a DOI.
- AIRoA announced on 2026-08-03 that the public release had occurred on 2026-07-31. Dataset release date is earlier than the paper date.
- Collection period reported in the dataset card: April 2025–January 2026.
- Dataset identifier: airoa-moma-5k; public card observed at revision 2681f22, labelled v3.0. Companion bucket describes original per-episode v2.1 representation. These are two layouts of the same release, not separate datasets.

## Dataset and units
- 1,184,259 successful Primitive-Action (PA) episodes; 180,905,084 frames; 5,025.1 recorded hours at 10 Hz.
- 425,518 reconstructed Short-Horizon Task (SHT) executions; 93 SHT templates; 531 defined PA labels, 358 observed PA labels.
- 44 physical Toyota Human Support Robot (HSR) units at five collection sites.
- LeRobot v3.0 packed layout, Parquet + AV1 video; approximately 4 TiB. Dataset card reports 13,318 files.
- Synchronized channels: head and hand RGB at 640×480; aligned release rate 10 Hz (native RGB 30 Hz, joint and wrist-wrench 100 Hz); 8-D joint state, 11-D relative action, end-effector poses, 6-axis wrist wrench history, commanded/measured servo position, velocity, effort/current/temperature.
- Public artifact is success-only. It is not the full raw pool: paper distinguishes 80,809 h / 56 robots / 8 sites raw pool, 15,952 h internal CPT collection, and 5,025 h public core. Do not conflate them.
- Public core has a long-tailed task distribution. Only 2.6% of reconstructed SHT executions contain their complete PA chain; reconstruct chains by execution ID and account for missing PAs.

## License, access and redistribution
- Hugging Face metadata identifies a custom airoa-public-dataset-terms agreement, not an OSI or Creative Commons license. Download is gated by acceptance of Japanese terms and provision of affiliation and intended-use fields.
- Terms dated 2026-07-31 grant revocable, non-exclusive, non-transferable, royalty-free permission for the user's own research and development only. They prohibit paid sale and prohibit redistribution of the original dataset, derived datasets and copies. Derived models are limited to the user's own R&D and may not be redistributed.
- This is an accessible official research resource but not freely redistributable. No raw subset, transformed sample, or dataset copy is included in this repository update.
- Model checkpoint and training source code have their own release pages/terms; do not assume dataset terms apply to code or model weights.

## Actual AI experiments
- Base model: π0.5 VLA (PaliGemma backbone with Gemma-2B language model and 300M action expert).
- Continual pre-training (CPT): 15,952 h internal collection, 250k updates, global batch 2,048, 64 NVIDIA H200 GPUs; flow-matching objective; language backbone frozen; action expert/head updated; LoRA rank 16, alpha 16 on each camera vision encoder; 11-D relative actions, horizon 16; RGB + proprioception only.
- The public 5,025 h release is not the exact CPT training corpus. The CPT collection is internal; recipe-level reproduction is possible but data-level reproduction of CPT is not.
- Released CPT checkpoint fine-tuned on five real-HSR downstream tasks, 14 PAs total: one bottle, two bottles, box, microwave, mug.
- CPT→FT: 60/70 PA-level trials successful (85.7%); direct fine-tuning from public π0.5: 35/42 (83.3%).
- This is not a controlled head-to-head comparison: CPT→FT uses 50k updates and five trials per PA, direct FT uses 200k updates and three trials per PA. Treat as two validation runs, not proof of a statistically significant gain.
- Each PA is evaluated independently from a designated initial state; reported result is PA-level execution, not full long-horizon SHT completion. Longer household sequences are qualitative examples.

## Split, leakage and generalization audit
- Dataset card/public core exposes train only; no official validation or test split was verified.
- Episode metadata preserve site, robot and execution IDs, enabling future held-out-site/robot/SHT evaluation, but those are researcher-created protocols, not supplied benchmark splits.
- Recommended leakage-resistant protocols: group by complete SHT execution UUID before any frame/window expansion; additionally hold out site and physical robot for transfer claims; hold out task templates for compositional generalization. Never randomly split frames or PA fragments from the same SHT execution across train/test.
- Success-only curation creates selection bias and excludes failed attempts; it cannot by itself support failure recovery or success-probability calibration without separate failure data.
- Single embodiment (Toyota HSR) limits cross-robot claims. Base motion uses relative increments; absolute base state/action is not supplied because wheel odometry was considered insufficiently accurate.

## Reproducibility
- Official dataset card and storage bucket provide download/inspection entry points; metadata can be inspected before the approximately 4 TiB payload.
- Official paper releases rebake conversion software, a π0.5 HSR checkpoint and training/fine-tuning source code. The public dataset and model are distinct artifacts.
- CPT compute recipe is specified, but exact internal training data are unavailable, so reproducing the CPT checkpoint from scratch is not possible from the public dataset alone.
- Fine-tuning trial counts and PA-level outcomes are reported; no statistical uncertainty interval or repeated independent random-seed evaluation is established in the cited summary.
- No binary data download, extraction, cleaning, or SHA-256 calculation was performed in this run. No hash is claimed.

## Registry decision
- P269: new paper/platform contribution.
- D480: new AIRoA MoMa 5k dataset release; custom research-only, no redistribution.
- Keep prior P246 / D460 DaP–SharpaDex record unchanged. DaP is already indexed; this run does not duplicate it.