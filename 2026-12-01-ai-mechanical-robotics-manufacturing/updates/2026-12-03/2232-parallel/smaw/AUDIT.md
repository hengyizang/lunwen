# SMAW welding-defect dataset and DETR experiment audit

## Decision

**Include as a new intelligent-manufacturing entry, with a prominent high-risk leakage flag.**

The dataset and companion paper satisfy the minimum evidence chain: public primary data, a dated/versioned DOI, an explicit licence, a concrete AI task/model, and quantitative evaluation. However, the publisher's random **tile-level** 80:20 split is not source-grouped. An audit of every official file name shows that **46 of the 47 acquisition IDs present in the 90-image test set also occur in train/validation**. Reported held-out performance must therefore not be treated as source-independent generalisation.

## Primary sources

- Dataset landing page: https://data.mendeley.com/datasets/f7j76vz53p/1
- Dataset DOI: https://doi.org/10.17632/f7j76vz53p.1
- Experiment paper: https://doi.org/10.1080/09507116.2026.2708882
- Data paper: https://doi.org/10.1016/j.dib.2026.113408

## Identity, date, licence, and scale

- Title: *Annotated Image Dataset for Shielded Metal Arc Welding (SMAW) Surface Defect Detection*.
- Mendeley Data version 1, published `2026-08-19T10:37:36.507Z`; record says last modified `2026-08-18T15:57:46.310Z`.
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Acquisition: 71 original 3456×3456 smartphone images, fixed 15 cm camera distance, certified-inspector review; tiled into 5×5 non-overlapping 640×640 samples and empty tiles discarded.
- Base split stated by publisher: 358 training and 90 test tiles (448 total). Training was augmented tenfold to 3,580 and arranged as five folds of 2,864 train + 716 validation images.
- Actual official file tree audited here: 18,001 files, 1,157,926,436 bytes. It contains 90 test JPEGs, five 2,864-image training folds, five 716-image validation folds, and 11 COCO JSON annotation files. Repeated images across folds are separate archived files and must not be counted as new physical acquisitions.

## AI experiment evidence

- Task: three-class weld-surface object detection (spatter, slag inclusion, undercut) on SS45 SMAW plate joints.
- Model: Detection Transformer (DETR) with a ResNet-50 backbone.
- Protocol: five-fold cross-validation on the augmented training set plus a held-out test set; the paper reports `mAP@0.5 > 0.76`, `mAP@[0.5:0.95] ≈ 0.56`, and 71% expert-validation accuracy. It also describes REST API and Android deployment.
- Publisher timeline: received 2025-10-02, accepted 2026-07-20, first published online 2026-08-03. The later Data in Brief article is available online 2026-11-11; that date must not be replaced by a future issue date.
- Reproducibility: the COCO data and all official folds are public. The record does not provide a training-code or model-weight archive; exact reruns therefore require reconstructing the DETR environment from the paper.

## Independent split/leakage audit

The Roboflow-style names retain an acquisition timestamp, e.g. `20230612_101104`, even after augmentation prefixes such as `Blur_`. Extracting `[0-9]{8}_[0-9]{6}` from every official JPEG yields:

- 71 unique acquisition IDs overall, matching the claimed 71 original photographs.
- 47 acquisition IDs in test.
- 46/47 test acquisition IDs also occur in the archived train/validation folds.
- 0 byte-identical SHA-256 duplicates between test and non-test; this does **not** remove the leakage because sibling tiles and transformations share the same original photograph.
- The archive discards tiles without annotations. It is therefore unsuitable by itself for estimating false-positive rates on clean weld regions or for defect-presence classification.

The appropriate corrective benchmark is a group split by original photograph/acquisition ID, with all tiles and augmentations from one original confined to one partition. Results should be re-reported at both tile and source-photo level.

## Local evidence

- `folders.json`: official folder topology.
- `official_metadata_and_annotations.zip`: compressed delivery of the complete official metadata for all 18,001 files plus all 11 COCO annotation JSON files; local annotation hashes match publisher SHA-256 values.
- `file_index.tsv`: 17,990 JPEG inventory with fold, filename, publisher SHA-256, size, and official URL.
- `source_index.tsv`: acquisition ID extracted from every JPEG name.
- `test_source_overlap.txt`: the 46 acquisition IDs crossing test and non-test partitions.
- `coco_counts.tsv`: exact images/annotation counts for each archived fold.
- `representative_subset/`: one test tile and one transformed train tile sharing acquisition ID `20230612_101104`, redistributed under CC BY 4.0 for audit illustration.
- `SHA256SUMS`: hashes for the evidence files and representative subset.

Attribution for redistributed material: Mubessirul Ummah (2026), *Annotated Image Dataset for Shielded Metal Arc Welding (SMAW) Surface Defect Detection*, Mendeley Data v1, DOI 10.17632/f7j76vz53p.1, CC BY 4.0. This audit added split labels and source-ID analysis; the original pixels and annotations are unchanged.
