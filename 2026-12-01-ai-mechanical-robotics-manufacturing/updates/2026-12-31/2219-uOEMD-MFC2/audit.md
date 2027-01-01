# MFC² induction-motor multimodal fault classification — source audit

**Audit date:** 2026-12-31 (Asia/Shanghai)  
**Disposition:** Candidate paper update; existing dataset, no new dataset identifier assigned.  
**Paper:** Yan Tow Chan, Fu Meng Soon, Tah Yee Teo, Jing Tian, Xavier Zhen Xie, “Induction motor fault classification using multimodal fusion and contrastive learning,” *Discover Electronics* 3, article 156 (2026).  
**DOI:** https://doi.org/10.1007/s44291-026-00309-5  
**Version/date:** Version of Record published 2026-11-09 (not a 2027 issue-date inference).

## Why this is a substantive research addition

The paper reports a new controlled study on the previously released University of Ottawa Electric Motor Dataset – Vibration and Acoustic Faults under Constant and Variable Speed Conditions (UOEMD-VAFCVS). It evaluates sensor modality, time-series versus STFT representation, feature-level versus image-level fusion, and supervised contrastive pretraining. It is a new paper/experiment, not a new dataset.

## Original dataset identity and access

- Dataset: UOEMD-VAFCVS, Mendeley Data **Version 2**.
- Version 2 published 2026-02-09; DOI: https://doi.org/10.17632/msxs4vj48g.2.
- Dataset licence shown on the versioned Mendeley record: **CC BY 4.0**.
- Eight D396 Marathon Electric three-phase motors, with faults artificially introduced by SpectraQuest.
- 128 recordings; each file contains 420,000 samples, 10 seconds at 42 kHz.
- Modalities: three accelerometers, microphone, and temperature; CSV and MATLAB files.
- Eight health classes: healthy, rotor unbalance, rotor misalignment, stator winding fault, voltage unbalance/single phasing, bowed rotor, broken rotor bars, faulty bearings.
- Four constant speeds (15, 30, 45, 60 Hz), four dynamic speed profiles, and loaded/unloaded conditions.

The dataset predates the 2026 paper: the related Data in Brief article is DOI 10.1016/j.dib.2024.110144 (published online 2024-02-02); the current Mendeley V2 is a later data version. Do not conflate either date with the new MFC² paper date.

## Actual AI experiment

MFC² has two stages:
1. ResNet-18 encoder plus a two-layer projection head trained with supervised contrastive loss (temperature 0.2, 100 epochs).
2. Fine-tuning for eight-class fault classification using a two-layer MLP head, Adam, batch size 64, learning rate 1e-3, weight decay 1e-4 and cosine annealing.

Eight experimental configurations compare raw 1D-CNN, single-sensor STFT, pooled accelerometer placements, microphone-only, feature-level fusion, image-level fusion, and image-level fusion plus supervised contrastive pretraining.

Reported results:
- Raw near-accelerometer and pooled accelerometer baselines: 41.53% and 36.18% test accuracy.
- Near-accelerometer STFT: 56.39%.
- Pooled accelerometer STFT: 72.07%.
- Microphone-only STFT: 60.18%.
- Feature-level vibration/acoustic fusion: 68.59%.
- Supervised image-level fusion with ResNet-18: 80.33%.
- MFC²: 84.31% (single-run result in the reported confusion-matrix discussion); +3.98 percentage points over the best supervised configuration.
- Additional 20-run analysis reports significant macro-recall improvement (95% CI [1.7, 7.1], p=0.0016) and macro-precision improvement (95% CI [2.3, 6.9], p=0.0001), Holm-corrected.

## Split and leakage audit

The paper holds out constant-speed 15 Hz and 60 Hz recordings from training, assigning one held-out speed per class to validation and the complementary speed to test, reversed across load conditions. Recording-level allocation occurs before sensor-window pooling. It trims one-second boundaries from selected dynamic-speed training recordings to reduce overlap with held-out speed regimes. Windows are 19,600 samples with 9,800-sample stride (50% overlap).

This is an unseen-speed evaluation, **not** a cross-motor, cross-site, or field deployment evaluation. Acc1 and Acc2 measurements from the same physical recording are kept in the same split, but remain correlated measurements. The authors explicitly note the boundary trim does not establish full statistical independence. The paper uses a single laboratory dataset; it does not establish cross-dataset or industrial-site generalization. Difficult classes include rotor misalignment and broken rotor bars.

## Reproducibility and limits

- Paper reports PyTorch, RTX 4090 16 GB, CUDA 12.6, BF16 autocast where supported and TF32.
- Ten independent training runs per configuration; a separate 20-run statistical analysis is reported for the MFC² versus supervised image-fusion comparison.
- Supporting implementation: https://github.com/thomascyt/MFC-2
- Raw dataset remains available from the versioned Mendeley V2 record above.
- The article is CC BY-NC-ND 4.0; this does not change the dataset's separate CC BY 4.0 licence.
- No raw data were downloaded, transformed, mirrored or checksummed in this audit. No local hash is claimed.

**Index decision:** Do not create a duplicate dataset record. Keep as a paper-level candidate/update pending reconciliation with the repository's concurrent P/D numbering and canonical index.