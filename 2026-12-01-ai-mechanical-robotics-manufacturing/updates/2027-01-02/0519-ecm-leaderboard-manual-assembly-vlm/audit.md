# 2027-01-02 05:19 CST — ECM 2027 leaderboard and industrial manual-assembly VLM follow-up

## Scope and decision

This is a dated follow-up audit, not a new P/D dataset registration. The official Singapore Embodied AI Challenge for Manufacturing (ECM) leaderboard was refreshed on 2027-01-02 and now lists 142 teams; the top five listed entries all completed 20/20 episodes for 260/260 points. This is a meaningful benchmark-status update. The challenge page describes the task and public scoreboard, but this audit did not establish a downloadable raw training dataset, immutable dataset release, or redistribution licence. Therefore no D identifier is assigned and no data are mirrored.

A separate recent peer-reviewed paper evaluates Gemini Robotics-ER 1.5 on an industrial manual-assembly video corpus. It is a useful new paper candidate, but the primary source corpus identity, accessible raw video package, version, and licence were not sufficiently established in this run; therefore no P/D identifier is assigned.

## A. Singapore Embodied AI Challenge for Manufacturing (ECM 2027)

### Primary-source facts checked 2027-01-02

Official National Robotics Programme challenge page:
https://nrp.gov.sg/SGEAIchallenge/

- Page explicitly says the simulation leaderboard was updated 2027-01-02.
- The top five listed submissions (ECM-493, ECM-183, ECM-001, ECM-496, ECM-326) each report 260/260 points and 20/20 episodes; completion times range from 15.0 to 20.4 seconds.
- The page links to the complete 142-team leaderboard and subtask results.
- Simulation phase: 2026-10-01 to 2026-12-30; submission deadline 2026-12-30 12:00 SGT.
- On-site real-world finals scheduled 2027-03-20 in Singapore.
- Organisers: NTU, A*STAR and National Robotics Programme; Micron Technology is title sponsor.
- The six-stage semiconductor chamber preventive-maintenance task comprises opening the chamber, removing the old disk, placing it in a box, wiping the chamber, installing a replacement disk and closing the lid.

### Evaluation interpretation

The official top-five result is an aggregate challenge score over 20 episodes, not proof of generalisation to unseen hardware or a real factory. The official page describes a planned on-site real-world final, so simulation leaderboard scores must not be represented as physical deployment results. Team identities are anonymised codes; no model architecture or training dataset is disclosed in the leaderboard itself.

The challenge page does not expose a dataset version, raw episode count for training, downloadable sensor/trajectory payload, data licence, train/validation/test manifest, or per-team uncertainty estimates. The leaderboard is therefore recorded as a public benchmark update, not a reusable open dataset.

## B. Industrial manual assembly VLM paper

Sabetta et al., “Evaluating Vision–Language Models capabilities for object, tool and action recognition in industrial manual assembly process: the case of Gemini Robotics-ER 1.5,” IEEE Access 14 (2026), pp. 166819–166848. DOI: 10.1109/ACCESS.2026.3747249.

- IEEE PDF states received 2026-10-15, accepted 2026-10-21, publication date 2026-10-26, current version 2026-11-03.
- TU Delft repository identifies the final published version as CC BY.
- One VLM (Gemini Robotics-ER 1.5) is evaluated on four assembly procedures from the Human Action Video Dataset, each with three viewpoints.
- Frame-level recognition covers tools, objects and actions, comparing separate and unified prompts. Paired moving-block bootstrap reports improved aggregate tool recognition, a smaller action gain and no robust object gain.
- Full-video evaluation uses correct-procedure, incorrect-procedure and free-description prompts. With the correct reference procedure, the model describes at least part of an average 68.0% of annotated assembly phases; it rejects all 12 incorrect procedures but does not identify every discrepancy.
- The authors explicitly do not claim reliable autonomous compliance verification; human validation remains necessary.

### Limits and leakage / evaluation cautions

This is an exploratory single-model case study, not a broad multi-model benchmark. Four procedures and three views per procedure are a small scope. Frame-level samples from the same videos are temporally dependent; treating individual frames as independent test examples would overstate effective sample size. The paired moving-block bootstrap is more appropriate than an iid frame bootstrap, but the paper's reported findings should not be generalised beyond the tested procedures and viewpoints.

The cited Human Action Video Dataset is not sufficiently identified in the paper's public-facing metadata to safely equate it with a similarly named generic human-action corpus. No raw source archive, immutable dataset revision, item-level count, or source-data licence was confirmed here. The paper's CC BY licence applies to the article, not automatically to the underlying video dataset. No videos were downloaded or redistributed.

## C. Existing PRISM record — duplicate prevention

PRISM (arXiv:2608.17962; first submitted 2026-08-18) is already represented in existing repository PRs, including the P254/D471 registration and subsequent follow-ups. This run rechecked the primary paper and author release page:
- >5,000 robot trajectories and paired human demonstrations;
- >45 hours, 25+ industrial tasks, approximately 27 million images;
- 2–4 RGB-D views, robot proprioception, 6-DoF force/torque at 100 Hz, visuotactile images for a subset;
- ModelScope currently displays Apache-2.0 and 53.02 GB, updated 2026-09-29;
- paper trains ACT, Diffusion Policy and pi_0 on full-dataset pretraining followed by task-specific fine-tuning, then evaluates three tasks on a real bimanual Realman robot, 20 episodes per configuration.

The paper's table reports (100 vs 200 task-specific demos) ACT 5/10%, 30/45%, 15/25%; DP 0/5%, 25/50%, 10/25%; pi_0 10/20%, 65/80%, 50/75% for electronic plug/unplug, caliper packaging and conveyor sorting respectively. Dataset pretraining and teleoperation-source ablations are also reported. This confirms a real AI experiment, but is not a new release and must not create another P/D identifier.

The paper describes changing backgrounds, placements and poses across sessions, but the accessible text does not establish a fixed, independent cross-session or cross-embodiment test manifest. The 20-episode repeated evaluations are modest. The ModelScope card is the currently visible public licence/size evidence; immutable revision and complete upstream asset provenance still merit separate verification. No PRISM payload was downloaded or checksummed in this run.

## D. No new formal registration

No new P/D identifiers, no core-index edits and no raw data redistribution. The only repository addition from this run is this dated evidence update and its source register.
