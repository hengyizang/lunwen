# Steel-defect uncertainty benchmark v1.1.0 — provenance and audit

## Version and sources

- Fixed data/code record: <https://doi.org/10.5281/zenodo.24493616>, metadata version `1.1.0`, publication date 2026-11-24; the Zenodo record itself was created on 2026-11-26. Concept DOI: <https://doi.org/10.5281/zenodo.23073154>.
- First release: <https://doi.org/10.5281/zenodo.23073155>, v1.0.0, 2026-10-01. The version dates are kept separate.
- Study title: *How much of a per-class gain is noise? A controlled multi-seed benchmark of YOLOv8, YOLO11, YOLO12 and RT-DETR for steel surface defect detection with test-set uncertainty quantification* (Woowon Jeong and JongHwi Song). The latest official record says **PLOS ONE, in revision**. No journal DOI or accepted Version of Record was found, so this package must not describe the paper as published or accepted.
- Original image mirrors named by the release: NEU-DET Roboflow export v7 and GC10-DET Roboflow export v3. The benchmark archive does not redistribute the full image/annotation corpora; it contains 24 reduced paired-example images plus a README in `data/examples_rev1/`.

## Official archive and licences

- Official ZIP: `steel-defect-uncertainty-benchmark_v1.1.0.zip`, 101,656,026 bytes, Zenodo MD5 `65bcf21822fe4be82f69e36ded212cee`, locally verified SHA-256 `8a68d5b21c895e2cc8bd7271fd5e07c5b9e1b1e6896d1214eea31b630a4e5b98`.
- `archive_inventory.csv` records all 790 ZIP members (356,821,221 uncompressed bytes) with sizes and CRC32.
- Code licence: MIT (`official_selected/LICENSE`). Data/evaluation files and outputs: CC BY 4.0 (`official_selected/LICENSE-DATA`). The release identifies both underlying Roboflow mirrors as CC BY 4.0; attribution to NEU-DET and GC10-DET remains required.

## Data, splits and experiment unit

- NEU-DET: 1,799 images, original stratified split 1,259 train / 269 validation / 271 test.
- GC10-DET: 2,292 images, original stratified split 1,601 train / 340 validation / 351 test.
- v1.1.0 adds five group-aware repetitions per dataset. Test sizes are 274–277 (NEU) and 320–331 (GC10). The correct independence unit is the related-image group, not an individual crop/image.
- The archive contains 106 actual training runs and 109 per-image evaluation records (three remedy-baseline records reuse benchmark runs): YOLOv8s, YOLO11s, YOLO12s and RT-DETR-L, five original-split seeds (42–46), 40 group-aware runs, class-imbalance remedies, batch-size controls and RT-DETR mixed-precision sensitivity runs.
- Local execution of `analysis/01_verify_records.py` checked every one of the 109 stored per-image records. Recomputed per-class AP@0.5 differed from recorded framework values by at most `1.110223e-16`; the log is retained.

## Main measurable results

Five-seed original-split mAP@0.5 (YOLOv8s / YOLO11s / YOLO12s / RT-DETR-L):

- NEU-DET: 0.731 / 0.736 / 0.742 / 0.708.
- GC10-DET: 0.614 / 0.645 / 0.645 / 0.668.

Mean group-aware mAP@0.5 across five repetitions (one seed per repetition):

- NEU-DET: 0.701 / 0.709 / 0.712 / 0.686.
- GC10-DET: 0.563 / 0.559 / 0.553 / 0.608.

Across the four detectors, group-aware minus original mAP@0.5 averaged -0.027 for NEU and -0.072 for GC10; the corresponding joint 95% intervals were [-0.085, 0.031] and [-0.193, 0.048], so the aggregate drops are not established as statistically non-zero in this experiment.

## Leakage and validity audit

- In the original random split, 50.55% of NEU test images and 89.17% of GC10 test images share a defined related-image group with training. For NEU, 49.08% of test images have full-resolution overlap >0.5 with a training image.
- Group-aware repetitions have zero shared **defined** groups. They do not prove complete independence: NEU still has 5.80–10.22% test images with full-resolution overlap >0.5, and the authors state that the GC10 filename identifier is their interpretation of an acquisition unit and misses some visual similarity.
- Three RT-DETR-L runs encountered non-finite training loss (NEU original seeds 43/44 and group-aware repetition 5); the evaluated checkpoints precede failure. Three AMP-disabled sensitivity runs completed.
- Results therefore support an image-relatedness sensitivity analysis, not a claim of leakage-free unseen-production generalization.

## Retained subset

This 12 MB package keeps the complete version/API metadata, archive inventory, all split/group manifests, all 25 paired-example directory files, four complete per-image evaluation pairs (original and group-aware examples from both datasets), key derived tables/values, selected reconstruction code and the full verification log. The 101.7 MB official ZIP and the full external image corpora remain at their official entrances.
