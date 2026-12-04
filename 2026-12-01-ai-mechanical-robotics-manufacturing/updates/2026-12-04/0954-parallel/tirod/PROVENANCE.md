# TiROD v3 / 2026 journal audit

- Dataset version of record: Zenodo `10.5281/zenodo.19102416`, created and modified 2026-03-18, CC BY 4.0, one `TiROD.tar.gz` file of 5,216,257,711 bytes, MD5 `0882e624f6fa665a414a8e0cce476ba8`.
- Version history is materially different and must not be collapsed: v1 `10.5281/zenodo.13834550` (2024-09-24, 1,792,348,869-byte ZIP, MD5 `772f6f3fbaf023ce26aa7cdc8c3645fe`); v2 `10.5281/zenodo.15006844` (2025-03-11, 1,791,758,387-byte ZIP, MD5 `fb18e9f298b5fec4cc212ba1393ae74b`); v3 above (2026-03-18, 5.216 GB TAR.GZ).
- Paper chronology: arXiv `2409.16215` v1 2024-09-24, v2 2025-03-05, v3 2026-03-18, v4 2026-07-03; Springer DOI `10.1007/s10846-026-02430-9`, published online 2026-07-17 (the later 2026 volume/article and 2026-10-14 version-of-record marker are not treated as first publication).
- Official author Hugging Face mirror fixed at revision `e2c32d1d82889064cb3c81d1efb183a7b81644f0`, created 2026-06-25 and last modified 2026-07-08. Its API reports 16,870 files and 5,608,785,798 logical bytes. The fixed file list contains 16,804 PNGs: 13,434 train, 1,668 validation, 1,702 test. The paper/site rounds this to 17.4k.
- Original (non-weather-augmented) sequences contain exactly 6,664 images: 5,328 train, 662 validation, 674 test. The remaining 10,140 PNGs are fog/rain derivatives of Domains 2–5; derivative images retain the exact split assignment of their source frames.
- The paper explicitly uses per-sequence random 80/10/10 frame splits at about 8 FPS and reports a ResNet cosine check claiming about 90% of validation/test images are visually distinct from training. A filename-level audit of the fixed mirror finds 1,283/1,336 (96.03%) original validation/test frames have a training frame at index ±1; all but ten are within ±2. This does not prove pixel duplication, but it demonstrates very strong temporal dependence and means the benchmark is not sequence-disjoint.
- The original split COCO files contain 17,891 boxes; the paper table totals 17,896. Category spelling in the files includes `bycicle`. The fixed HF mirror has image folders but no annotation directory for 10 weather variants (Domain2 High/Low Fog/Rain; Domain3 High/Low Fog/Rain; Domain4 Low Fog/Rain). Because transforms preserve geometry, the original boxes can in principle be reused, but the mirror is not self-describing for those folders.
- Actual AI evidence: NanoDet-plus-m (1.2M parameters, 0.9 GFLOPs), 50 epochs/task, AdamW, three seeds, 150-image replay buffer. Cross-domain final mAP is 42.7±0.20 for ResNet K-Means Replay versus 13.4±1.34 fine-tuning and 63.2±0.34 cumulative training. The paper also evaluates LwF, IncDet, SID, Replay, Temporal Replay, ShuffleNet/latent variants and two task orders.
- Reproduction: publisher states public code and data; fixed train/val/test COCO annotations and 30 CC BY representative original images are retained here. Training is offline on RTX 2080 Ti; the paper does not demonstrate on-device continual training.

Official sources:

- <https://doi.org/10.5281/zenodo.19102416>
- <https://doi.org/10.1007/s10846-026-02430-9>
- <https://arxiv.org/abs/2409.16215>
- <https://pastifra.github.io/TiROD/>
- <https://huggingface.co/datasets/pastifra/TiROD/tree/e2c32d1d82889064cb3c81d1efb183a7b81644f0>

