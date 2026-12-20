# P266 / D477 — Broken-rotor-bar diagnosis under load shift

**Batch date (Asia/Shanghai):** 2026-12-21 01:19  
**Research area:** AI × mechatronics / electric drives  
**Status:** qualifying paper + public source dataset; no raw-file mirror in this batch.

## Paper

Pedro Henrique Oliveira Silva, “Do Time-Series Foundation Models Generalize Across Load? A Leakage-Safe Current-Signature Benchmark for Broken-Rotor-Bar Diagnosis,” arXiv:2611.39203v1.

- First submitted: 2026-11-29 01:15:42 UTC (2026-11-29 09:15:42 Asia/Shanghai).
- DOI: https://doi.org/10.48550/arXiv.2611.39203 (arXiv/DataCite DOI; no journal DOI identified).
- Version audited: v1. The manuscript explicitly labels several experiments partial or planned; this audit records only completed results.

## AI experiment

The task is five-class rotor-bar severity diagnosis (0–4 broken bars) from three stator-current phases. Models: compact 1D CNN (~0.2M parameters); MOMENT frozen + linear head; MOMENT LoRA + linear; Qwen3-0.6B LLM with textual signal descriptors; and a learned MOMENT-to-LLM bridge with typed multiple-choice outputs. The bridge/LLM adapter is about 7M trainable parameters. Training was reported on one RTX 2060 6GB, mixed precision.

The benchmark uses recording-level partitions **before** overlapping window generation. An automated check asserts that no source recording contributes windows to more than one split. Four scenarios:
- In-domain: repetitions 1–7 train, 8 validation, 9–10 test, all load levels; 79 valid test recordings.
- Load interpolation: train/validation at 0.5, 1.5, 2.5, 3.5 N·m; test all recordings at 1, 2, 3, 4 N·m (200 test recordings; 4 N·m is slightly beyond the training maximum).
- Load extrapolation: train at loads ≥2.5 N·m, test at 0.5 and 1.0 N·m (99 recordings).
- Few-label: in-domain protocol with 10% of training recordings, stratified by class.

Completed load-interpolation recording-level accuracy for broken-bar count:
- 1D CNN: 0.82 ± 0.06 (5 seeds).
- Frozen MOMENT + linear: 0.59 ± 0.01 (5 seeds).
- MOMENT-LoRA + linear: 0.79 ± 0.04 (3 seeds).
- LLM + descriptors: 0.60 ± 0.07 (5 seeds).
- Frozen MOMENT→LLM bridge: 0.62 ± 0.03 (5 seeds).
- MOMENT-LoRA→LLM bridge: 0.82 ± 0.06 (3 seeds).

The adapted bridge and CNN were statistically indistinguishable on this interpolation set (paired bootstrap difference +0.01, 95% CI −0.04 to +0.06; McNemar p=0.66). CNN inference was reported about 500× faster. In high-to-low-load extrapolation, all methods were poor (recording accuracy 0.22–0.40); do not generalize the interpolation result to arbitrary load shifts.

## Original data (older resource; date kept separate from paper)

Treml et al., “Experimental database for detecting and diagnosing rotor broken bar in a three-phase induction motor,” IEEE DataPort, published 2020-09-16, DOI **10.21227/fmnm-bn95**.

Official source: https://ieee-dataport.org/open-access/experimental-database-detecting-and-diagnosing-rotor-broken-bar-three-phase-induction

The study paper describes a 1 hp, four-pole, 34-bar induction motor, five severities (0–4 broken bars), eight load torques (0.5–4.0 N·m), and ten repetitions per condition. Nominal design grid is 5 × 8 × 10 = 400 recordings; the new benchmark reports 399 valid recordings. Each record is 20 s at 50 kHz. The benchmark uses only the three stator-current channels; the source resource also contains electrical/mechanical channels including voltage and vibration. Dataset generation is laboratory experiment, not simulation.

**License/access:** the IEEE DataPort item page does not itself expose a clear per-record license in the evidence inspected. IEEE DataPort Terms of Service place uploaded content under CC BY 3.0 US; cite the dataset creators and DOI. The official portal may require account login. Do not confuse the paper's own license with the data license. No source files were downloaded in this batch, so no local file manifest, byte count, or SHA-256 is claimed.

## Reproducibility and leakage audit

Strength: source recording is the statistical unit for split assignment; overlapping windows stay within one partition. The paper reports recording-level bootstrap/McNemar rather than treating correlated windows as independent tests. Per-record normalization is described.

Cautions:
1. Only 399/400 planned recordings are valid; preserve this count and identify the excluded recording if reproducing.
2. The load-interpolation test includes 4.0 N·m although training maximum is 3.5 N·m, so it is mostly interpolation with a slight upper-edge extrapolation.
3. MOMENT-LoRA bridge results are partial (3 seeds); the complete all-scenario 5-seed run is explicitly still running in v1.
4. Several planned analyses (leave-one-load-out, classical slip-aligned MCSA baseline, bridge-vs-rules ablation, paraphrase consistency, per-load calibration) have no results in v1.
5. In-domain results are nearly saturated and do not establish distribution-shift robustness.
6. The physical explanation for light-load failure is presented as an association, not a causal decomposition.

## Disposition

Qualifies as P266 because it contains an actual, quantitatively evaluated AI experiment on an accessible original laboratory dataset. D477 registers the older source dataset separately; its 2020 publication date is not the date of the 2026 paper. No raw data redistribution was performed.