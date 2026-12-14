# Candidate audit — edge MLOps drift detection with motor-bearing and machine-vision datasets

Status: candidate only; no P/D identifiers yet.

## Paper
Lara Luys, Prangon Ghose and Mathias Verbeke, “Efficient drift detection and model adaptation for edge MLOps leveraging class separability in the latent space,” Future Generation Computer Systems. DOI: https://doi.org/10.1016/j.future.2026.108872

KU Leuven institutional publication record: https://lirias.kuleuven.be/4454208
The institutional record lists issue/publication date 2027-03-01, volume 188, article 108872. This is the issue metadata, not proof of first online date. The DOI's 2026 string is not a publication date. The publisher's first-online date was not independently verified in this audit.

## Verified AI experiment (publisher/institutional abstract)
The paper introduces LSDD+, a latent-space class-separability drift detector with an integrated model-adaptation strategy. It is evaluated against multiple state-of-the-art drift detectors on three semi-synthetic datasets. The abstract reports materially improved efficiency while maintaining drift-detection capability comparable to the most accurate competitors, but does not expose numeric benchmark tables or exact baseline names. Full publisher text/quantitative tables are still required before formal inclusion.

## Associated public source datasets — distinct from the newer paper
### Motor-Bearing Dataset
- KU Leuven RDR DOI: https://doi.org/10.48804/AZC8LR
- Version 1.0; publication date 2026-10-02.
- 24 CSV files: four bearing states (ideal, misaligned, faulty, weighted) × three speeds (10, 20, 30 rev/s) × two vibration-sensor positions.
- Each file has 600,001 samples except one 600,000-sample file; total is approximately 14.4 million scalar time samples if one scalar series per row, but confirm columns/units from README before quoting a channel count.
- Download ZIP 1.8 GB.
- Licence CC BY-SA 4.0.
- File-level MD5 checksums appear in the official Dataverse manifest; these are server-side checksums, not locally recomputed SHA-256.
- Related publication status on the dataset page: submitted for review.

### Marble-machine image dataset
- KU Leuven RDR DOI: https://doi.org/10.48804/GITQY6
- Version 1.0; publication date 2026-10-02.
- 12,016 images: four balanced classes (empty, black, blue, white), 3,004 each.
- ZIP 517.8 MB plus Python script 4.2 KB to create dark/light concepts and gradual brightness drift streams.
- Licence CC BY-SA 4.0.
- Related publication status: submitted for review.

These dataset release dates predate the journal issue metadata for the paper; do not describe the raw data as newly collected/published with the paper.

## Split/leakage and reproducibility cautions
- The paper abstract says “three semi-synthetic datasets”; exact use of motor-bearing and marble data, preprocessing, drift injection, baseline identities, seeds, and split unit need full-text verification.
- For the motor-bearing data, keep complete CSV recordings/physical setup state together; do not randomly split overlapping windows from the same recording. Sensor-position and speed shifts should be reported separately.
- For marble images, keep original image identities grouped; brightness-transformed variants must inherit the source image split, otherwise synthetic drift variants leak across partitions.
- Dataset CC BY-SA 4.0 is share-alike and must be retained for redistributed derivatives. Article licence does not supersede dataset licence.
- No raw data were downloaded, extracted, cleaned, mirrored, or locally hashed in this run.

## Decision
Strong engineering relevance and publicly accessible raw datasets, but exact paper-to-dataset mapping and quantitative benchmark details are not yet verified from full text. Candidate only; no P/D IDs and no core-index change.
