# Primary sources — Reducer Parts / SEW-YOLOv8

1. PLOS ONE full text (publication date, methods, experiment, split, licence, supplementary inventory):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC13833112/
2. Publisher DOI:
   https://doi.org/10.1371/journal.pone.0363830
3. Zenodo dataset record cited by the paper (S1 and S3 archives):
   https://doi.org/10.5281/zenodo.24032239
4. PLOS supporting files described in the article:
   - S1: processed images/labels, split manifests, augmentation provenance, duplicate screening and reproducibility records.
   - S2: offline augmentation script.
   - S3: 600 original images.
   - S4: epoch-wise training results and configurations.
   - S5: source code, network configuration, training scripts, dependencies and README.

Key primary-source evidence:
- PLOS full text reports online publication 2026-12-03 and DOI 10.1371/journal.pone.0363830.
- The abstract reports SEW-YOLOv8 and YOLOv8n model sizes, compute, FPS, five-seed validation results, held-out test mAP and 200 physical grasping trials.
- Methods report 600 original images, ten classes, seven acquisition days, nine lighting/arrangement combinations, fixed seed 0 image-level split, and cross-split duplicate/near-duplicate screening.
- The authors explicitly state that the same physical part specimens appear across the image-level partitions; therefore specimen-level generalization is not established.
- PLOS article licence is CC BY 4.0. Zenodo record-specific licence and exact version metadata were not independently verified during this run.
- No data files were downloaded or locally checksummed in this run because the execution environment could not resolve zenodo.org.
