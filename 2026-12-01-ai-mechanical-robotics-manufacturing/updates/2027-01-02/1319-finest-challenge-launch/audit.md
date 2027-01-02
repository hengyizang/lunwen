# 2027-01-02 13:19 Shanghai — FINEST Challenge launch and release-status update

## Decision

This is a substantive status update to the existing FINEST candidate already audited in the repository on 2026-12-12. It is **not a new paper or dataset**, so no P/D identifier is created. The newly verified event is the official public launch of the FINEST Robotic Insertion Challenge on 2027-01-01. The starter data package is still marked “Coming soon” on the official challenge page; therefore the challenge launch must not be described as a completed public dataset release.

## Paper chronology and experiment

- Paper: Pengwei Zhang et al., *FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback*.
- arXiv: 2612.04960v1, first submitted 2026-12-03; the v1 date is the paper's first public date. No journal DOI was verified; the arXiv-issued DOI is 10.48550/arXiv.2612.04960.
- Official paper/project page and docs: https://awilekong.github.io/FINEST-Paper/ and https://awilekong.github.io/FINEST/
- Benchmark: ten insertion tasks (five peg-in-hole shapes, USB-A, Type-C, charger, gear meshing, peg-gear assembly), with configurable geometry, pose, friction and clearance.
- Demonstration corpus: 7,500 successful simulation trajectories, 5,032,287 trajectory steps. Per task: 1,000 for each of five peg-in-hole tasks and 500 for each of the remaining five tasks.
- Actual policy experiments: ACT, Diffusion Policy, pi_0.5, ViTacFormer and Reactive Diffusion Policy. For 0.5 mm per-side clearance, 100 demonstrations/task/regime, three training seeds and 100 evaluation rollouts/seed: direct demonstrations yield macro success 10.3–15.5%; exploratory demonstrations 68.1–77.7%.
- Real robot: Flexiv Rizon 4s, Triangle / Type-C / Peg-Gear, 20 trials per task and condition. Average success: direct/no force-torque 16.7%; direct/force-torque 23.3%; exploratory/no force-torque 51.7%; exploratory/force-torque 66.7%.
- Scope caveat: the paper's reported policy evaluations isolate the insertion stage and start with the part already grasped above its target. Do not describe these numbers as complete grasp-to-assembly success. Simulated and physical trials must remain separately labelled.

## 2027-01-01 challenge launch — new official status

The official challenge page now identifies 2027-01-01 as its public launch and gives a staged 2027 schedule:
- Development evaluation 1: 2027-01-31.
- Development evaluation 2: 2027-02-14.
- Final system submission: 2027-02-28.
- Final ranking and verification: 2027-03-15.
- Competition days: 2027-06-15 to 2027-06-17 (IJCNN 2027).

The challenge is simulation-only; no physical robot is required for competition evaluation. It evaluates ten tasks and uses a shared observation interface. The five peg-in-hole tasks are scored at 0.5, 0.1 and 0.05 mm per-side clearances, weighted 20%, 30% and 50%. The separate 0.01 mm extreme-precision evaluation does not affect the official score or ranking. Final evaluation instances and random seeds are private; published ranges for initial pose and friction are used for stress testing. The page explicitly notes that held-out test instances are not guaranteed to lie outside every team's training distribution.

The starter resources are described as including the 7,500 successful trajectories, environments, assets and collection metadata. However, the official resource section currently labels both “Dataset” and “Starter kit” as “Coming soon”; release links are not yet present. The page says a frozen evaluation configuration will be published before launch, while the currently listed code and docs links are separate from the not-yet-linked starter package.

## License and reproducibility status

- No explicit license for the 7,500 demonstration corpus or complete challenge task/data package was verified on the official challenge page during this check. Do not infer a data license from the paper's arXiv metadata or from code availability.
- Official docs now expose installation, runtime paths, data/checkpoint contracts, backend support and validation records. CPU/SB3 and GPU/MJLab are both documented; backend-specific checkpoints are not interchangeable.
- The official docs report software validation and smoke runs, but these are not a substitute for a full independent reproduction of the reported policy benchmark. In particular, the documented pi_0.5 checks include architecture/runtime smoke tests and do not establish full pretrained fine-tuning reproduction.
- Dataset access, immutable archive/version identifier, exact file sizes, dataset license, per-episode hashes and complete public train/development manifests remain to be verified when the starter kit is actually released.
- The official challenge uses public training/development manifests separate from a private final-test manifest. Final test seeds/instances are hidden. This is useful benchmark governance, but public test labels or data should not be assumed.

## Other current screening

A separate recent CNC study, Ribeiro et al., *Benchmarking of Unsupervised Anomaly Detection Algorithms for Vibration-Based Condition Monitoring of Industrial CNC Machines*, was published 2026-12-20, DOI 10.3390/machines14121518. It compares 13 unsupervised methods on three normal-only acquisition sessions from one industrial stone-cutting CNC spindle at 50 kHz (4,740,002; 3,750,000; and 2,000,000 samples). The article explicitly says there are no labelled fault/anomaly data and therefore it does not assess detection accuracy or identification of specific failure conditions. Its Data Availability Statement says original contributions are included in the article and further inquiries should go to the corresponding author; no independently downloadable raw dataset package was verified. This is useful methods evidence, but it does not pass the present raw-data access gate and must not be presented as a public fault benchmark.

ME-AD was rechecked and is already covered by the existing PR #379 / dataset audit. Zenodo v1 record 10.5281/zenodo.20817531 (2026-06-23) remains the accessible record with CC BY-SA 4.0 and ~17,000 cycles; MERL's download page still points to 10.5281/zenodo.20817530. This is not a new dataset or new release and is not duplicated here.

## Inclusion decision and next verification trigger

- FINEST remains a high-priority candidate/watch item, not a newly promoted formal data entry in this batch.
- No new P/D identifiers.
- Do not download, mirror, or redistribute FINEST demonstrations until the official starter package is live and its data license and version are explicit.
- Recheck after the official Dataset/Starter kit links become available; capture archive version, manifest separation, file sizes and checksums before considering a formal data entry.
- No source data was downloaded, extracted, cleaned or hashed in this batch.
- No independent subagents were launched in this run; no parallel-agent execution is claimed.
