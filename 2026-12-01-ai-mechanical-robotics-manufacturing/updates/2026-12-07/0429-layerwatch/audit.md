# LayerWatch — D221 / P207

## Evidence and identity
- Dataset: LayerWatch, Harvard Dataverse DOI [10.7910/DVN/AWWBAZ](https://doi.org/10.7910/DVN/AWWBAZ), version 2.0.
- Dataset publication date: 2026-04-29. Dataverse exposes a public 1.1 GB ZIP and a 3.5 KB README; the page shows the ZIP MD5 only in truncated form (391...c8), so no complete checksum is claimed.
- Paper: Anna Rieckmann et al., *LayerWatch: A Benchmark for Layer-Wise Multi-Class Visual Defect Detection in Fused Filament Fabrication*, IEEE ETFA 2026, pp. 1–8. HSU author publication page lists the paper; DBLP indexes the ETFA record. Conference dates are 2026-09-08–11. No paper DOI was confirmed from accessible publisher metadata. Do not substitute the dataset DOI for a paper DOI.
- License: CC BY-NC 4.0. Public download does not mean unrestricted commercial reuse. No images, labels, crops, or derived sample were copied into this public repository.

## Experimental protocol
- Six classes: clogged nozzle, delamination, OK, layer shift, off platform, warping.
- Training: Benchy geometry only; 72 print jobs, 288 objects, 22,856 images including offline-generated augmentations.
- Validation: unseen Benchy objects 1,478 images (ID); Pyramid geometry 1,814; orange clamp unseen geometry/similar appearance 575; silver clamp geometry plus appearance shift 209. Total validation images: 4,076.
- Author data page states train/validation are separated at object level. This is better than random image splitting, but temporal layer images within an object/print remain highly correlated. The 22,856 training images are not 22,856 independent physical samples.
- Models in executable benchmark: YOLO11s, YOLO12s, RT-DETR-L; separate YOLOv13 environment uses a modified Ultralytics fork. Default seed 42; multiple seeds supported. Metrics include mAP, precision, recall, F1 and false-negative rate.
- Accessible sources establish the actual training/evaluation setup but did not expose a verifiable numerical results table in this run. No metric values have been invented.

## Source hierarchy
1. Harvard Dataverse record for release date, version, file size, public access and license: https://doi.org/10.7910/DVN/AWWBAZ
2. Author dataset page for classes, object-level split and exact image/print-job counts: https://tulaut.github.io/ds_LayerWatch
3. HSU official publications page for ETFA 2026 publication: https://www.hsu-hh.de/imb/veroeffentlichungen
4. DBLP ETFA record: https://dblp.org/rec/conf/etfa/RieckmannEEMMSN26
5. Reproduction scripts and model defaults: https://github.com/SEilermann/LayerWatch

## Coverage and limitations
- Full 1.1 GB archive remains at the official Dataverse entry; not mirrored.
- No representative subset is redistributed because CC BY-NC restrictions are not assumed compatible with downstream/public repository reuse.
- Conference-paper DOI and exact numerical benchmark results remain unresolved; dataset DOI is confirmed independently.
- Lab/testbed FFF data, not a production-line or cross-printer benchmark.
