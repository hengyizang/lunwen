# ContactBench 1.0 — release and experiment audit
Audit date: 2026-12-29 (Asia/Shanghai)

## Decision
High-quality robotics benchmark candidate; record as a substantive official asset-release/update, but do not assign a permanent P/D identifier while concurrent PRs #426–#428 remain open and contain conflicting proposed numbering.

## Primary research
Jingyi Xiang, Yixuan Wang, Jeannette Bohg, Wenzhen Yuan, “ContactBench 1.0: A Benchmark for Everyday Contact-Rich Robotic Manipulation,” arXiv:2610.24512 v1, first submitted 2026-10-17. DOI: 10.48550/arXiv.2610.24512 (arXiv DOI, not journal DOI).
Paper: https://arxiv.org/abs/2610.24512
Author project: https://jingyi-xiang.github.io/contactbench/

## Benchmark and data/asset release
- 36 reference manipulation tasks across eight contact-rich skill families.
- More than 40 physical 3D-printable assets, with corresponding force-realistic simulation models.
- Official printable asset archive: 43 MB STL ZIP; asset page updated 2026-11-04 with Bambu Lab 3MF files, print settings and assembly hardware; corrected wrong STL files for bottle 1 (three revisions).
- Asset formats: STL for general printers; 3MF for Bambu Studio.
- Reproduction materials: PLA, M3 screws; stated print guidance includes 0.2 mm layer height, three wall loops, 5 top/bottom layers and 20% cubic infill for most parts.
- Official simulation is based on NVIDIA Newton; includes teleoperation and GelSight Mini tactile simulation.
- Software license: MIT is stated in the official simulation repository. Third-party files retain their own licenses; robot description is downloaded at runtime. Do not blanket-apply MIT to third-party assets or physical hardware.

## Actual AI experiments
The paper evaluates four learned policies on six real-world tasks using a customized UMI handheld gripper:
- Vision-only: Diffusion Policy (DP), pi0.5.
- Visual-tactile: Reactive Diffusion Policy (RDP), Foundation Tactile Policy (FTP-1).
- 30 evaluation episodes per task/policy where evaluated.
Reported success counts (successes / 30):
- Thread nut onto screw: DP 8, RDP 0, pi0.5 14, FTP-1 14.
- Tighten screw with Allen key: DP 0, RDP 0, pi0.5 17, FTP-1 3.
- Plug in charger: DP 2, RDP 4, pi0.5 6, FTP-1 4.
- Turn doorknob: DP 30, RDP 29, pi0.5 30, FTP-1 29.
- Retrieve utensil from bin: DP 0, pi0.5 16; RDP/FTP-1 not evaluated.
- Pick up card: DP 14, pi0.5 2; RDP/FTP-1 not evaluated.
Best policy-task success is 56.7%; tactile augmentation does not systematically improve results. Excessive peak wrist forces (>40 N) remain common; e.g. DP exceeds this threshold in 97% of utensil retrieval episodes and 80% of charger insertion episodes.

## Release chronology and version caution
- Paper first submitted 2026-10-17 (v1).
- Official asset page reports a separate update on 2026-11-04: added Bambu 3MF files, print settings and assembly hardware; corrected bottle 1 STL files (three revisions).
- Do not treat the asset update date as the paper publication date.
- No immutable asset archive checksum or tagged semantic version was verified in this audit. Record the repository commit/archive hash before any future reproduction.

## Evaluation protocol and leakage/generalization risks
- Success counts are episodes, not independent objects or independent labs.
- Six-task learned-policy evaluation is not equivalent to all 36 tasks being learned-policy tested.
- Benchmark deliberately includes visually indistinguishable behavioral variants (e.g. different spring resistance); vision-only systems may not observe the causal change.
- The paper does not provide a canonical train/validation/test manifest or cross-task held-out split in the inspected materials. Do not randomly split frames or windows; split by full episode, task configuration and asset variant.
- The 40 N force threshold is a diagnostic threshold, not a universal safety certification.
- Simulation and physical asset correspondence is useful for sim-to-real research, but no claim of solved sim-to-real transfer is made here.

## Download/re-distribution status
The official asset page offers a 43 MB STL archive and separate 3MF files. This audit did not download, extract, clean or mirror those files, and therefore did not compute local SHA-256 checksums. The MIT statement applies to the simulation software repository; inspect each asset's provenance and THIRD_PARTY_NOTICES before redistributing the archive. No binary assets are included in this repository update.
