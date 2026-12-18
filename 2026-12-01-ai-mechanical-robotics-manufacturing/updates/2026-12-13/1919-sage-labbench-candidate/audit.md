# Candidate audit — SAGE-LabBench (not admitted to the main P/D list)

Audit date: 2026-12-13 (Asia/Shanghai)

## Identity and chronology
- Title: SAGE-LabBench: A Hierarchical Benchmark for Bimanual Manipulation in Scientific Laboratory Workflows
- Authors: Shanghai AI Laboratory; full contributor list is in the paper appendix.
- Primary record: arXiv:2612.01851v1, first posted 2026-12-01.
- DOI: none identified in the reviewed primary record as of this audit.
- Dataset version: paper describes SAGE-LabBench v1.0; no independently downloadable immutable archive/version was verified.

## Actual AI experiment
- Real robots: Flexiv Rizon 4 and Franka Research 3.
- 10 wet-lab manipulation tasks; 2,000 teleoperated demonstration episodes, 100 per task per embodiment; 53.67 h total, recorded at 30 fps.
- Inputs: synchronized agent-view and wrist RGB streams, robot joint and end-effector states. Training setup additionally uses wrist, front, and overhead RGB views at 224x224.
- Four trained policies: pi_0.5, GR00T-N1.7, InternVLA-A1.5 (VLAs), LingBot-VA (WAM); jointly trained on all 2,000 demonstrations using 8 NVIDIA A800 GPUs, learning rate 1e-4 and action chunk length 50.
- Real-robot evaluation: 20 trials per task-policy pair on each embodiment (40 per task-policy pair); 10 tasks x 4 policies x 40 = 1,600 trials.
- Metrics: task success rate (SR) and procedural compliance rate (CR).
- Reported overall SR: InternVLA-A1.5 67.8%, pi_0.5 67.5%, GR00T-N1.7 59.0%, LingBot-VA 44.0%. Best long-horizon average: pi_0.5 56.3%; LingBot-VA 18.1%.
- The paper also reports short-horizon task-category success around 88.3%, versus 56.3% for the strongest long-horizon average.

## Data access, version, license
- The paper states that the 2,000 demonstrations support policy training, but the reviewed paper and its accessible metadata did not establish a public raw-data download URL, immutable dataset release, checksum manifest, or dataset-specific license.
- The paper's copyright line says © 2026 Shanghai Artificial Intelligence Laboratory, all rights reserved. This is not a grant to redistribute the recordings.
- No raw files downloaded; no extraction, cleaning, or checksum calculation claimed.

## Split and leakage / generalization audit
- All 2,000 demonstrations are used for policy training; the reported 1,600+ real-robot trials are closed-loop evaluations, not a conventional held-out static test split.
- Each policy is trained jointly across the 10 tasks. The paper varies initial object layouts at evaluation, but the current benchmark has limited apparatus/material diversity.
- Cross-embodiment results are descriptive; the paper explicitly cautions that embodiment differences are confounded by training data, sensing, action adaptation, and deployment settings.
- Reported 40 trials per task-policy pair are small for high-confidence reliability claims; confidence intervals and repeated collection-session holdouts would strengthen the evidence.
- Do not interpret multiple trials as independent data episodes without considering shared robot, workspace, task setup, and collection conditions.

## Admission decision
Candidate only. It passes the actual-AI-experiment gate but fails the current public raw-data + explicit license + immutable version gate. Do not assign P/D identifiers or modify the core index until the authors publish a verifiable data archive and terms.
