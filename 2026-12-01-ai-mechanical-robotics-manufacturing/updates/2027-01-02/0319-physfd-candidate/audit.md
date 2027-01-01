# PhysFD candidate audit — 2027-01-02 03:19 Asia/Shanghai

## Decision
Candidate-only paper/model audit. **No P/D identifier and no core-index edit.** The paper reports a substantial new physics-driven fault-diagnosis foundation model, but the inspected arXiv record does not expose an openly downloadable model checkpoint, synthetic signal–formula corpus, implementation repository, or a dataset licence. The 20 real-world evaluation datasets are pre-existing third-party datasets, not a newly released corpus.

## Paper and chronology
- Zeji Li et al., *PhysFD: Synthesizing Signals from Physics for Fault Diagnosis Foundation Models*.
- arXiv:2612.24409.
- First submitted: 2026-12-15 (v1; no later version verified in this audit).
- DOI: no journal DOI verified; cite the arXiv identifier, not an assumed publisher DOI.

## Method and experiments
- Physics-based analytical signal generation for bearing and gear faults, with independent sampling across kinematics, structural characteristics, damage severity, and measurement configuration.
- Paired synthetic signals and symbolic physical formulas.
- Signal Transformer encoder + formula Transformer encoder; bidirectional contrastive alignment (InfoNCE) plus masked time-series modelling.
- Pre-training scale: 10 billion signal time points; 1024-sample segments; 32-sample patches; 30% masking.
- Few-shot downstream evaluation across 20 existing real-world vibration datasets, K in {1,3,5}; remaining samples used for test; five seeds.
- Compared against WDCNN, QCNN, BearingFM, BearLLM, FD-MVLLM, MOMENT, UniTS, NuTime and UniShape.
- Reported mean accuracy 87.8±0.7 and F1 87.4±0.6; stated average gains over strongest baseline: +17.2 percentage points accuracy and +19.0 F1 (paper wording says %; do not silently reinterpret as relative percent).
- Ablation: full model accuracy 87.8±0.7; removing formula 84.6±1.2; removing InfoNCE 81.8±1.6; removing MTM 85.7±0.9; scratch 37.8±1.9.
- Synthetic data scale study spans 0.5B–10B time points; 14/20 real datasets have signal-fidelity score >0.70.

## Reproducibility and leakage cautions
- Evaluation randomly selects K shots per class and uses remaining samples for testing. The inspected text does not establish recording-, machine-, session-, or operating-condition-grouped holdouts. This is a material leakage/generalization risk for windowed vibration datasets.
- Paper lists 20 dataset sources and detailed baseline results, but a complete immutable manifest mapping every evaluation split to exact source dataset versions/files was not verified.
- Synthetic generator parameter ranges are described in appendices, but executable code and generated signal–formula pairs were not found in the inspected arXiv record.
- No raw real-world dataset is newly released by this paper; those source datasets retain their own access and licence terms.

## Admission status
Promising new model paper, but not a qualifying new open dataset/main-list entry under the project's strict criteria. Revisit only if authors publish code, checkpoints, synthetic corpus, exact split manifests, or a publisher version with materially stronger reproducibility evidence.
