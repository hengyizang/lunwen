# PAMM — 2026-12-18 PhyAgentOS benchmark integration update

## What changed
The authors' PAMM project page now records a dated 2026-12-18 announcement: the PAMM benchmark is live on PhyAgentOS and can be run through the `pamm` skill. This is an execution/distribution integration update to the already tracked PAMM paper and datasets, not a new paper, dataset version, or new P/D identity.

## Evidence and scope
- PAMM paper: arXiv:2612.02116 v1, first submitted 2026-12-01 UTC.
- Existing benchmark/data scope remains: 2,284 RoboCasa simulation trajectories; 402 Unitree G1D VR training demonstrations (1.09M frames); 80 physical evaluation trials; 234 simulation test tasks (161 seen and 73 unseen kitchens).
- The PAMM project page reports Flow-SDE PPO adapting mixed-preference π0.5/M: Safety preference compliance rises 8.62% to 76.04%; independent subgoal success rises to 48.33%–56.50% across the four preferences. These are paper/project-reported outcomes, not evidence that the new PhyAgentOS adapter itself reproduces them.
- PhyAgentOS-core is publicly documented with MIT licensing and v1.2.0 release information. The PAMM page points to the PhyAgentOS integration, but no independently versioned PAMM skill package, frozen benchmark commit, execution logs, or separate adapter license was established in this audit.

## Reproducibility and leakage
- Treat the integration as a new runner/interface, not as a changed benchmark protocol, unless a pinned skill revision documents otherwise.
- Freeze the PAMM task/layout manifests, policy/checkpoint hashes, simulator and asset versions, and PhyAgentOS skill commit.
- Preserve episode/layout grouping. PAMM augmentation derives variants from source layouts; random frame splits would leak layout and trajectory information.
- Physical performance must be reported per independent trial, not per frame/video. The 402 VR demonstrations are training data, not a held-out real-world test set.
- Do not transfer the project's aggregate physical evaluation conclusions to the new runner without an independently logged rerun.

## Data and licensing
No dataset version or raw data release is announced on 2026-12-18. Existing HF cards separately label the Franka simulation and Unitree G1D real-world training data as MIT; simulator assets and physical evaluation media remain separate licensing scopes. No data were downloaded, extracted, transformed, or redistributed in this update; no checksum is claimed.

## Decision
Append this as a dated update to the existing PAMM record. Do not assign another P/D identifier or duplicate D502.
