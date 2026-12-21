# P311 / D510 — Temporal visuo-tactile learning for dexterous grasp stability

## Decision
**Include P311 and D510.** This is a real-robot study with an accessible, separately deposited multimodal raw dataset and a reproducible evaluation protocol. Do not mirror or redistribute the raw data: the dataset licence is CC BY-NC-ND 4.0. No transformed subset is redistributed in this batch.

## Publication and dataset chronology
- Paper: Ken Nakahara, Aleksei Buvailik, Prokhor Kotov, Roberto Calandra, “Temporal Visuo-Tactile Learning for Dexterous Grasp Stability,” arXiv:2610.10283 v1, first submitted 2026-10-07 (UTC). No journal DOI or peer-reviewed version verified in this audit.
- Dataset: OPARA item “Temporal Visuo-Tactile Learning for Dexterous Grasp Stability,” DOI 10.25532/OPARA-1588, deposited 2026-10-08 by Technische Universität Dresden. This is a dataset deposit date, not the paper's first-public date.
- Official OPARA file listing exposes archive_listing.txt plus data01.zip through data19.zip. The 19 listed ZIP sizes sum to 953.11 GB (decimal GB, calculated from the displayed per-file values); do not describe this as an exact byte count or claim a downloaded local copy.

## Physical system and data
- Collection robot: xArm7, 7 DoF; four-finger, 16-DoF Tilburg Hand; one Digit 360 sensor on each fingertip; external RealSense D435i RGB-D camera.
- 10,000 grasp trials across 200 everyday objects. Trial label is stable if the object is lifted 100 mm and held for 3 seconds without dropping. Dataset is nearly balanced: 47.1% stable, 52.9% unstable.
- Continuous asynchronous streams: external RGB 640×480 at 30 Hz; tactile images 690×690 at 30 Hz; hand joint angles and 6-D end-effector pose; stereo audio at 48 kHz; per-finger 3-axis acceleration and pressure; commanded arm/hand actions and phase annotations. Streams require timestamp-based resampling; they are not inherently synchronous.
- Full-grasp records include reaching, closure, lift, post-lift outcome and reset, not only the 3-second pre-lift model window.
- Dataset access: OPARA DOI 10.25532/OPARA-1588. File-level inventory is visible on the official OPARA record. No immutable numbered dataset version was exposed in the inspected listing.

## AI method and verified experiments
- Model: temporal multimodal neural network. VideoMAEv2-Base encodes 16-frame external RGB and tactile-camera clips; Transformer sequence branches encode proprioception and remaining tactile streams; modality/finger/time fusion and an MLP predict stable-grasp probability.
- Training details in paper: 100 epochs, AdamW, batch size 4, initial LR 1e-6, weight decay 1e-4, cosine schedule with 0.03 warmup ratio.
- Offline protocol: 5-fold object-disjoint cross-validation across 10,000 trials; every trial for a held-out object is excluded from training. Mean accuracy: vision+proprioception+touch 83.55%; removing touch gives 79.56% (−3.99 percentage points). Touch-only 82.64%; vision+touch 83.52%. Static ResNet-50+MLP baseline 79.79%; temporal ResNet-Transformer 81.42%; VideoMAEv2 temporal model 83.55%.
- Online real-robot test: 20 objects excluded from the 200 training objects; 10 executed lifts per object and policy. Tactile gate 164/200 = 82.0% success among executed lifts; non-tactile gate 143/200 = 71.5%, +10.5 pp. Object-cluster bootstrap 95% CIs and paired object-level tests are reported; p=0.003 for tactile vs non-tactile.
- Important denominator: the model may abstain and regrasp, with up to five regrasp attempts. When no-lift abstentions count as episode failures, pooled episode success is 59.2% tactile vs 54.8% non-tactile. Report both metrics; do not present 82% as unconditional episode success.

## Split, leakage and validity audit
- Offline CV is object-disjoint, a meaningful generalization test to unseen object instances. It is not a subject split; objects are the grouping unit.
- The online 20-object evaluation is separately object-disjoint from the 200-object training set.
- Each trial's pre-lift window ends before lift onset, so the prediction input excludes post-lift label evidence. Labels are automatically generated from post-lift object height, with some manual corrections.
- Asynchronous sensor streams must be resampled using timestamps and phase boundaries; naive row alignment can corrupt cross-modal timing.
- Online policy uses a fixed 0.95 threshold, chosen empirically before test, and can abstain. The denominator distinction above is essential.
- Generalization is limited to this hand/sensor/robot setup and tested object set; it is not evidence of cross-hand or cross-sensor transfer. The three heaviest objects remained difficult (reported success around 40–60%).
- The paper's 10,000 trials and 200 objects are not 10,000 independent object identities. For uncertainty, object-cluster inference is more appropriate than treating trials as independent.

## Licence, reproducibility and redistribution
- Dataset: CC BY-NC-ND 4.0, as stated in the authors' official repository licence table. Non-commercial use only; no redistribution of modified/derived dataset material under this licence. Do not package extracted clips, frames or resampled subsets in this repository.
- Python visualisation/resampling code: MIT. The repository does not contain model training code or trained weights; the paper provides architecture, preprocessing and training details, so an implementation can be reconstructed but this is not turnkey reproduction.
- No source files were downloaded, extracted, cleaned or mirrored in this run. No local SHA-256 is claimed. The file sizes above are the OPARA listing values, not locally measured hashes.
- Reproduction should preserve object-disjoint folds and the online unseen-object protocol; report trial-level and object-cluster uncertainty, and keep abstentions explicit.

## Official sources
See sources.md.