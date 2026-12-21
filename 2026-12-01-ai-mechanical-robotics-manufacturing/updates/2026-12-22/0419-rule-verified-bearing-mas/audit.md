# P270 — Rule-verified multi-agent LLM bearing diagnosis

Audit date: 2026-12-22 (Asia/Shanghai)  
Disposition: new paper entry P270; no new dataset ID. The underlying Paderborn and XJTU-SY corpora pre-exist this paper and must retain their own source provenance and licences.

## Primary paper and chronology
- Md Mohsin Uddin Fahim, Md Abubakar Siddique, Sonia M. Pol, Amit J. Lopes, “Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing”, *Information* 17(12), 1197.
- Publisher publication date: 2026-11-23. DOI: https://doi.org/10.3390/info17121197. This is the article publication date, not a dataset release date.
- Open-access article under the publisher's CC BY terms.
- Reproducibility archive: Zenodo DOI 10.5281/zenodo.23546894; the paper says version 1.3, DOI 10.5281/zenodo.24069799, was used for this revision. The paper identifies code, frozen prompts, case manifest, bearing-level split, run logs and analysis results as archive contents. The Zenodo landing pages and archive byte size/licence were not independently retrievable in this run; do not infer their licence from the article licence.

## Data sources, units and rights
1. Paderborn University Bearing DataCenter:
   - 32 type-6203 bearings: 6 healthy, 12 artificial damage, 14 real damage.
   - Vibration at 64 kHz. Nominal condition 1500 rpm, 0.7 N·m, 1000 N; three additional settings vary one of speed/load/force.
   - Official source: https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter
   - Provider licence: CC BY-NC 4.0. Non-commercial academic use; cite the provider. Commercial reuse requires contacting the provider.
2. XJTU-SY run-to-failure bearing dataset:
   - 15 LDK UER204 bearings, three operating conditions: 2100/2250/2400 rpm and 12/11/10 kN; horizontal/vertical vibration at 25.6 kHz, 32,768 samples (1.28 s) per acquisition, one acquisition per minute.
   - Author/provider portal: https://biaowang.tech/xjtu-sy-bearing-datasets/
   - The provider portal describes public use and asks for citation, but an explicit standard data licence was not found in the inspected primary-source pages. Treat redistribution and commercial reuse as not cleared; preserve the official link.
3. The paper's test set is a constructed benchmark, not a new raw-signal dataset: 360 one-second test cases from 33 bearings. E1's principal seen/real-damage comparison uses 220 cases from 18 bearings (2 healthy, 16 faulty). A “case” is one 1-s window plus geometry, speed, load and sampling rate. The effective independent sample size is closer to bearings than windows.

## Actual AI and diagnostic experiments
- Five role-specialized agents share one open-weight LLM; deterministic signal tools compute time statistics, kurtogram, envelope spectra, bearing characteristic frequencies and CNN outputs. A fixed frequency-matching rule overrides unsupported LLM fault claims; a rule-based escalation sends unresolved cases to a technician.
- Main backbone: Qwen3-8B. Additional backbones: Qwen3-14B and Granite 3.3 8B Instruct. All use NF4 4-bit quantization, greedy decoding, disabled thinking, one NVIDIA A100 40 GB, 16 cases in parallel. Tool budget: up to 8 calls, two repair messages and two debate rounds.
- Classical/learned baselines: peak matcher (B0), three-class CNN (B1), LLM without tools (B2), single ReAct agent (B3), rules-only and a post-hoc single-agent-under-same-rules ablation.
- On the 220 seen/real-damage cases: MAS location accuracy 0.673 (bearing-cluster bootstrap 95% CI 0.609–0.736), macro-F1 0.660; peak matcher 0.664; rules-only 0.664; post-hoc single agent with same rules 0.655. The MAS was not significantly better than peak matcher/rules-only at bearing level. The central result is that rules—not agent count—carry diagnostic accuracy.
- Unconstrained LLM baselines scored location accuracy 0.355 (no tools) and 0.359 (single ReAct tool agent). The rule-verification ablation fell from 0.592 to 0.333 on the 120-case subset when verification was removed.
- Explanation audit: 79 of 100 randomly sampled MAS reports contained at least one statement contradicted by the tool outputs, despite 95–100% of quoted values being grounded. Self-reported confidence was a poor error signal (AUROC 0.53). Escalation helped most on unseen speed, but did not reliably catch errors on real damage or another rig.

## Split, leakage and validity audit
- Strong design feature: split by whole bearing and freeze the split with a hash before drawing test cases. All tests account for within-bearing clustering; use bearing-level cluster bootstrap (5,000 resamples) and GEE. Do not treat 360 one-second windows as 360 independent experimental units.
- Four test groups progressively change condition: seen conditions, unseen speed, real damage, and another rig with different bearing/sensor. The main E1 results include only 18 bearing-level units, including just two healthy bearings; confidence intervals on healthy false-alarm behavior are consequently fragile.
- XJTU-SY location labels assume the final failed element was responsible from the first-predicting time onward; healthy/degrading/late staging uses an RMS threshold. This is a proxy label, not continuous ground-truth inspection of damage onset.
- Each deterministic configuration ran once; the paper reports frozen prompts/configuration hashes. Granite was rerun after a parser bug was found, and the single-agent-under-same-rules comparison was added post hoc; both are explicitly exploratory.
- The decision-cost table is a scenario analysis, not an observed plant maintenance cost study. No prospective factory deployment or technician workflow trial was performed.

## Reproduction checklist
- Obtain Paderborn data from its official DataCenter and respect CC BY-NC 4.0.
- Obtain XJTU-SY from the provider portal; verify terms before any redistribution.
- Obtain the v1.3 Zenodo archive and inspect its file manifest, licence, frozen case manifest, split hash, run logs, environment and prompt/config hashes before claiming exact reproduction.
- Preserve whole-bearing grouping in all re-analysis; never random-split 1-s windows across train/test.
- Report bearing-level metrics and per-group transfer results, not only case-level accuracy.
- Separate diagnosis correctness from narrative truthfulness; rerun statement-level audits and technician escalation evaluation.

## Disposition
P270 is suitable for the paper index as a rigorous, reproducible evaluation of tool-augmented LLM decision support in bearing diagnosis. It is not evidence that multi-agent LLMs outperform conventional signal rules: the rules-only baseline essentially matches it, and most sampled reports contain at least one contradicted statement. No new D number is created because no new raw dataset is released by this paper. No raw data were downloaded, extracted, cleaned, mirrored or hashed in this run; no SHA-256 is claimed.
