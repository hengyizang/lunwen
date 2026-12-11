# P257 — Bearing Fault Diagnosis with Tool-Augmented LLM Agents

## Bibliographic identity
- Title: Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing
- Authors: Md Mohsin Uddin Fahim; Md Abubakar Siddique; Sonia M. Pol; Amit J. Lopes
- Journal: Information, 17(12), 1197
- Publisher publication date: 2026-11-23 (not inferred from issue number)
- DOI: https://doi.org/10.3390/info17121197
- Article license: CC BY (publisher page)
- This is a new paper record using established public bearing datasets; it does not create a new dataset ID.

## Actual AI experiment
The paper evaluates a tool-augmented multi-agent LLM system for rolling-bearing fault diagnosis. The main backbone is Qwen3-8B; additional open-weight backbones are Qwen3-14B and Granite 3.3 8B Instruct. All run NF4 4-bit quantization, greedy decoding, disabled thinking, on one A100 40 GB. The system combines deterministic vibration-analysis tools, envelope-spectrum fault-frequency matching, a CNN classifier, verification/escalation rules, and five role agents sharing one LLM.

- Frozen benchmark: 360 one-second test cases from 33 bearing identities across Paderborn and XJTU-SY.
- Main location accuracy: 0.673 for the multi-agent system; peak matcher and rules-only pipeline each 0.664; a post-hoc single agent under the same rules 0.655.
- LLM without rules was more than 30 percentage points lower.
- 79% of reports contained at least one statement contradicted by tool outputs, despite 95–100% of quoted values being numerically correct.
- Self-reported confidence did not identify errors (AUROC 0.53).
- The authors' own conclusion is appropriately limited: diagnostic performance mostly comes from deterministic rules, not the use of multiple agents.

## Original data and version separation
The study does not publish a new sensor dataset. It uses two independently published, accessible original sources:
1. Paderborn Bearing DataCenter: 32 bearing states (6 healthy, 12 artificially damaged, 14 naturally damaged after accelerated life tests), four operating conditions, synchronized motor-current/vibration and supporting speed/torque/radial-load/temperature; 20 recordings × 4 seconds per setting. Official provider page: https://mb.uni-paderborn.de/kat/forschung/bearing-datacenter/data-sets-and-download. License: CC BY-NC 4.0; non-commercial academic use; commercial use requires permission.
2. XJTU-SY: 15 complete run-to-failure bearings under three operating conditions; two vibration channels, 25.6 kHz, 32,768 points (1.28 s) sampled once per minute. Author's data page: https://biaowang.tech/xjtu-sy-bearing-datasets/; DOI for the dataset's associated paper: https://doi.org/10.1109/TR.2018.2882682. Rights record: CC BY 4.0 (NLM Dataset Catalog).

Do not conflate the 33 bearing identities used in the paper's frozen benchmark with the full 47-bearing combined source inventory. The 360 count is one-second case windows, not independent bearings or independent experiments. The effective sample size is closer to bearing identities (18 in E1; 33 overall), as the paper itself states.

## Split and leakage audit
- The authors split by whole bearing and froze the split with a hash before drawing test cases.
- Four test groups increase distribution shift: seen conditions, unseen speed, real damage, and another rig with different bearing/sensor.
- This avoids the common leakage caused by putting windows from one bearing in both train and test.
- The test windows remain correlated within bearings; report both case count and bearing count.
- XJTU-SY fault location labels use the failed element found at end-of-life and assume that this fault developed after the first-predicting time. This is a label-construction assumption, not direct continuous fault localization.
- The XJTU-SY run-to-failure sampling protocol and the Paderborn operating conditions differ; do not interpret pooled accuracy as a pure cross-dataset transfer score without group-specific results.

## Reproducibility
The publisher's Data Availability Statement links:
- Initial Zenodo archive: https://doi.org/10.5281/zenodo.23546894
- Version 1.3 used for the revision: https://doi.org/10.5281/zenodo.24069799

The archive is stated to include code, frozen prompts, case manifest, split, run logs, and analysis results. Exact code environment and configuration hashes are in the article. The Zenodo record's machine-readable license and package checksum were not independently retrieved in this run; do not mirror or redistribute the archive until those metadata are checked. Article CC BY does not automatically license third-party source datasets or Zenodo artifacts.

## Decision
Add as P257 (paper only; no new D ID). Do not copy Paderborn or XJTU-SY raw signals into this repository. Preserve upstream links and their distinct licenses. No binary data was downloaded or reprocessed in this run, so no SHA-256 is claimed.
