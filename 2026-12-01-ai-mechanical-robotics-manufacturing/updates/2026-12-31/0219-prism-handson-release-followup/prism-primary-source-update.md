# PRISM: primary-source experiment and public dataset update

Audit time: 2026-12-31 02:19 Asia/Shanghai

## Identity and dates
- Paper: Tengbo Yu et al., “PRISM: Precision and Contact-Rich Real-World Industrial Skill Dataset with Multimodal Sensing”.
- arXiv: 2608.17962v1; first public 2026-08-18.
- IROS 2026 paper PDF identifies conference dates as 2026-09-27 to 2026-10-01. Do not treat conference dates as dataset upload date.
- Author project page: https://tengbo-yu.github.io/PRISM/
- Dataset page: https://www.modelscope.cn/datasets/Turboyuuuu/PRISM

## Dataset release metadata
The live ModelScope listing reports:
- repository: Turboyuuuu/PRISM
- licence label: Apache License 2.0
- size: 53.02 GB
- updated: 2026-09-29
- 25+ industrial manipulation tasks
- 5,000+ robot trajectories and 5,000+ paired human demonstrations
- 45+ hours and approximately 27 million images
- synchronized multi-view RGB-D, six-axis force/torque, robot state, tactile for a subset, and proprioception.

These are listing/card-level figures. The inspected public listing did not provide a fully reconciled immutable manifest, exact per-task episode counts, or participant/session split. The repository-level Apache-2.0 label is recorded as the currently declared dataset licence; embedded third-party asset provenance should still be checked before redistributing extracted subsets.

## Actual AI experiments (verified in full paper)
The paper's Section IV trains ACT, Diffusion Policy (DP), and pi_0 on a bimanual Realman robot. It uses a two-stage setup: pretraining on the full 5,000-demonstration PRISM dataset, followed by task-specific fine-tuning. The three physical tasks are electronic component plug/unplug, vernier-caliper packaging, and conveyor sorting. Each configuration is evaluated over 20 real-robot trials.

With 200 task demonstrations, reported success rates are:
- ACT: 10%, 45%, 25%
- DP: 5%, 50%, 25%
- pi_0: 20%, 80%, 75%

With full-dataset pretraining and 200 task demonstrations:
- ACT: 10%, 55%, 30%
- DP: 10%, 55%, 20%
- pi_0: 25%, 85%, 85%

The paper also compares VR and exoskeleton-collected demonstrations; exoskeleton data yields higher reported success across the three tasks. Source PDF: https://rasevents.org/uploads/documents/pdfviewer/9d/30/234032-1531.pdf (Sections IV, Tables IV–VI).

## Split and leakage/reproducibility caveats
- The paper reports 20 trials per configuration, but the inspected text does not establish that these are participant-, session-, or collection-day-disjoint from all training data.
- Full-dataset pretraining uses all 5,000 demonstrations before task-specific fine-tuning. Task overlap and same-session leakage must therefore be considered; do not describe these numbers as clean cross-session generalization.
- Tactile is included only for a subset of episodes; do not imply every trajectory has tactile.
- Paper states LeRobot v3.0 conversion and official baseline configurations; exact frozen dataset revision, immutable episode manifest, and a complete split manifest were not confirmed in this audit.

## Disposition
Retain as candidate pending session-level split and asset-provenance verification. This is an update to existing PR #450, not a duplicate record. No P/D identifier assigned here. No raw data downloaded, extracted, cleaned, mirrored, or checksummed in this run.
