# P241 / D250 — Politecnico bearing cross-condition gearbox diagnosis audit

**Shanghai date:** 2026-12-10  
**Batch:** 0219-polito-ddsc-gearbox  
**Decision:** Add one paper and its already-public upstream raw dataset as a linked pair. Do not mirror the raw archive.

## New research

- **Paper:** Caixia Fan and Hongchao Wang, *A novel gearbox fault diagnosis method based on dynamic temporal convolution and multi-scale attention and its application*.
- **Publisher online publication:** 2026-11-20 (article in press). Received 2026-04-17; accepted 2026-09-22. Do not substitute a later issue date for first online publication.
- **DOI:** [10.21595/jve.2026.26567](https://doi.org/10.21595/jve.2026.26567)
- **Full text / PDF:** [publisher page](https://www.extrica.com/article/26567) · [PDF](https://www.extrica.com/article/26567/pdf)
- **Article license:** publisher describes the article as Creative Commons Attribution; exact CC version not specified in the accessible page metadata.

## Dataset and provenance

- **Dataset:** Politecnico di Torino rolling bearing test rig, DIRG.
- **Official record:** [Zenodo v1, DOI 10.5281/zenodo.3559553](https://zenodo.org/records/3559553)
- **First release:** 2019-12-02; v1.
- **License:** CC BY 4.0.
- **Archive size:** approximately 3.2 GB: VariableSpeedAndLoad.zip (~1.6 GB) and EnduranceTest.zip (~1.5 GB), plus documentation and defect photographs.
- **Origin:** real laboratory rolling-bearing rig; two triaxial accelerometers, six synchronized acceleration channels, 51.2 kHz. Artificial conical indentations on inner race or roller, defect sizes 150/250/450 μm. Dataset documentation includes multiple nominal speed/load combinations and an endurance record of about 230 hours.
- This is an old dataset paired with a new paper; do not date the dataset to 2026.

## Actual AI experiments

Proposed model: DDSC-T-HRC-LSTM-HAA (dynamic depthwise-separable multi-scale temporal convolution + hierarchical residual LSTM + hierarchical adaptive attention + auxiliary CNN). Baselines include WDCNN, CNN-GRU, ResNet-CBAM, CGRU, GRDAU and 1D-ViT.

**T1 public-data experiment**
- Seven classes: healthy, three inner-race defect sizes, three roller defect sizes.
- Within-condition setting: 100 Hz / 0 N; 500 non-overlapping 512-point windows per class, 100 train and 400 test. Training only receives AWGN augmentation; clean test retained.
- Reported accuracy: 99.7%; 10 repeated runs with mean ± SD reporting.
- Caution: the paper says windows are non-overlapping, but does not clearly establish a contiguous time-block split or provide source-window IDs. They may still originate from the same physical recording and share temporal dependence.

**T1 direct cross-condition transfer (more probative)**
- Train only on 100 Hz / 0 N.
- Test without fine-tuning on 300 Hz / 0 N (speed shift), 100 Hz / 1400 N (load shift), and 300 Hz / 1400 N (combined shift).
- Per class: 100 clean source windows for training plus source-only augmentation; 400 clean windows per target condition for test.
- Target data were not used for training, hyperparameter selection, early stopping or normalization.
- Condition-averaged Accuracy / Macro-F1: 95.2% / 94.7%; combined speed-load shift accuracy 91.5%.
- Comparators in this transfer protocol: WDCNN, CNN-GRU, ResNet-CBAM. Same source/target samples and random seeds used for all four models.
- Edge result: 0.31M parameters, 0.48 GFLOPs, 9.8 ms per segment on Jetson Xavier NX.

**T2 is not open data**
- QPZZ-II laboratory gearbox data are not deposited publicly; available only by request subject to institutional approval.
- The paper reports 98.3% on T2, but that result is not reproducible from the public T1 dataset alone and is not used as evidence for D250.

## Leakage / external-validity assessment

1. The cross-condition split is meaningful for operating-condition shift, but all tests remain on the same test rig and sensor arrangement. It is not leave-one-machine, leave-one-bearing-manufacturer, or leave-one-sensor validation.
2. The 99.7% within-condition result is less convincing than the direct transfer result because the source recording/time-block independence is not fully documented.
3. The 17 nominal speed/load combinations in the original dataset are not all represented in the paper's AI experiment. The paper's four conditions must not be described as a complete benchmark of the whole Zenodo archive.
4. T1 uses a replaceable bearing B1; the paper does not show a fully independent fleet of physical machines. Avoid claiming unseen-machine generalization.
5. No public training-code snapshot, frozen per-window source index, or complete run-level prediction ledger was verified.

## Extraction / redistribution

No binary data were downloaded or re-hosted in this batch. The 3.2 GB archive is retained as an official link only. No local extraction, cleaned subset, or newly computed SHA-256 is claimed. The dataset's CC BY 4.0 license permits attribution-based reuse, but archive size and the absence of a verified local transfer make mirroring unnecessary here.

## Index changes

- Add **D250** for the official Zenodo v1 dataset.
- Add **P241** for the 2026-11-20 online-first AI paper.
- Keep the old dataset release date (2019-12-02) separate from the new paper publication date (2026-11-20).
- No existing record is overwritten or renumbered.
