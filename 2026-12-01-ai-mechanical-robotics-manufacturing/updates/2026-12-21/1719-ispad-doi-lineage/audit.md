# ISP-AD DOI lineage and benchmark-validity addendum

**Date:** 2026-12-21 (Asia/Shanghai)  
**Scope:** Substantive correction to the existing ISP-AD candidate note. No new P/D identifier is assigned; this is the same dataset and paper already discussed in the core index.

## 1. Dataset identity: conflicting Zenodo identifiers

The Springer Version of Record for Krassnig & Gruber, *ISP-AD: a large-scale real-world dataset for advancing industrial anomaly detection with synthetic and real defects*, explicitly cites **10.5281/zenodo.14911042** in both the abstract/data-availability statement. The arXiv v4 text and the authors' institutional publication record repeat 14911042.

However, a separate dataset-description citation surfaced in dataset catalogues gives **10.5281/zenodo.14911043**, with four creators (Krassnig, Haselmann, Kremnitzer, Gruber), while the 2026 journal article lists two authors and cites 14911042. Direct Zenodo DOI landing pages could not be independently retrieved in this run, so the relationship between 14911042 and 14911043 (separate records, concept/version relation, or citation error) remains unresolved.

**Do not silently substitute one DOI for the other.** For reproducible citation, retain the DOI printed in the peer-reviewed paper (14911042) as the paper's cited dataset reference, but mark the canonical data-record identity as unresolved until the Zenodo metadata or authors confirm it. This matters because Zenodo versions have separate persistent identifiers.

## 2. Confirmed data facts and rights

The Springer paper reports 559,049 image patches:
- 312,674 fault-free;
- 246,375 defective, including 245,664 synthetic and 711 real factory defects;
- three optical modalities: LSM-1, LSM-2 and ASM;
- PNG and HDF5 representations, with 256×256 and 512×512 patch resolutions depending on modality.

The paper's data-availability statement specifies **CC BY-NC-SA 4.0** for the dataset. The article itself has a separate article licence; do not transfer the article licence to the images. The authors' official repository states that code is Apache-2.0, while the dataset remains CC BY-NC-SA 4.0. Its current README says supervised PyTorch dataloaders/training pipelines are not yet released, even though raw supervised splits and HDF5 files are hosted through Zenodo. The repository history labels v1.0.0 on 2026-07-10; this is a code/repository release marker, not proof of the Zenodo record's first publication date.

No source files were downloaded, transformed, mirrored or checksummed in this run. The dataset is non-commercial and share-alike; third-party industrial designs depicted in the images are not claimed by the dataset authors. Redistribution should preserve attribution and the dataset's own rights notice.

## 3. Actual AI experiments

The paper evaluates unsupervised EfficientAD, U-Flow, GLASS and DDAD across the three modalities, and supervised ResNet-18/ResNet-50, EfficientNet-B0/B4 and ConvNeXt-Tiny variants using mixed synthetic/real-defect training.

Selected reported results:
- LSM-1: mixed training with only 10 real defects reached MCC 0.91; all 172 available real defects with ResNet-18 reached MCC 0.96.
- LSM-1: with all available real defects, ConvNeXt-Tiny reached MCC 0.96 (the paper also reports up to 0.98 for selected full-data backbone/oversampling settings).
- ASM: injecting 9 real area defects raised MCC to 0.91 (reported +0.21).
- Unsupervised methods struggled on subtle defects: image-level AUROC fell to 85.5% on ASM; pixel-level PRO was 4.0–4.5% in the cited imbalanced test setting.

These are paper-reported experiments, not independently rerun in this audit.

## 4. Critical evaluation limitations

1. **No validation split:** the authors explicitly state that a validation split was omitted due to limited defective data.
2. **Test-set model selection:** the methods section says validation was performed on the available test set; binary thresholds were also selected by optimal F1 on that set. Therefore the nominal test results are not a fully untouched final holdout and likely contain selection optimism.
3. **Repeated defect identity/position:** the paper warns that the same defect may appear at different patch positions. Patch-level random splitting can therefore leak defect appearance across partitions. A robust follow-up should group by source sample/defect event and product/production sequence before patch extraction.
4. **Single site/product design:** all samples came from one industrial site and one product design. Cross-factory, cross-product and process-domain generalization is untested.
5. **ASM mask-border artefacts:** manually extracted defect patches have masked borders that can trigger false positives; paper recommends cropping these borders during evaluation.

## 5. Disposition

- Existing ISP-AD record only; no duplicate dataset identifier.
- Keep both Zenodo identifiers in the audit trail until the record lineage is confirmed.
- Do not mirror the large image/HDF5 corpus in the project repository.
- For any future benchmark, publish a source-defect/product-sequence grouped split and freeze validation/test roles before model selection.
