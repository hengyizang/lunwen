# Evidence and reproducibility audit

## Paper identity and date
- Title: Risk-aware model selection for wafer map defect classification in intelligent semiconductor manufacturing
- Author: Woongchang Yoon
- Journal: Scientific Reports, Article in Press
- DOI: 10.1038/s41598-026-83254-3
- Online publication: 2026-12-07
- Received: 2026-08-24; accepted: 2026-11-30
- The publisher labels it Article in Press and says the final edited version will replace it. Do not substitute a later issue/volume date for first online publication.

## AI experiment
Six model families:
1. custom CNN
2. ResNet18
3. DenseNet60
4. MobileNetV2
5. EfficientNet-B0
6. HSVM: frozen ImageNet-1K ResNet18 feature extractor + RBF SVC (C=1, gamma=scale)

Tasks:
- Binary: patterned vs non-patterned wafer map; majority non-pattern class is undersampled for a defect-enriched comparison set.
- Four-class: Edge-Ring, Edge-Loc, Loc, Others (remaining defect types grouped).

Publisher-reported test results:
- Binary EfficientNet-B0: accuracy 0.9791, precision 0.9901, recall 0.9864, macro-F1 0.9478, AUROC 0.9938.
- Binary DenseNet60: macro-F1 0.9451, AUROC 0.9945.
- Four-class EfficientNet-B0: accuracy 0.9081, macro-F1 0.8791, AUROC 0.9868.
- Four-class DenseNet60: accuracy 0.9021, macro-F1 0.8693, AUROC 0.9850.
- HSVM binary macro-F1 0.8647 and four-class macro-F1 0.7764 despite high recall, indicating false-alarm/diagnostic trade-offs.

Protocol:
- 20 repetitions of stratified 5-fold cross-validation, same partitions across models, giving 100 fold-level test assessments per model/task.
- No exact seed list or lot-grouped split is specified in the publisher text reviewed.
- Inputs normalized to [0,1], resized to 32×32 with area interpolation.
- Five CNNs randomly initialized; unweighted cross-entropy; Adam lr=0.001, batch=64, 20 epochs, final epoch, no scheduler/early stopping/augmentation.
- HSVM uses frozen ImageNet-1K ResNet18, 512-d average-pool features and RBF SVC.
- Environment: Python 3.9, PyTorch 2.5.1, torchvision, RTX 4080.

## Dataset lineage, size, license
- Source: WM-811K wafer-map dataset, originally described by Wu, Jang & Chen, “Wafer Map Failure Pattern Recognition and Similarity Ranking for Large-Scale Data Sets,” DOI 10.1109/TSM.2014.2364237.
- Full scale: 811,457 wafer maps from 46,293 lots.
- Commonly cited labelled subset: 172,950. The 2026 article instead states 109,654 (89,173 non-pattern + 20,481 patterned). These counts do not reconcile in the paper; record the paper-used subset as reported, do not silently substitute 172,950.
- Public source: Kaggle QINGYI WM-811K, v1. Original dataset release is historical (2014-era); the 2026 paper is not a dataset release.
- License: CC0 1.0, corroborated by the dataset licensing record cited in the DABS 2.0 NeurIPS supplemental appendix. Keep this distinct from the 2026 paper license (CC BY-NC-ND 4.0).
- Raw object: LSWMD.pkl, roughly 2GB (public distribution). Not downloaded in this batch.

## Leakage and external validity
- Dataset has lotName metadata and 46,293 lots, but the paper reports stratified wafer-level folds, not group-by-lot folds. Same-lot wafers may therefore appear in both training and test folds. The paper's results cannot establish unseen-lot generalization.
- No chronological, fab, tool, product, or process-recipe holdout is reported.
- Binary undersampling changes the comparison-set prior. Authors correctly use class-conditional FPR/FNR with a separately supplied prevalence for illustrative risk scenarios; those scenarios are not observed fab economics.
- “Non-pattern” means no structured defect pattern label, not necessarily a defect-free wafer.
- Four-class “Others” merges rare defect categories; macro-F1 is reported, but the aggregate hides class-specific failure modes.
- 20 repeated CV rounds do not create 100 independent manufacturing experiments. Wafer maps are the prediction unit; lots are the likely dependency cluster.
- No code, fixed split manifest, checkpoint or per-wafer prediction ledger was identified in the publisher materials inspected.

## Decision
Candidate-only pending reconciliation of the 109,654 subset and stronger lot-disjoint validation. No P/D identifiers assigned in this batch due concurrent PR identifier collisions. No data mirror or derived sample created; no SHA-256 claim.
