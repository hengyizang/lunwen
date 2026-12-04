# TiROD v3 audit report

## Identity and chronology

- Title: *TiROD: Tiny Robotics Dataset and Benchmark for Continual Object Detection*.
- Paper authors: Francesco Pasti, Riccardo De Monte, Davide Dalle Pezze, Gian Antonio Susto, Nicola Bellotto; Department of Information Engineering, University of Padua.
- Dataset creator shown by Zenodo: Francesco Pasti, University of Padua.
- Dataset concept/version chain: v1 `10.5281/zenodo.13834550`, 2024-09-24; v2 `10.5281/zenodo.15006844`, 2025-03-11; v3 `10.5281/zenodo.19102416`, 2026-03-18.
- arXiv `2409.16215`: v1 2024-09-24, v2 2025-03-05, v3 2026-03-18, v4 2026-07-03.
- Springer DOI `10.1007/s10846-026-02430-9`: accepted 2026-06-30 and first published online 2026-07-17. The later 2026 volume/article assignment and 2026-10-14 version-of-record marker are not treated as first publication.

## Versioned data

| Version | DOI | First date | Archive | Bytes | MD5 | License |
|---|---|---|---|---:|---|---|
| v1 | 10.5281/zenodo.13834550 | 2024-09-24 | `TiROD.zip` | 1,792,348,869 | `772f6f3fbaf023ce26aa7cdc8c3645fe` | CC BY 4.0 |
| v2 | 10.5281/zenodo.15006844 | 2025-03-11 | `TiROD.zip` | 1,791,758,387 | `fb18e9f298b5fec4cc212ba1393ae74b` | CC BY 4.0 |
| v3 | 10.5281/zenodo.19102416 | 2026-03-18 | `TiROD.tar.gz` | 5,216,257,711 | `0882e624f6fa665a414a8e0cce476ba8` | CC BY 4.0 |

The fixed author Hugging Face mirror revision is `e2c32d1d82889064cb3c81d1efb183a7b81644f0` (created 2026-06-25, last modified 2026-07-08). Its API reports 16,870 files and 5,608,785,798 logical bytes. Actual image count is 16,804 PNGs: 13,434 train, 1,668 validation, and 1,702 test. Original non-weather data are 6,664 frames (5,328/662/674); the other 10,140 images are fog/rain derivatives.

## AI experiment evidence

- Task: continual object detection over ten cross-domain tasks and a four-task intra-domain weather scenario.
- Model: NanoDet-plus-m with ShuffleNetV2 backbone, 1.2 million parameters and 0.9 GFLOPs.
- Training: 50 epochs per task, batch 32, AdamW learning rate 0.001, weight decay 0.05, 500-step warm-up, cosine schedule; RTX 2080 Ti; three random seeds.
- Compared methods: Fine-Tuning, LwF, IncDet, SID, Replay, Temporal Replay, ResNet/ShuffleNet K-Means Replay, Latent Distillation, Latent Replay, latent K-Means variants, and Cumulative Training.
- Cross-domain Final mAP: Fine-Tuning `13.4±1.34`; ResNet K-Means Replay `42.7±0.20`; Cumulative Training `63.2±0.34`. The replay buffer is fixed to 150 images.
- The paper also reports RSD/RPD, buffer-size ablations, reverse/randomized task orders, and computational/storage overhead.

## Split and leakage audit

The paper explicitly uses random 80/10/10 frame splits within each approximately 8 FPS video sequence. In the fixed mirror, 1,283 of 1,336 original validation/test frames (96.03%) have a training frame at index ±1; all but ten are within ±2. Therefore, the split is not sequence-disjoint. This audit does not assert byte-identical leakage, but it establishes strong temporal dependence despite the paper's separate ResNet-cosine claim that about 90% of evaluation images are visually distinct from training.

## Retained files and attribution

- `representative_manifest.csv` lists every retained representative PNG with byte count, SHA-256, immutable source URL, CC BY 4.0 license, and attribution to Francesco Pasti / University of Padua / TiROD.
- `representative_original/` contains one deterministic median-name image for each of 10 original tasks × 3 splits = 30 original PNGs, totalling 9,594,533 bytes.
- `hf_fixed/` contains all 64 COCO annotation JSON files exposed by the fixed mirror plus its README; `temporal_split_audit.csv` contains the per-task audit.
- `FILE_INVENTORY.csv` enumerates every retained file's relative path, byte count, and SHA-256. `SHA256SUMS` independently verifies the package.

Official sources: <https://doi.org/10.5281/zenodo.19102416>, <https://doi.org/10.1007/s10846-026-02430-9>, <https://arxiv.org/abs/2409.16215>, <https://pastifra.github.io/TiROD/>.

