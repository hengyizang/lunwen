# P266 / D477 — Vänersborg Bridge PINN fatigue-damage monitoring

Audit date: 2026-12-20 (Asia/Shanghai)

## Decision
Add P266 as a real-world structural-health-monitoring / mechanical fatigue case and D477 as the underlying public bridge monitoring dataset. The dataset predates the 2026 paper; dates are deliberately separated. This is one verified bridge damage event, not evidence of cross-bridge generalization.

## Paper
Arslan Qayyum Khan, Ali Raza, Amorn Pimanmas, “Physics-informed neural networks for early-warning fatigue damage detection and localization in a steel railway bridge using sparse ambient monitoring data,” *Intelligent Transportation Infrastructure*, Volume 5 (2026), article liag010. DOI: https://doi.org/10.1093/iti/liag010. Publisher states published 2026-08-22; corrected/typeset 2026-09-29. Do not treat issue/volume metadata as a later first-publication date.

## Actual AI experiment
A two-stage PINN embeds the Euler–Bernoulli beam equation and strain–stiffness constitutive relation to identify a spatial flexural-stiffness field EI(x) from sparse strain measurements. Stage 1 fits the healthy baseline jointly on five healthy files for 2,000 epochs (Adam, initial LR 3e-3); Stage 2 warm-starts and re-optimizes each of 56 recordings for 500 epochs (LR 1e-2). Python 3 / PyTorch; CPU-only; paper reports processing all 56 files in about 152 seconds.

The field record contains 56 ambient recordings over 19 days (2023-02-20 to 2023-03-11), each about 49,834 samples at 200 Hz. The PINN uses three strain gauges (SG9–SG11); A5 accelerometer provides corroborating crack-propagation evidence; air temperature is used for compensation. The full monitoring system has 30 channels.

Reported results:
- Temperature-corrected SG10 control chart first crossed the 2-sigma warning threshold on 2023-02-22, 15 days before the in-service system detected the crack event on 2023-03-09.
- Persistence rule: F1=1.00, zero false positives and zero false negatives across 56 files (5 healthy, 51 non-healthy/damage-phase files).
- Instantaneous per-file rule: F1=0.83, recall=0.71, zero false positives.
- PINN stiffness reduction localized near x≈41 m / SG10; inferred mean damage index 31.4% during 42-file progression and 52.1% in two pre-crack files.
- The paper explicitly clarifies that the 15-day warning comes from temperature-corrected strain plus a conventional control chart; the PINN contributes physically constrained spatial localization and severity, not the early-warning onset itself.

## Dataset D477
Leander et al. (2023), “Dataset from structural health monitoring of a steel bridge in Sweden,” Zenodo v1, published 2023-08-30, DOI https://doi.org/10.5281/zenodo.8300495. Zenodo record last modified 2026-11-25; no newer version is indicated in the indexed record. Public archive: 551.7 MB, one ZIP (DiB.zip), MD5 reported by Zenodo: 4235a9755b301b193f61a1183ef1b21b. License: CC BY 4.0. Dataset describes 64 bridge-opening events with acceleration, strain, inclination and weather data, including before/during/after a verified fracture. The 2026 paper's analyzed subset is 56 ambient recordings; do not conflate 64 opening events with 56 ambient files.

## Split / leakage / reproducibility audit
This is a single-asset longitudinal case study. The 56 recordings are time-ordered phases from the same bridge and same damage episode, not independent bridges or independent specimens. The paper uses five healthy recordings to calibrate temperature compensation and the Stage-1 baseline, then processes all 56 recordings. The persistence detector is evaluated on the same finite event sequence used to define the event phases; it is not an independent prospective test. Do not report 56 files as 56 independent structures or claim external generalization.

The paper provides equations, optimizer, epoch counts, loss weights, sensors and preprocessing details, but its analysis code is available from the corresponding author on reasonable request rather than a public repository. Therefore computational reproducibility is partial, not turnkey. The original dataset is public and licensed CC BY 4.0; the paper's code availability limitation is retained explicitly.

## Scope
Mechanical fatigue / structural health monitoring / physics-informed learning. Useful as a rare real in-service verified fatigue-crack case and a reproducible baseline specification, but not a benchmark for multi-bridge generalization. No raw data mirrored in this delivery.
