# 2026-12-17 — PMSM leakage-free diagnosis, FRAME and FINEST audit

## Main-list addition: P299 — leakage-free evaluation of inverter-driven PMSM faults

**Paper:** Gurhan Ertasgin & Tolga Yuksel, “Leakage-Free Evaluation of Machine Learning and Deep Learning Models for Fault Diagnosis of Inverter-Driven PMSM Drives,” *Electronics* 15(23), 5458 (published 2026-11-23), DOI [10.3390/electronics15235458](https://doi.org/10.3390/electronics15235458).

**Dataset relation:** Reuses existing **D124**, not a new dataset. D124 is Abdelkabir Bacha’s *Comprehensive Dataset for Fault Detection and Diagnosis in Inverter-Driven PMSM Systems*, Zenodo DOI [10.5281/zenodo.14482932](https://zenodo.org/records/14482932), version/file-label discrepancy already tracked in the repository: API metadata surfaced version 2.0 while the archive filename and internal description say 3.0. The paper identifies the exact Zenodo DOI and states it used `converted_dataset.csv` without modification.

### Dataset identity and experimental unit
- Physical setup: one inverter-driven PMSM test bench, 10 Hz, 8 raw sensor channels plus derived features.
- Processed table: 10,892 rows × 26 columns; 9 operating classes.
- Each class is one contiguous recording block; raw logs contain one file per class. The 9 classes were recorded in one afternoon, with 1.4–23.6 minute gaps. Recorded class order differs from label order.
- Raw archive has 8 measured channels, label/time fields and 16 derived quantities in the processed CSV. The dataset page describes 15 derived features; this paper explains 16 derived quantities in the 26-column processed file. Preserve this source-level discrepancy rather than silently normalizing it.
- License: dataset CC BY 4.0; article is also CC BY. Do not infer the dataset licence from the paper alone; the Zenodo record independently states CC BY 4.0.
- Dataset is old (Zenodo record published 2024-10-22; created 2024-12-14 / modified 2025-01-23 metadata surfaced in the record); this is a new 2026 analysis paper, not a new 2026 dataset release.

### Actual AI experiments
- 18 analytical classifiers, 19 deep architectures and two ensembles.
- Five signal representations/transforms, six feature selectors; LIME and SHAP explanations.
- Best analytical model CatBoost: 98.99 ± 2.01% accuracy, MCC 0.9862.
- Five-Transformer ensemble: 98.78 ± 2.13%, MCC 0.9833.
- Simpler 24-channel window means with Extra Trees reached 99.83% in the same corrected protocol; this is not evidence that complex transforms are better.
- Edge/practical timing: 24 channel means computed in about 0.01 ms/window on the reported desktop CPU.

### Split and leakage audit
- Each class block is divided into five contiguous chunks; every fold tests one chunk from every class. Thus all parts of each single recording are evaluated once.
- Windows use stride 4 with window length 32 (64 in one fold); a guard band equal to window length separates training and test regions. The smallest reported temporal gap is 32 samples (3.2 s).
- All preprocessing, feature selection, hyperparameter choice and early stopping are nested inside chronological inner validation; scalers and feature rankings are fit on training data only.
- Random stratified splitting of overlapping windows inflated the mean accuracy of 18 analytical classifiers from 94.95% to 99.49%.
- Crucial residual limitation: this is **within-recording temporal generalization**, not a new-session, new-device, new-speed or new-load test. There is only one contiguous recording per class, so class, recording identity, test order and thermal history are confounded.
- Temperature channels alone reached up to 99.24%; electrical channels alone at most 77.32%. A +1 °C thermistor offset reduced CatBoost accuracy to 47.40%. The paper traces strong class discrimination to temperature baselines affected by the order of preceding overheating tests. Do not present 98.99% as robust field fault diagnosis.

## Candidate only: FRAME finite-element reasoning benchmark

**Paper:** Mahish K. Guru et al., “FRAME: finite element reasoning and AI-agent model engine for generative physics understanding benchmark and fine-tuning,” *npj Computational Materials*, published online 2026-12-15, DOI [10.1038/s41524-026-02387-1](https://doi.org/10.1038/s41524-026-02387-1).

- Reports 4,363 multimodal datapoints pairing FEA simulation context/images with physical-behaviour explanations and optimization-strategy outputs.
- Evaluates six general-purpose multimodal models and three open VLMs, before/after fine-tuning; lexical, semantic, factuality, optimal-transport and LLM-as-judge metrics, plus author checks and randomized review by three domain experts.
- GPT-5.1 scores 4.732/5 for problem understanding and 4.320/5 for optimization strategy. Pixtral-12B fine-tuning improves judge score for optimization generation from 1.986 to 3.799 and factual coverage from 0.153 to 0.272. Expert audit: 90% ratings 4 or 5, Gwet AC2 0.91.
- Article licence is CC BY 4.0. **Not admitted to main list yet:** this audit did not establish a direct author/institution-hosted downloadable dataset package, immutable data version, dataset-specific licence, or full reproduction files. Article open access is not proof that the benchmark files themselves are separately released.
- Need verify source simulation provenance, train/test split unit (simulation case/geometry/material), image and prompt near-duplicate controls, fine-tuning/test separation, and whether benchmark references or generated outputs overlap across splits.

## Candidate status update: FINEST robotic precision insertion

**Paper:** Pengwei Zhang et al., arXiv:2612.04960v1, first submitted 2026-12-03, “FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback.”

- Ten simulated insertion tasks; 7,500 successful demonstrations reported in the paper, 5,032,287 total trajectory steps in the figure/table corpus (per-task breakdown: 5×1,000 and 5×500).
- Policy families: ACT, Diffusion Policy, πa, ViTacFormer and RDP. Exploratory demonstrations raise ten-task average success from 10.3–15.5% to 68.1–77.7%; F/T feedback adds 5–11 percentage points in the reported comparisons. Combined exploration + F/T reduces tail mean contact force 25.5% and torque 48.4%.
- Real robot: Flexiv Rizon 4s + six-axis wrist F/T sensor; three tasks, 20 trials per configuration. Exploratory demonstrations + F/T reached 70% Triangle, 80% Type-C, 50% Peg-Gear; unweighted mean 66.7%, versus 16.7% for direct demos without F/T.
- Author project documentation currently provides code/docs and MuJoCo/MJLab task suite; the dataset release is still marked “Coming soon.” No immutable downloadable demonstration archive or dataset licence was verified. Keep candidate-only; do not assign P/D IDs or mirror data.
- This is a real-robot validation study, but the benchmark's demonstration-generation corpus is primarily simulation-derived; clearly distinguish simulated training demonstrations from the 20-trial-per-condition physical evaluation.

## Work not claimed
No new raw archive was downloaded or extracted in this run; no new subset or local SHA-256 is claimed. D124 already has a repository mirror, so no duplicate copy was made. No independent subagents were actually launched. No Exa-specific connector was available in this run; evidence was checked against publisher, arXiv, Zenodo and author project pages.
