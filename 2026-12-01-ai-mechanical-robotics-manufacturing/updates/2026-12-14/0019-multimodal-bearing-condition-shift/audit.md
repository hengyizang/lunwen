# P266 — Multimodal Bearing Diagnosis under Operating Condition Shifts

## Bibliographic record
- Wei Xiao, “Multimodal Bearing Diagnosis under Operating Condition Shifts and an Offline Evidence Review Interface”
- Frontiers in Mechanical Engineering, Vibration Systems, volume 12 (2026), DOI: 10.3389/fmech.2026.2033477.
- Publisher page currently labels the formatted version as forthcoming. Received 2026-10-18; accepted 2026-12-09. Do not confuse acceptance with final formatted publication date.
- Open-access article licence: CC BY 4.0.

## Data provenance and scale
- The study derives its data from the public Paderborn University Bearing DataCenter, already registered in this catalogue as D242. This is not a newly released dataset.
- 15 physical rolling bearings; 1,200 recordings; 10,800 aligned 0.4-second windows; synchronized vibration and motor-current descriptors; four controlled settings.
- Original D242 source: long-standing dataset, 32 bearings, four operating conditions, nominally 20 recordings per bearing-condition, synchronized current/vibration at 64 kHz. D242 source licence is CC BY-NC 4.0; this upstream restriction remains applicable to source data. The paper's CC BY 4.0 licence does not relicense Paderborn files.

## Actual AI experiments
- Bearing-disjoint transfer and held-out-condition transfer are reported separately.
- Bearing-disjoint macro-F1: vibration-only RBF-SVM 0.539; direct vibration-current fusion 0.498; exploratory condition-aware contrastive-prototype model 0.431.
- Direct fusion improves three of five bearing folds, but two larger fold-level losses reverse the mean.
- Under reduced speed and reduced torque, fusion collapses to one predicted class.
- A late-fusion/selective-review audit has 50.5% full-coverage error; deferring 80% still leaves 52.3% error among retained cases.
- The study reports 1,200 recordings and 10,800 windows; these are not 10,800 independent physical trials.

## Audit and limitations
- Positive: explicitly separates bearing-disjoint from held-out-condition transfer, making the negative transfer result informative.
- Negative: direct multimodal fusion is not generally better than vibration-only; the exploratory contrastive-prototype result is weaker still.
- The article's offline evidence interface is not demonstrated as a real-time digital twin or as improving technician performance.
- The source data is public via D242, but the author's processed 1,200-recording/10,800-window derivative, exact extraction manifest, training code and fixed split files were not independently verified as separately downloadable in this run.
- No new raw data is redistributed; no new D identifier is assigned. Reproduction should preserve bearing-level group isolation and separately hold out operating conditions. Never randomly split aligned windows across train/test.
- No data were downloaded, transformed or re-hosted in this run; no local SHA-256 was computed.

## Sources
- Publisher full article: https://www.frontiersin.org/journals/mechanical-engineering/articles/10.3389/fmech.2026.2033477/abstract
- DOI: https://doi.org/10.3389/fmech.2026.2033477
- Paderborn official dataset: https://mb.uni-paderborn.de/kat/forschung/kat-datacenter/bearing-datacenter
- Existing catalogue source record: D242 (Paderborn University Bearing DataCenter).
