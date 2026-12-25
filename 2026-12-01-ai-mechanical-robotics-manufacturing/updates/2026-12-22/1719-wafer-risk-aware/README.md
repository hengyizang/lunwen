# Risk-aware wafer-map model selection — candidate audit

Shanghai date: 2026-12-22  
Status: candidate-only audit; no P/D identifiers assigned because concurrent open PRs already reserve the next identifier ranges.  
Scope: new 2026-12-07 Scientific Reports Article in Press paired with the older WM-811K source dataset. No raw data were downloaded, copied, or mirrored.

## Primary finding

Yoon, “Risk-aware model selection for wafer map defect classification in intelligent semiconductor manufacturing,” DOI 10.1038/s41598-026-83254-3, published online 2026-12-07 (Article in Press; received 2026-08-24, accepted 2026-11-30). It compares six classifiers on two tasks: binary patterned/non-patterned screening and four-class diagnosis (Edge-Ring, Edge-Loc, Loc, Others).

EfficientNet-B0 test macro-F1: 0.9478 (binary) and 0.8791 (four-class); DenseNet60: 0.9451 and 0.8693. Test metrics are means over 20 repetitions of stratified five-fold CV (100 fold assessments/model/task). Models: custom CNN, ResNet18, DenseNet60, MobileNetV2, EfficientNet-B0, and frozen ImageNet-1K ResNet18 + RBF-SVM.

## Data lineage and caveats

WM-811K is an older dataset, not a new 2026 release: 811,457 wafer maps, 46,293 lots, original paper DOI 10.1109/TSM.2014.2364237; public Kaggle QINGYI release v1. The study states 109,654 annotated maps (89,173 non-pattern and 20,481 patterned), which differs from the widely cited 172,950 labelled-map count. The paper does not fully reconcile this subset difference. Binary screening additionally undersamples the non-pattern class; exact post-undersampling count should be extracted from the supplementary materials or author clarification.

Critical leakage/generalization concern: the paper uses wafer-level stratified five-fold CV, not lot-grouped or time-grouped splits, despite 46,293 lots being represented. Same-lot wafers may cross folds. Therefore the results are repeated random wafer-level CV estimates, not lot-held-out, fab-held-out, or future-production validation. No fixed split manifest or public training code was identified in the publisher record. Model recipe is partly reproducible: 32×32 area-resized inputs, Adam lr 0.001, batch 64, 20 epochs, random initialization for five CNNs; HSVM uses frozen ImageNet-1K ResNet18 features and RBF SVC C=1, gamma=scale. Paper reports Python 3.9, PyTorch 2.5.1, torchvision and RTX 4080.

## Admission decision

Keep candidate-only until (a) the 109,654 subset selection is reconciled with the canonical WM-811K release, (b) exact random seeds and preprocessing/undersampling counts are resolved, and (c) a lot-disjoint evaluation is added or the current random-fold scope is explicitly retained as such. Dataset CC0 supports redistribution of the source data, but this batch did not download or re-distribute the 2GB-scale pickle. No local checksum is claimed.

See audit.md and sources.md for details.
