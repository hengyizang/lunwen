# Cross-machine bearing diagnosis: physics-anchored selective prediction audit

Date: 2026-12-23 (Asia/Shanghai)

This is a candidate-only paper audit. No P/D identifier is assigned and the core index is intentionally unchanged because the paper reuses three public datasets with different upstream rights, while its own analysis code is available only on reasonable request.

## Paper
Mehadi Hasan Shawon, Ebrahim Khalil, Prashant Kumar. “From Cross-Machine Collapse to a Physics-Anchored Margin: Selective Bearing Fault Diagnosis Across Machines.” *Vibration* 9(4), 96 (published online 2026-12-18). DOI: https://doi.org/10.3390/vibration9040096

## Why it matters
The study evaluates machine-to-machine transfer rather than relying only on random windows from a single rig. It finds a large drop for trained classifiers on unseen machines and shows that a fixed bearing-kinematics rule can be more stable for the outer-race versus inner-race task. It is useful as a negative-result and evaluation-protocol reference.

## Data and units
Three independently published sources are reused:
- Paderborn University bearing dataset;
- Case Western Reserve University (CWRU) bearing data;
- HUST bearing dataset.

The paper does not publish one new unified raw dataset or a new dataset version. Its task is Healthy / Outer-race fault / Inner-race fault. It uses non-overlapping one-second windows represented by 27 features. The LLM prompt arm renders 21 of those features as text. A fixed test subset uses 50 windows per class, except 35 healthy CWRU windows. The six directed source-to-target pairs are evaluated; the paper reports 4,600 window evaluations in the cross-machine RF aggregate convention.

Upstream raw data must be fetched from their own providers. No common redistribution licence is asserted here. The article itself is CC BY, but that does not relicense Paderborn, CWRU or HUST source recordings.

## Methods and results
- Random Forest: 300 trees, seed 42, scikit-learn 1.9.0; no hyperparameter tuning.
- Logistic Regression: L2, C=1, L-BFGS, up to 2,000 iterations.
- Three local LLMs: gemma2:9b, qwen2.5:7b, mistral:7b through Ollama 0.20.6; zero-shot and four-shot, no task fine-tuning.
- Physics rule: compares summed normalized envelope amplitudes at the first three BPFO and BPFI harmonics; its margin ranks predictions but is not a calibrated probability.

Publisher-reported headline findings:
- Trained classifiers: 0.87–0.88 mean three-class in-distribution accuracy, versus 0.28–0.46 on unseen machines.
- RF cross-machine mean depends on aggregation convention: 0.464 over six directed source-target pairs; 0.435 averaged by source over pooled target windows; 0.420 window-pooled.
- Physics rule for outer- vs inner-race: 0.70–0.82 across machines in the prespecified harmonic form; mean RF 0.61. With measured HUST shaft speed, rule 0.84 vs RF 0.73.
- Extending the rule with local defect-peak prominence yields a three-class result of 0.70.
- Selective rule accuracy increases from 0.587 at full coverage to 0.968 at 20% coverage; the authors warn that this is a ranking score, not calibrated uncertainty, and performance is stronger for outer-race faults than inner-race faults.
- Four-shot LLM cross-machine means: gemma2:9b 0.590, qwen2.5:7b 0.514, mistral:7b 0.474; in-distribution four-shot means are higher and potentially optimistic.

## Split and leakage audit
The authors use grouped CV, but the grouping key is not equally strict:
- Paderborn: each physical bearing is a group (17 bearings), so this is bearing-grouped.
- CWRU and HUST: group key is bearing plus operating condition; the same physical bearing can occur under multiple conditions and therefore may cross folds. The paper explicitly calls these in-distribution estimates potentially optimistic.
- Cross-machine evaluation trains on one dataset and tests on another, which is the strongest transfer evidence here.
- LLM in-distribution few-shot prompts are disjoint from test windows, but not bearing-grouped; the paper explicitly flags those figures as potentially optimistic.
- Bootstrap resampling uses whole recordings or bearings, not individual windows, for the stated intervals. With only three source machines, cross-machine comparisons are descriptive rather than inferential.

## Reproducibility and rights
The supplementary material provides complete LLM prompts, exact model versions/inference settings, per-window feature tables with recording names and window indices, and step-by-step preprocessing, feature extraction, speed estimation, partitioning and statistical evaluation parameters. The authors state that analysis code can be provided upon reasonable request; no public code repository or executable release was verified. Upstream raw data are publicly accessible, but their licences and access conditions must be checked separately at each provider.

## Decision
Candidate-only. Do not assign a P/D identifier or add to the core index until a public executable code release or an independently reproducible implementation is verified, and upstream rights are individually recorded. No raw data were downloaded, transformed, mirrored or hashed in this batch.
