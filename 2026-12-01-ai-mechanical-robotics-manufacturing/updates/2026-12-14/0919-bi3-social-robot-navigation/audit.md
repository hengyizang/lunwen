# P278 / D488 — Bi³ social robot navigation dataset and HMP-controlled robot study

Audit date: 2026-12-14 (Asia/Shanghai)

## Admission decision

Admit P278/D488. The paper reports a real, controlled, two-site human–robot navigation experiment in which five navigation controllers are deployed on two physical robot platforms. One controller uses a trained transformer human-motion predictor (HST), so this is not merely an untested raw-data deposit. The dataset is directly downloadable from Zenodo, has a fixed v1 record and an explicit CC BY-SA 4.0 licence.

## Paper identity and chronology

- Andrew Stratton, Phani Teja Singamaneni, Pranav Goyal, Rachid Alami, Christoforos Mavrogiannis.
- “Bi³: A Biplatform, Bicultural, Biperson Dataset for Social Robot Navigation.”
- arXiv:2605.06863 v1, submitted 2026-05-07 19:05:37 UTC; arXiv-issued DOI 10.48550/arXiv.2605.06863.
- The paper lists ICRA 2026. Do not confuse the paper's first-public date (7 May) with the later Zenodo data publication date (1 Dec 2026).
- Dataset: Zenodo record 24715011, version v1, published 2026-12-01; DOI 10.5281/zenodo.24715011.

## Dataset D488

Official source: https://zenodo.org/records/24715011

- Version: v1.
- Publication date: 2026-12-01.
- Total archive: Bi3.zip, 41.7 GB.
- Companion README: Bi3_README.pdf, 368.8 kB.
- Archive MD5 displayed by Zenodo: a1eb255293f26f390fe336ec20f42030 (publisher-provided metadata; not independently recomputed).
- README MD5 displayed by Zenodo: d02b51b059216de0a9452646fcb1659c.
- Licence: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
- Experimental unit: 37 experiments (17 University of Michigan, 20 LAAS-CNRS), 74 participants, approximately 10.5 hours of synchronized human/robot ground-truth motion tracks and RGB video. Two robot embodiments: Hello Robot Stretch and Willow Garage PR2.
- Each experiment involved two participants completing five trials, one per human-motion-prediction (HMP) condition. Dataset includes motion-capture transforms, video, robot goal/velocity commands, HMP outputs, workspace/task metadata, and user impressions.
- User feedback: 285 survey responses and 78 free-text comments from 57 participants.
- Zenodo record identifies the data as identical to the authors' Fluent Robotics download collection; use the Zenodo versioned record as the archival citation.

## Actual AI/controller experiment

The paper instantiates a model-predictive-control (MPC) social navigation system with five HMP/controller conditions:

1. No Prediction (NP).
2. Static human obstacles (ST).
3. Constant Velocity (CV).
4. Human Scene Transformer (HST), a transformer-based generative human-motion predictor.
5. CoHAN, a joint human/robot trajectory planner.

The HST checkpoint was trained on the ZARA1 portion of ETH/UCY, not on Bi³. It produces 20 prediction modes; the most likely mode is used. All HMP methods use an 8-step history and 12-step prediction horizon at 0.4 s per step. The MPC uses GPU-parallelized MPPI with 2,000 trajectory samples. Robot maximum speed is capped at 0.3 m/s.

This is an actual physical-robot evaluation of a trained AI motion predictor inside a navigation controller, not a claim that the dataset paper trains a new model on Bi³. The paper compares robot motion metrics by controller and site: minimum human–robot distance, acceleration, velocity, and path efficiency. It also compares the human-motion diversity and participant impressions induced by the different controller conditions. It is primarily a real-world data-collection and closed-loop controller study, not a benchmark reporting standard HMP ADE/FDE on a Bi³ train/test split.

## Split, confounding and leakage audit

- There is no conventional machine-learning train/validation/test split in the dataset paper. The five conditions are experimental controller conditions, not ML data partitions.
- HST is pretrained on ETH/UCY ZARA1; the authors do not claim to train HST on Bi³.
- The 37 experiments are clustered by site, platform, and participant pairs. The larger PR2 at LAAS and smaller Stretch at Michigan differ substantially in mass and dimensions; site, platform, and cultural context are partly confounded. Do not interpret raw between-site differences as a pure cultural effect or a pure embodiment effect.
- Each participant pair experiences all five conditions, with balanced Latin-square ordering. Repeated trials from the same pair are not independent samples. Statistical analyses should cluster/resample by experiment or participant pair, not by individual time step.
- Motion tracks at 120 Hz and video at 30 Hz (top-down) / 15 Hz (Stretch egocentric) are temporally correlated. Never randomly split frames across train/test.
- The dataset is small in independent experiment count (37), despite 10.5 hours of high-frequency tracks. Duration and frame count must not be mistaken for independent human/robot encounters.
- HST's use of a single most-likely prediction mode suppresses multimodal uncertainty; this is not a full probabilistic downstream policy comparison.
- The experiment assumes perfect observation of human states for the navigation system. This is not an end-to-end onboard perception benchmark.
- The study's robot motion metrics are proxies for safety/social compliance; they do not establish industrial certification or production-line safety.

## Reproducibility and coverage

The paper specifies HMP history/horizon, timestep, HST source checkpoint dataset, MPPI sample count, robot speed cap, platforms, ROS versions (ROS2 Stretch; ROS1 PR2 with bridges), and collection procedure. Zenodo supplies a README and full data archive.

Not verified in this run:
- exact archive internal file manifest and per-file SHA-256;
- availability of a fully pinned software/container environment;
- independent rerun of HST/CoHAN controllers;
- whether every upstream software/model component has a licence compatible with redistribution.

The dataset licence covers the deposited dataset as stated by Zenodo; it does not automatically relicense ETH/UCY, HST weights, ROS dependencies, robot software, or third-party components.

## Acquisition and redistribution status

The Zenodo metadata and licence were inspected. Download of the 368.8 kB README PDF was attempted but failed in the execution environment; the 41.7 GB archive was not downloaded. Consequently no data was extracted, cleaned, mirrored, or locally hashed. No claim of SHA-256 verification is made. The Zenodo-published MD5 values are recorded only as source metadata.

## Research value

Useful for AI × robotics and AI × mechatronics work on:
- transformer-based human-motion prediction in close-quarters navigation;
- robot embodiment and social navigation;
- human-aware MPC and model-predictive interaction;
- site-/population-shift analysis;
- multimodal trajectory and human-impression modeling.

Recommended follow-up: evaluate HST and newer HMP models with leave-one-site-out and participant-pair-grouped protocols; report both prediction metrics and closed-loop collision/proxemics outcomes; separate platform and site effects.
