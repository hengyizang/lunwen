# ActuatorTwin — physics-guided actuator identification, sim-to-real transfer and diagnosis

**Status:** literature candidate; not a new dataset record.  
**Checked:** 2026-12-25 00:19 Asia/Shanghai.  
**Primary record:** arXiv:2612.10060v1, first submitted 2026-12-06. No journal DOI or later version verified in this check.

## Why it qualifies for literature tracking

Yuan et al. introduce ActuatorTwin, a task-agnostic actuator model identified from commands and encoders without torque sensors or live motor telemetry. The physical decomposition estimates gravity from bidirectional quasi-static poses, rotor inertia by integrated momentum, and asymmetric static/dynamic friction using compact per-joint MLPs coupled through a stick-slip Box-QP. Residual-calibrated Gaussian torque randomization is then used during policy training.

This is a substantive AI × robotics / mechatronics result because it evaluates learned friction models in simulation and on real hardware, not only an offline classifier.

## Platforms and actual experiments

- Franka Research 3: 7 DoF, 1 kHz closed-loop hardware validation.
- SO-101: 6 DoF in this paper, 50 Hz open-loop hardware rollout.
- OpenManipulator-X: public benchmark; the paper also reports validation trajectory fidelity.

On the public NeuralActuator benchmark, the paper evaluates 29 motion/payload tasks with four seeds. ActuatorTwin reports:
- SO-101: mean joint MAE 0.17°, mean end-effector MAE 2.08 mm, sliding vertical-force MAE 0.32 N.
- OMX with 0–500 g payload: mean joint MAE 0.15°, mean end-effector MAE 1.60 mm, sliding force MAE 0.33 N.
- Training is reported as under one minute on CPU for the public benchmark.

Hardware results:
- FR3: 15 closed-loop validation rollouts, two-seed mean; end-effector RMSE 0.86 mm versus 10.8 mm nominal.
- SO-101: 78 arm runs; end-effector RMSE 0.75 mm versus 9.03 mm nominal.
- Real task demonstrations include SO-101 peg-in-hole (5/5), inverted cube stacking after diagnosis, and FR3 dish-rack plate insertion (8/8 after correcting a camera-to-simulation alignment error).

The paper reports open-loop reproduction of real failures and task-level reuse of one frozen actuator model per robot. These are promising results, but the FR3 and SO-101 hardware protocols are not identical and should not be pooled as one metric.

## Public data, dates, versions and licensing

The 29-task benchmark is the previously released Neural Actuation Dataset (NAD), not a new ActuatorTwin dataset:
- Dataset: https://huggingface.co/datasets/frankzydou/NAD
- Public dataset card declares MIT.
- Current card describes 485 trajectories: 350 OMX, 100 SO-101 and 35 Franka lift-and-hold trials; the first two platforms contribute 450 task assignments, with 430 distinct trajectories because 20 OMX condition assignments reuse trajectories.
- OMX: about 319k frames / 90 min at 58.8 Hz.
- SO-101: about 66k frames / 18 min at 62.3 Hz.
- Franka: about 33k frames / 9 min at 62.5 Hz.
- The Hugging Face card and paper-linked project materials are the provenance for the public benchmark. The dataset is MIT; third-party robot model assets have separate Apache-2.0 terms.

Important: ActuatorTwin's own FR3/SO-101 hardware logs and task recordings are not separately released or assigned a data licence in the inspected v1 manuscript. Do not treat the NAD MIT licence as covering those new experiment logs.

## Split, unit and leakage audit

- Public benchmark evaluation is over 29 motion/payload tasks, four seeds; the manuscript describes open-loop test rollouts. Retain the upstream NAD trajectory-level split and do not re-window then randomly split frames.
- NAD OMX/SO-101 train/validation/test repetitions share the same commanded task/trajectory family. This tests held-out repetitions, not unseen task families or unseen hardware.
- Franka NAD uses six train trials and one test trial per payload; payloads are 200–600 g. The paper's 29-task comparison table is not the Franka subset.
- Hardware validation units differ: FR3 reports 15 closed-loop rollouts, SO-101 reports 78 arm runs. Small N and non-identical protocols limit statistical comparison.
- Potential leakage/overclaim risk: the same public benchmark is used by the earlier NeuralActuator work and ActuatorTwin comparison; it is a reproducible shared benchmark, not an independent external replication. Report per-task and per-seed results, and add leave-task-family-out / leave-payload-out evaluation before claiming broad generalization.
- Unseen-load results are explicitly reported separately; they should not be conflated with the ordinary in-distribution task table.

## Reproducibility and disposition

The manuscript gives the identification equations, MLP/Box-QP formulation, MuJoCo implementation description, four-seed public benchmark results, and hardware protocols. However, no ActuatorTwin source-code URL, immutable implementation commit, full raw hardware log bundle, or explicit licence for the new hardware data was located in the arXiv v1 PDF. The public NAD data and NeuralActuator baseline code are available, but they do not by themselves reproduce the ActuatorTwin implementation.

**Disposition:** keep as a high-priority paper candidate linked to an existing public dataset. Do not allocate a new D-number, do not mirror new raw data, and do not modify the core dataset index until ActuatorTwin code and its own hardware logs are released or author-confirmed.
