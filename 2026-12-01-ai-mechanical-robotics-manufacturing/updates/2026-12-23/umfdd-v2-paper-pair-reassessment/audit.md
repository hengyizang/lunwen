# 2026-12-23 — UMFDD V2 + UMFD paper full-text reassessment

## Decision
Substantive correction to the 2026-12-13 candidate-only UMFDD note (PR #211). The linked ScienceDirect full text is now accessible and contains a substantial, reproducible-methods AI experiment paired with the publicly downloadable Mendeley UMFDD V2 release. Keep as a high-priority candidate; do not promote to the primary catalogue or assign P/D identifiers yet because the publisher page currently assigns a future issue date (15 January 2027), while secondary bibliographic indexing reports 20 November 2026 as publication date, and the source-data redistribution/licence provenance across the seven constituent datasets is not fully reconciled. Do not treat the future issue date as a first-publication date.

## Paper and publication-date audit
- Mert Sehri, “A Semi-Self-Supervised framework for universal Multi-Domain Machinery fault diagnosis via unit normalized Selective Embedding and Cross-Domain contrastive Alignment”.
- DOI: https://doi.org/10.1016/j.ymssp.2026.115269
- Publisher full text: https://www.sciencedirect.com/science/article/pii/S0888327026014263
- ScienceDirect page currently displays “Date: 15 January 2027”, Volume 263, article 115269. That is after the current audit date (2026-12-23) and must not be represented as already-issued journal publication.
- A secondary bibliographic listing reports 20 November 2026 as publication date. This is not sufficient to override the publisher page without an official “available online”/article-history record. Record the conflict and verify again before assigning a publication date.
- Dataset release is independently and unambiguously dated 2026-11-23 (Mendeley V2); this is not the paper publication date.

## Dataset: UMFDD V2
- Official record: https://data.mendeley.com/datasets/3bz24t6tf4/2
- DOI: 10.17632/3bz24t6tf4.2
- Published 2026-11-23, Version 2.
- Declared licence: CC BY 4.0.
- Download package: 8.06 GB ZIP.
- Curated from seven source datasets: CWRU bearing; University of Ottawa electric motor (UOEMD); University of Ottawa rolling-element bearing (UORED); HUST bearing; IM-VACD induction motor; Mendeley variable-condition gearbox; and Kaggle gearbox fault diagnosis.
- The Mendeley description text lists six named sources but its linked article and full methods identify seven including Kaggle. Preserve this discrepancy.
- Article reports 844 raw files: 174 healthy, 337 bearing fault, 129 gearbox fault, 204 motor fault. Raw sample totals: 456,737,849 single-channel samples and 913,475,698 two-channel samples. These are sample counts, not independent machines or episodes.
- Four harmonized labels: healthy, bearing fault, gearbox fault, induction-motor fault.
- Signals normalized to velocity-domain representation; acceleration is numerically integrated after detrending, and acoustic voltage is converted using a fixed microphone sensitivity (0.045 V/Pa) and acoustic impedance. The paper acknowledges lack of per-dataset microphone calibration and differing sensor frequency responses/placement.
- The dataset is downloadable under a declared CC BY 4.0 licence. However, the archive aggregates third-party datasets (including CWRU and a Kaggle source); verify whether the V2 licence validly covers every included file and whether upstream restrictions are preserved. Do not assume the repository-level CC BY 4.0 resolves all upstream rights.

## Actual AI experiment
- Model: UMFD, approximately 15.16M parameters and 2.3 GFLOPs; hybrid 1D CNN front-end + four-layer Transformer encoder (8 attention heads, hidden size 256).
- Components: Unit Normalized Selective Embedding (UNSE), Cross-Domain Contrastive Alignment (CDCA), and masked signal modeling (MSM).
- Pretraining: MSM + CDCA for 200 epochs. Important qualification: CDCA uses true fault labels from all seven constituent datasets during pretraining to create cross-domain positives. The “10/25/50/100% labels” experiment varies labels only for downstream fine-tuning, not the pretraining corpus. Do not describe the pretraining stage as label-free or low-label.
- Fine-tuning: two-layer classifier; 10%, 25%, 50%, 100% labelled fractions.
- Results: 97.60% ± 0.74 accuracy and 97.49% macro-F1 with 100% fine-tuning labels; 92.53% ± 1.19 accuracy with 25% labels. SSPL baseline at 100% labels: 93.03% ± 2.16. The 25%-label comparison is not a matched-label baseline comparison.
- Ablations: supervised baseline 89.01%; adding velocity normalization + MSM 90.03%; UNSE interleaving + MSM 94.97%; full UMFD 97.60%.
- Runtime: approximately 4.2 ms/single sample on standard GPU, as reported by authors.
- Reproduction details: H100/Google Colab; Adam, learning rate 1e-4, weight decay 1e-4, batch 32, 200 epochs, cosine annealing; 5 independent random seeds; 70/15/15 train/validation/test split at raw-file level; 2048-sample windows, 50% overlap; resampled to common target rate.

## Split and leakage/generalization audit
- Positive: split is at raw-file level, not window level, preventing windows from one recording appearing in both train and test.
- Limitation: stratified split is pooled across all seven datasets; every dataset contributes to train and test. It is not leave-one-dataset-out or leave-one-machine/sensor-configuration-out. The authors explicitly state that unseen-domain evaluation is future work. Therefore the 97.60% figure is pooled within-domain generalization, not evidence of generalization to an entirely unseen machinery domain.
- The CDCA pretraining uses labels for all files in the training partition. Test files/labels are reportedly excluded from pretraining after the split.
- Window overlap is 50%; raw-file grouping is therefore essential and is stated to be enforced.
- HUST two-source inputs pair separate recordings of the same class rather than synchronized channels; this differs from other sources and should be retained as a modality-provenance caveat.
- Fixed acoustic calibration sensitivity and missing microphone-specific calibration can introduce cross-dataset scale bias.
- The paper's broad “universal” framing should be interpreted as four-class diagnosis across pooled seen domains, not arbitrary unseen-domain transfer.

## Reproducibility and access status
- Full methods and results are available on the publisher page.
- UMFDD V2 archive is directly downloadable from Mendeley Data.
- No author-hosted code repository, immutable training code release, pretrained checkpoint, or explicit split manifest was verified in this audit. Hyperparameters and protocol are detailed enough for a substantial reimplementation, but exact reproduction remains incomplete.
- No raw data were downloaded, extracted, cleaned, mirrored, or re-distributed in this run. No local SHA-256 is claimed.
- No P/D identifier and no core-index edit pending resolution of publication date, source-rights provenance, and reproducibility artefacts.

## Relationship to prior record
- PR #211 already logged UMFDD V2 as a candidate on 2026-12-13, when the linked paper full text was not retrievable. This update is not a duplicate dataset record: it supplies the previously missing actual AI experiment, detailed split protocol, results, and leakage limitations.
- PR #296 separately screened GD-HDD; not the same resource.
