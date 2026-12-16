# Candidate audit — AP-SysID / VIP-Bench (not admitted to main list)

Audit date: 2026-12-17 (Asia/Shanghai)

## Identity
Weixing Chen, Yue Chen, Tianhao Cai, Tao Pu, Yang Liu and Liang Lin, “Same Look, Different Physics: Active Online Physical Identification for Precise Manipulation”, arXiv:2612.07122v1, first submitted 2026-12-04 09:15:16 UTC. This is an arXiv preprint; DOI 10.48550/arXiv.2612.07122 is an arXiv-issued DOI, not a journal DOI.

## Actual AI experiment
AP-SysID is a frozen three-layer MLP (128–64, fewer than 60K parameters) estimating table friction and planar center of mass from the last 30 RGB-derived interaction events. Inputs are TCP position, object planar displacement, timing and validity flags; no force, tactile signal, hidden counterweight pixels, or future actions. Predicted center of mass is projected to a physically feasible counterweight configuration. The output four-scalar physical state is consumed by MPC, PyRUA-Lean/VLA, and PhyAgentOS.

VIP-Bench uses a 265 g T-block (200×200×40 mm) in MuJoCo 3.3.7; 1 ms simulation step; table-object friction sampled from 250 values in [0.30, 0.70]; paired T-Vis and T-Hid suites differ in counterweight visibility. The project page reports 15 paired episodes per simulation suite. With MPC, mean IoU rose from 36.64 to 47.03 (T-Vis) and 34.29 to 44.74 (T-Hid); however strict success remained low (0/15 to 1/15 in T-Hid). Gains are not uniform across downstream agents: PhyAgentOS T-Vis mean IoU changed 58.30 to 57.89. This is a useful physical-state estimation result, not evidence that every planner benefits.

Real-robot validation uses Franka Research 3. The estimator was adapted using 23 interaction responses from 10 trajectories plus simulation replay, then weights were frozen. The paper/project page reports only three trials per configuration in several AP-SysID comparisons; these are too small for precise success-rate claims.

## Data and reproducibility gate
The paper and project page expose the benchmark definition, parameters, result tables, and a code link, but this review did not identify an independently downloadable, versioned raw episode archive or a dataset licence for VIP-Bench. The 23 real responses are reported as adaptation evidence, not as a published raw-data corpus. A code link does not establish that experimental trajectories, scene assets, or videos may be redistributed.

Therefore this remains candidate-only: no P/D identifier, no core paper/dataset row, and no raw-data mirror. To qualify later, verify a versioned official episode archive, explicit licence, exact train/validation/test manifest, and robot-session identifiers. Splits must group paired scenes and source trajectories; the 15 paired episodes are the experimental unit, not image frames.
