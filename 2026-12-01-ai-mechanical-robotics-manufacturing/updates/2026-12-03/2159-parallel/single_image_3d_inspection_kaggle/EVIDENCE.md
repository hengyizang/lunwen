# Manufacturing candidate: Single-Image 3D Inspection representative data

## Primary public evidence

- Publisher article and AIP PDF: <https://doi.org/10.1038/s44334-026-00123-7> and <https://www.nature.com/articles/s44334-026-00123-7_reference.pdf>
- Publisher online date: 2026-11-20. The PDF explicitly labels the item Article in Press; this is the online publication date, not a future issue date.
- Publisher data statement: representative data are said to be at `https://www.kaggle.com/datasets/hosseinkar/synthetic-real-dataset`, while the live author-owned record is actually <https://www.kaggle.com/datasets/hosseinkabir/synthetic-real-dataset>. The username in the paper is missing `bi`.
- Kaggle public API record: `hosseinkabir/synthetic-real-dataset`, ID 11161739, version 1, created/updated `2026-07-13T17:45:11.493Z`, version note `Initial release`, platform licence `Unknown`.

## Archive facts independently audited

The official archive was not downloaded in full. HTTP range requests were used to read the ZIP64 end records and central directory.

- compressed archive: 5,694,852,720 bytes;
- HTTP ETag / MD5: `b461f0e1d43f935f1e5a122da377b54d`;
- GCS CRC32C: base64 `9z79Wg==`, hex `f73efd5a`;
- ZIP64 members: 12,595;
- summed uncompressed member bytes: 5,814,425,140;
- member types: 11,920 PNG, 660 JPG, 10 STL, 5 MP4.

Directory-level coverage:

- five large physical parts: 5 × 1,197 members; each contains 299 original frames, 299 background-removed frames, 299 predicted depth maps, 299 predicted normal maps, and one MP4;
- five small physical parts: 5 × 528 members; each contains 132 original photographs, 132 background-removed photographs, 132 depth maps, and 132 normal maps;
- five ABC and five held-out CAD models: 10 × 397 members; each contains one STL plus 132 rendered images, 132 depth maps, and 132 normal maps.

The Kaggle description says “2,990 physical-part images”. The actual central directory has 2,155 distinct original frame/photo inputs (1,495 large-part frames + 660 small-part photographs), or 4,310 image files if background-removed duplicates are also counted. Therefore the advertised 2,990 cannot be reconciled with all ten physical parts.

No image, video, mesh, or other content is copied because Kaggle reports `Unknown` licence. Only derived counts and checksums are retained.

## Actual AI experiment

- Training source: 3,700 ABC CAD models × 132 poses = 488,400 synthetic views.
- Leakage-controlled synthetic split: 2,960 CAD models / 390,720 views for training and 740 models / 97,680 views for validation, grouped by CAD identity; another 65 disjoint CAD models are held out for synthetic testing.
- Model: depth + camera-facing normal input, fine-tuned DINOv3 ViT-H feature extractor and transformer encoder regression head; comparator extractors include ViT-B/16, EfficientNetV2-M and MobileNetV3-S, with frozen/fine-tuned and grayscale/depth/depth+normal ablations.
- Best reported reconstruction-error prediction R²: 0.982 on held-out synthetic views and 0.944 on real images. Total ranking plus selected Hunyuan3D 2.1 reconstruction time is about 4.6 s/object.
- Physical evaluation: 50 objects, with 9,940 candidate images (3,960 camera photographs from 30 small parts and 5,980 smartphone-video frames from 20 large parts), plus 218 smartphone stills. Mean dimensional errors are 71 μm for small and 164 μm for large objects.

## Reproducibility and leakage limits

- The representative Kaggle release has only 10 CAD and 10 physical parts and cannot reproduce the full 3,700-CAD training or all 50-part physical evaluation. It can test the pipeline and representative inputs only; the publisher states that the full dataset exceeds 15 TB and is available only on request.
- Synthetic train/validation/test grouping is correctly by CAD identity, avoiding view-level leakage.
- Table 1 is explicitly a model-development ablation and reports R² on the real images, but no separate real validation versus untouched real test split is declared. Selection among architectures/input representations may therefore make the reported real R² optimistic even though the real objects are disjoint from synthetic training.
- The paper's data URL is broken because of the misspelled Kaggle owner, and the Kaggle record has no explicit redistribution licence.

## Suggested catalogue action

This is not a new paper: the repository already has P33. It is a substantive correction and dataset addition candidate: add the July 2026 representative Kaggle release as an old-data/new-November-paper link, correct P33's statement that no author data were found, preserve the broken publisher URL as an audit note, and mark licence/redistribution as unknown/prohibited pending author clarification.
